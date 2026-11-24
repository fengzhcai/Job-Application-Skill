---
name: linkedin-apply-for-agents
description: >-
  Collects matching job links (default) or optionally auto-applies after the
  user provides a resume, a target location, a job scope, and a platform list.
  Use when installing this skill, or when the user mentions auto apply, mass
  apply, LinkedIn Easy Apply, job applications, 海投, 自动投简历, collect job
  links, weekday checks for new postings, or the former name hk-auto-apply.
  Require the target location and platform list first. Platforms are chosen by
  the user from the registry (currently LinkedIn, JobsDB, CTgoodjobs,
  OfferToday, and Indeed Hong Kong); do not infer
  platforms from location alone. Default run mode is collect: search, filter,
  dedupe, and write a tracker with JD links for the user to apply themselves.
  Only enter apply mode after the user explicitly asks to auto-apply. Collect
  files, facts, and preferences first. Login is required for apply mode (and
  for search only when a platform needs it); the user may sign in themselves
  or give the agent the password or another login method.
license: MIT
metadata:
  author: PoetCoderJun
---
# linkedin-apply-for-agents

把用户交来的简历、岗位范围和**自选平台清单**，做成两件事：先在计划内把符合规则的存量岗位搜齐、筛选、去重，并写出带「平台」列与 **JD 链接** 的跟踪表和分析报告；再按约定时间做增量检查。默认运行模式是 **`collect`（只收集）**：收录到跟踪表状态「待你投」，由用户自己点开投；**不要**自动点 Easy Apply / Quick Apply。仅当用户之后明确说「帮我投 / 自动投」时，才进入 **`apply`** 模式。一开始必须确认投递地区和平台清单；地区用于 LinkedIn `geoId` 等搜岗参数，**不**再单独决定开哪些站。

- **输入**：一份简历 + 投递地区 + 想找什么工作 + 要搜的平台清单（打字或上传文件都行）。其他需要的信息，助手会再问你。地区或平台未说明前，不要开始搜岗。
- **输出（默认 collect）**：带「平台」列与 JD 链接的待投名单、分析报告、**发现与投递记录**，以及增量检查汇报。记录和报告可用本地 Excel、Google 表格、飞书、Notion 或用户指定的其他载体，不绑定 Notion。发现与投递记录默认是运行目录里的 `发现与投递记录.md`。
- **动作**：收齐材料；按用户勾选且已注册的平台搜索近约 30 天岗位、阅读 JD、按规则筛选并去重；写入跟踪表；再按约定时间检查新岗。`apply` 模式才在选定电脑上登录并填写申请。

候选人是谁、选哪些岗、申请表填什么，都以当前这位用户交来的材料为准。不要套用其他候选人的简历、薪资或筛选标准，不要编造牌照、语言、地址、身份证或额外年限。

把 `SKILL_DIR` 解析为包含本 `SKILL.md` 的目录。只读取当前步骤需要的 reference，脚本从 `SKILL_DIR/scripts` 运行。

## 按需阅读

- 安装后收集材料，或用户交来的不齐全：读 [references/intake.md](references/intake.md)
- 运行模式 collect / apply：读 [references/run-modes.md](references/run-modes.md)
- 选择云电脑还是用户自己的电脑，以及登录：读 [references/runtime.md](references/runtime.md)
- 平台注册表与站点操作：读 [references/platforms.md](references/platforms.md)
- 搜 JobsDB 的路径、翻页和卡片：读 [references/jobsdb-search.md](references/jobsdb-search.md)
- 搜 CTgoodjobs 的路径、翻页和卡片：读 [references/ctgoodjobs-search.md](references/ctgoodjobs-search.md)
- 搜 OfferToday 的路径、翻页和卡片：读 [references/offertoday-search.md](references/offertoday-search.md)
- 搜 Indeed 香港站的参数、jk 和翻页：读 [references/indeed-search.md](references/indeed-search.md)
- 搜 LinkedIn 的公开接口、分页和 429：读 [references/linkedin-search.md](references/linkedin-search.md)
- 域级节流、429 回退与证据日志：读 [references/rate-limit-and-pacing.md](references/rate-limit-and-pacing.md)
- 搜岗分区、游标与 complete/truncated/deferred：读 [references/search-coverage.md](references/search-coverage.md)
- 填写 Easy Apply / Quick Apply，或判断外部申请页（仅 apply 模式）：读 [references/applying.md](references/applying.md)
- 把发现结果落盘、中断后续跑：读 [references/queue.md](references/queue.md)
- 把岗位范围编成可执行规则，或阅读 JD：读 [references/selection.md](references/selection.md)
- 多平台需要去重：读 [references/dedup.md](references/dedup.md)
- 建跟踪表、写分析报告、设每日增量任务：读 [references/tracker-and-report.md](references/tracker-and-report.md)

