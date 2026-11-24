# 运行模式：collect（默认）与 apply

本技能有两种运行模式。未说明时一律按 **`collect`**。

| 模式 | 何时启用 | 做什么 | 不做什么 |
| --- | --- | --- | --- |
| `collect` | **默认**；用户说搜岗、收集、海投名单、只要链接 | 搜岗、读 JD、筛选、去重、写跟踪表与报告 | 不点 Easy Apply / Quick Apply；不把岗记成已投递 |
| `apply` | 用户明确说「帮我投 / 自动投 / 符合就直接投」等 | 在 collect 能力之上，对「待你投」或新发现的可投岗执行 [applying.md](applying.md) | 仍不编造材料；仍遵守节流与成功确认规则 |

开跑前用一句话告诉用户当前模式。从 collect 切到 apply 必须有用户明确授权，不要因「海投」一词在默认清单下自行切模式（「海投」在本技能默认指收集可投名单；若用户同时说「直接投/自动投」再切 apply）。

## collect

1. 只跑用户勾选且已注册的平台（[platforms.md](platforms.md)）。
2. 按 [search-coverage.md](search-coverage.md) 做 backfill / incremental 搜岗覆盖。
3. 读 JD、按 [selection.md](selection.md) 筛选；跨平台时 [dedup.md](dedup.md)。
4. 符合规则且 JD 可读的岗：写入跟踪表，状态 **`待你投`**，**JD 链接必填**；硬不匹配或已关闭：状态 **`不投`** 并备注原因。
5. 队列语义见 [queue.md](queue.md)：可收录岗入队后，终态写表「待你投」或「不投」即出队；**不要**调用 [applying.md](applying.md)。可不写 `apply_log` 的 `applied`；硬规则不投可写 `apply_log` 的 `skipped`，或仅写跟踪表（同一次运行保持一种做法）。
6. 登录：仅当所选平台搜岗/读 JD 需要时才登录（见 [runtime.md](runtime.md)）；登录后仍禁止点申请。

### collect 下首轮（backfill）完成条件

同时满足：

- backfill 计划分区全部 `complete`（见 [search-coverage.md](search-coverage.md)）
- `deferred.jsonl` 无未决 backfill JD/search 重试
- 所有可收录岗（JD 已读、符合规则、非 deferred、非硬重复）均已写入跟踪表终态（`待你投` 或 `不投`）

**不要求**成功投出数。队列暂空不能单独证明完成。

## apply

1. 仅在用户明确授权后启用。可对已有跟踪表中状态为 `待你投` 的行代投，也可在同一次搜岗流程里发现后直接投。
2. 必须在实际使用的那台电脑上完成所选平台登录（[runtime.md](runtime.md)）。
3. 严格按 [applying.md](applying.md) 填写；只有看到成功确认才改状态为 `已投递` 并写 `apply_log` 的 `applied`。
4. 外部页策略沿用 intake：默认海王模式，除非用户选「一家都不能放过」。

### apply 下首轮完成条件

在 collect 完成条件基础上，另要求：用户授权代投的可投递岗全部进入 `apply_log` 终态（`applied` 或硬规则 `skipped`），跟踪表状态与之对齐（`已投递` / `不投`）。

若用户只授权「把表里待你投的投一部分」，完成条件以用户当次指定范围为准，并在报告里写清未投剩余数。

## 增量任务

定时增量默认仍为 **collect**：新岗写入「待你投」。仅当定时任务正文或用户记忆中已写明 apply，或用户之后在对话里授权代投，才在增量里自动投。模板见 [tracker-and-report.md](tracker-and-report.md)。

## 交付口径

- **collect**：汇报「已收录待你投」为主，把跟踪表和 **发现与投递记录** 交给用户；记录里「投递了什么」写「本次未投递」。提示可以说「帮我投」再进入 apply。
- **apply**：另报成功投出数、跳过数与确认原文摘要，并在同一份记录的「投递了什么」列出已确认投出的岗。没有成功确认的不要写入这一节。
