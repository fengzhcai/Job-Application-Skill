#!/usr/bin/env python3
"""Mark jobs that duplicate a tracker row or another job in the same batch."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse, urlunparse


COMPANY_SUFFIXES = re.compile(
    r"\b(limited|ltd|inc|llc|co|company|holdings?|holding|group|plc|sa|ag|"
    r"kk|gmbh|pte|pty|bhd|nv|oyj|ab|se)\b",
    re.I,
)
COMPANY_SUFFIXES_CJK = re.compile(r"(有限公司|有限責任公司|有限责任公司|集團|集团|股份有限公司)")
PUNCT = re.compile(r"[^\w\s+&/-]+", re.UNICODE)
WS = re.compile(r"\s+")

TITLE_PHRASES = (
    (re.compile(r"\basst\.?\s*relationship\s+manager\b"), "assistant relationship manager"),
    (re.compile(r"\bassistant\s+rm\b"), "assistant relationship manager"),
    (re.compile(r"\bsenior\s+relationship\s+manager\b"), "senior relationship manager"),
    (re.compile(r"\bsenior\s+rm\b"), "senior relationship manager"),
    (re.compile(r"\brelationship\s+manager\b"), "relationship manager"),
)
TITLE_TOKENS = {
    "arm": "assistant relationship manager",
    "srm": "senior relationship manager",
}
LOCATION_NOISE = re.compile(
    r"(\bhong\s*kong\b|\bhk\b|香港|hongkong|\bsar\b)",
    re.I,
)
VIA_SOURCE = re.compile(
    r"\bvia\s+(jobsdb|linkedin|indeed|ctgoodjobs|offertoday|seek)\b",
    re.I,
)


def normalize_company(value: str) -> str:
    text = (value or "").lower().replace("&", " and ")
    text = VIA_SOURCE.sub(" ", text)
    text = COMPANY_SUFFIXES_CJK.sub(" ", text)
    text = COMPANY_SUFFIXES.sub(" ", text)
    text = LOCATION_NOISE.sub(" ", text)
    text = PUNCT.sub(" ", text)
    return WS.sub(" ", text).strip()


def normalize_title(value: str) -> str:
    text = (value or "").lower().replace("&", " and ")
    text = LOCATION_NOISE.sub(" ", text)
    text = PUNCT.sub(" ", text)
    text = WS.sub(" ", text).strip()
    for pattern, replacement in TITLE_PHRASES:
        text = pattern.sub(replacement, text)
    tokens = []
    for token in text.split():
        tokens.append(TITLE_TOKENS.get(token, token))
    return WS.sub(" ", " ".join(tokens)).strip()


def canonicalize_url(url: str) -> str:
    raw = (url or "").strip()
    if not raw:
        return ""
    linkedin = re.search(r"linkedin\.com/jobs/view/(\d+)", raw, re.I)
    if linkedin:
        return f"linkedin:job:{linkedin.group(1)}"
    current = re.search(r"[?&]currentJobId=(\d+)", raw, re.I)
    if current:
        return f"linkedin:job:{current.group(1)}"
    jobsdb = re.search(r"jobsdb\.com/job/(\d+)", raw, re.I)
    if jobsdb:
        return f"jobsdb:job:{jobsdb.group(1)}"
    indeed = re.search(r"[?&]jk=([0-9a-f]{8,})", raw, re.I)
    if indeed:
        return f"indeed:job:{indeed.group(1).lower()}"
    ctgoodjobs = re.search(r"ctgoodjobs\.hk/job/(?:[\w-]+/)?(\d+)", raw, re.I)
    if ctgoodjobs:
        return f"ctgoodjobs:job:{ctgoodjobs.group(1)}"
    offertoday = re.search(r"offertoday\.com/(?:hk|en)/job/([^/?#]+)", raw, re.I)
    if offertoday:
        return f"offertoday:job:{offertoday.group(1).lower()}"
    parsed = urlparse(raw)
    query = parse_qs(parsed.query, keep_blank_values=False)
    kept = {
        key: values
        for key, values in query.items()
        if not key.lower().startswith("utm_") and key.lower() not in {"trk", "refId", "trackingId"}
    }
    # flatten back to a stable query string
    pairs = []
    for key in sorted(kept):
        for value in kept[key]:
            pairs.append(f"{key}={value}")
    cleaned = parsed._replace(query="&".join(pairs), fragment="")
    normalized = urlunparse(cleaned).rstrip("/").lower()
    return normalized


def titles_similar(left: str, right: str) -> bool:
    a = normalize_title(left)
    b = normalize_title(right)
    if not a or not b:
        return False
    if a == b:
        return True
    shorter, longer = sorted((a, b), key=len)
    if len(shorter) >= 12 and shorter in longer:
        return True
    sa, sb = set(a.split()), set(b.split())
    if not sa or not sb:
        return False
    overlap = len(sa & sb) / len(sa | sb)
    return overlap >= 0.75


def companies_similar(left: str, right: str) -> bool:
    a = normalize_company(left)
    b = normalize_company(right)
    if not a or not b:
        return False
    if a == b:
        return True
    shorter, longer = sorted((a, b), key=len)
    if len(shorter) >= 8 and len(shorter.split()) >= 2 and shorter in longer:
        return True
    return False


def is_aggregator(job: dict) -> bool:
    platform = (job.get("platform") or "").lower()
    url = (job.get("url") or "").lower()
    return platform in {"indeed", "indeed hk"} or "indeed.com" in url


def duplicate_reason(job: dict, record: dict) -> str | None:
    job_url = canonicalize_url(job.get("url") or "")
    record_url = canonicalize_url(record.get("url") or "")
    if job_url and record_url and job_url == record_url:
        return "same_url"
    if companies_similar(job.get("company") or "", record.get("company") or "") and titles_similar(
        job.get("title") or "", record.get("title") or ""
    ):
        return "same_company_and_title"
    return None


def find_duplicate(job: dict, tracker: list[dict]) -> dict | None:
    for record in tracker:
        reason = duplicate_reason(job, record)
        if reason:
            return {"reason": reason, "match": record}
    return None


def annotate(jobs: list[dict], tracker: list[dict]) -> list[dict]:
    """Compare each job with the tracker and with other jobs in this batch.

    Direct boards are kept ahead of Indeed when both describe the same role,
    even if the Indeed card appears first in the input.
    """
    kept: list[dict] = list(tracker)
    ordered = sorted(
        enumerate(jobs),
        key=lambda pair: (1 if is_aggregator(pair[1]) else 0, pair[0]),
    )
    results: dict[int, dict] = {}
    for original_index, job in ordered:
        hit = find_duplicate(job, kept)
        row = dict(job)
        row["duplicate"] = bool(hit)
        row["reason"] = hit["reason"] if hit else None
        row["match"] = hit["match"] if hit else None
        results[original_index] = row
        if not hit:
            kept.append(row)
    return [results[index] for index in range(len(jobs))]


def self_check() -> None:
    tracker = [
        {
            "company": "Standard Chartered Bank (Hong Kong) Limited",
            "title": "Associate, Greater China Macro Strategy",
            "url": "https://www.linkedin.com/jobs/view/123?trk=public",
            "platform": "LinkedIn",
            "status": "待你投",
        }
    ]
    jobs = [
        {
            "company": "Standard Chartered via JobsDB",
            "title": "Associate, Greater China Macro Strategy - Hong Kong",
            "url": "https://hk.indeed.com/viewjob?jk=ABCDEF1234567890&from=serp",
            "platform": "Indeed",
        },
        {
            "company": "Standard Chartered Bank (Hong Kong) Ltd",
            "title": "Associate, Greater China Macro Strategy (Hong Kong)",
            "url": "https://hk.jobsdb.com/job/999?tracking=1",
            "platform": "JobsDB",
        },
        {
            "company": "Standard Chartered",
            "title": "KYC Analyst",
            "url": "https://hk.jobsdb.com/job/1000",
            "platform": "JobsDB",
        },
    ]
    result = annotate(jobs, tracker)
    assert result[0]["duplicate"] is True
    assert result[0]["reason"] == "same_company_and_title"
    assert result[1]["duplicate"] is True
    assert result[2]["duplicate"] is False
    batch = annotate(
        [
            {
                "company": "Acme Holdings",
                "title": "Data Analyst - Hong Kong",
                "url": "https://hk.indeed.com/rc/clk?jk=aabbccddeeff0011",
                "platform": "Indeed",
            },
            {
                "company": "Acme",
                "title": "Data Analyst",
                "url": "https://jobs.ctgoodjobs.hk/job/09968456/data-analyst",
                "platform": "CTgoodjobs",
            },
        ],
        [],
    )
    assert batch[0]["duplicate"] is True
    assert batch[1]["duplicate"] is False
    assert canonicalize_url("https://hk.indeed.com/viewjob?jk=ABCDEF1234567890") == (
        "indeed:job:abcdef1234567890"
    )


def load_json(path: str) -> list:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise SystemExit(f"{path} must contain a JSON array")
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", help="JSON array of jobs to check")
    parser.add_argument("--tracker", help="JSON array of existing tracker rows")
    parser.add_argument("--self-check", action="store_true", help="Run offline dedup checks")
    args = parser.parse_args(argv)
    if args.self_check:
        self_check()
        print("dedup self-check ok")
        return 0
    if not args.jobs or not args.tracker:
        parser.error("--jobs and --tracker are required unless --self-check")
    result = annotate(load_json(args.jobs), load_json(args.tracker))
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