## 流程

1. 若用户说「请安装这个 GitHub 链接」并指向本仓库（含旧地址或旧名 `hk-auto-apply`）：把整个 `skill/linkedin-apply-for-agents` 目录保存到技能库，包括 `SKILL.md`、`references/` 和 `scripts/`，不要只复制 `SKILL.md`。保存后立刻按 intake 把「文件 / 信息 / 偏好」清单发给用户。
2. 一开始必须确认投递地区；简历或岗位范围里已经写清的，就不要再问。**必须询问要搜哪些平台**（可多选），候选见 [references/platforms.md](references/platforms.md) 注册表（当前：`LinkedIn`、`JobsDB`、`CTgoodjobs`、`OfferToday`、`Indeed`）。未注册站点只记「待支持」意向，本次不搜。地区用于解析 LinkedIn `geoId`（香港为 `103291313`）。JobsDB、CTgoodjobs、OfferToday、Indeed 是香港站点；非香港地区若仍选它们，先说明可能不匹配再继续或让用户改选。多平台时按 [references/dedup.md](references/dedup.md) 去掉同一份工作，Indeed 转载不单独再收一条。
3. 默认按 **collect** 执行，并明确告诉用户：将搜岗筛选后把 JD 链接写入跟踪表「待你投」，不会自动投递。仅当用户主动要求自动投 / 帮我投时，才切到 **apply**（见 [references/run-modes.md](references/run-modes.md)）。问清这次跑在云电脑还是用户自己的电脑；**apply** 才必须在那台电脑上完成登录。collect 下仅当所选平台搜岗需要登录时才登录，且仍不点申请。
4. 打开或创建带「平台」列与 **JD 链接** 的跟踪表。载体可以是本地 Excel、Google 表格、飞书、Notion 或用户指定的其他表；没指定就先做本地 Excel。多平台时，收录或投递前先做去重。
5. **Backfill（首轮存量）**：用 `evidence/search_coverage_backfill.json` 记录计划内分区；遇 429 写 deferred/截断，不假装搜齐全站。把所有 **可收录/可投递**（JD 已可读、符合规则、非 deferred）岗处理到终态：collect 下写入跟踪表「待你投」（或硬规则「不投」），并按 [references/queue.md](references/queue.md) 落盘；apply 下再处理到 `apply_log` 的 `applied`/`skipped`。首轮结束须：分区全 `complete`、`deferred.jsonl` 无未决 backfill JD/search 重试、可判定岗全终态；队列暂空不能单独证明完成。
6. 仅当 [references/search-coverage.md](references/search-coverage.md) 与 [references/run-modes.md](references/run-modes.md) 的 backfill 完成条件满足后，才写终版分析报告并称首轮结束。每次首轮、增量或暂停交接都要按 [references/tracker-and-report.md](references/tracker-and-report.md) 更新 **发现与投递记录**（找到了什么；有投递才列出已投出的，否则写「本次未投递」）。然后与用户确认增量时间、建立 **incremental** 定时任务（`search_coverage_incremental.json` 分开维护）。交付时把跟踪表和记录文档交给用户自行投递；若用户再说「帮我投」，再对表中「待你投」走 apply。
7. 定时任务只做 incremental：上次之后新岗或表里还没有的岗；单次结束分别标记当次搜索/收录（或投递）是否完成；补历史 truncated 分区走 backfill 文件续跑，不与增量混表。incremental 默认仍为 collect，除非任务或用户已切到 apply。

## 硬性约束

- 必须项未齐之前，不要开始搜岗或投递。投递地区或平台清单未说明算必须项缺失，必须先问清。只跑用户勾选且已注册的平台；不要因地区自动加入未选平台。
- 默认 collect：禁止执行 [references/applying.md](references/applying.md)；不要把岗记成已投递。
- 登录在实际使用的那台电脑上完成（apply 必须；collect 按平台需要）：用户可以自行操作电脑登录，也可以把账号密码或登录方式交给你。如果他们发了密码，不要把密码写回聊天，也不要写进通用技能文本。
- 只有 apply 模式且看到成功确认，才把该岗记成已投递。
- apply 模式下，没有站内快捷投递、要去公司自己申请页时：默认用海王模式，简单就填，复杂就跳过并记下原因；用户要求「一家都不能放过」时，再尽量跟完每一家外部页，并告知这会更慢、更容易出错。
- 可选封面信就跳过；必填时只根据简历写一小段事实。必填字段不知道就跳过该岗，不要填假。
- 不要删除跟踪表里的探测行或重复行，除非用户明确要求。
- 不要把整个待审/待投队列预先写成「待你投」或「待投递」。中断后从已落盘的队列续跑，不要当新发现重新全网再扫一遍。
- **节流**：同一招聘域同时只有一个进行中的顶层搜岗/JD 请求；遵守 [references/rate-limit-and-pacing.md](references/rate-limit-and-pacing.md) 的运行默认值（10–20s 间隔、guest 10 分钟 ≤20 次、换词 ≥60s）；429 后只许放慢不许加快；记录 `evidence/request_log.jsonl`（无凭证/PII）。可用 `python3 SKILL_DIR/scripts/pacing_gate.py self-check` 做离线自检。
- **429 / 冷却**：尊重 `Retry-After`；无 Retry-After 响应头时不声称官方等待时长，采用运行级 backoff（30/60/120 秒加随机抖动）：第 1 次 429 后约 30s、第 2 次约 60s（均含抖动）；同一顶层请求**最多 2 次重试**（至多 3 次触及 429），之后该请求/分区 deferred 或域冷却 30 分钟；连续 3 次 429 立即域冷却。冷却期间不轮询，用定时任务在 `next_retry_at` 续跑（见 [references/runtime.md](references/runtime.md)）。不用换号/代理/无头绕过限制。
- **覆盖**：backfill 与 incremental 分文件；按 [references/search-coverage.md](references/search-coverage.md) 维护分区与游标；失败页从 `next_cursor` 续跑；队列空 ≠ 搜索完成；**首轮完成**见 [references/run-modes.md](references/run-modes.md)（collect 不要求投出数）。
- **deferred**：JD 抓取 429/超时/疑似不完整 → `deferred.jsonl`，**不是** `apply_log` 的 `skipped` 或跟踪表「不投」。仅硬不匹配、已核实关闭或用户接受遗漏才可 skipped / 不投。

## 交付

按平台拆开汇报：唯一卡片数、覆盖 summary（complete/truncated/deferred）、deferred 待重试数、标题匹配数、**已收录待你投**数（collect）或成功投出数（apply）、硬规则 skipped/不投数、跨平台重复数、限流导致的分区列表、跟踪表的文件或链接、调研文档的文件或链接、**发现与投递记录**的文件或链接，以及定时任务会在几点跑。说明范围是「计划内搜索」，不是全站已穷尽。不要假定跟踪表一定是 Notion。若跑在用户自己的电脑上，同时提醒他们到点需要开机。collect 结束时主动把带 JD 链接的表和记录文档交给用户，并说明可以说「帮我投」再自动投递。
