# OfferToday 搜岗（香港，近约 30 天）

网站是 `https://www.offertoday.com/`。香港中文结果用 `/hk/`。填写申请见 [applying.md](applying.md)，仅 apply 模式。中断后续跑见 [queue.md](queue.md)。顶层翻页节流与覆盖分区见 [rate-limit-and-pacing.md](rate-limit-and-pacing.md) 与 [search-coverage.md](search-coverage.md)。分区 `platform` 用 `offertoday`。

这是香港站点。投递地区不是香港时，先告诉用户结果主要是香港职位，再按用户是否仍要搜来决定。

## 怎么搜

用关键词斜杠路径，空格换成连字符，末尾加 `-jobs`。中文关键词放进路径并做 URL 编码。例如：

```
https://www.offertoday.com/hk/search/seo-specialist-jobs
https://www.offertoday.com/hk/search/%E5%85%A8-jobs
```

未加关键词的总列表是 `https://www.offertoday.com/hk/search`。不要只用这一页就声称覆盖了选岗范围；仍要按选岗规则搜多个词。

在浏览器里打开结果页。页面若是前端渲染，等列表出现再取卡片；空壳不要当成没有岗。

翻页：只点页面上真实的下一页。若下一页 URL 带 `/t2`、`/t3` 这类后缀，就跟着走，不要跳号。没有新的 `/hk/job/` 链接时，该分区才可标 `complete`。不要自造页码参数。

平台内用岗位 ID 去重。规范链接写成：

```
https://www.offertoday.com/hk/job/{job_id}
```

`job_id` 是 `/hk/job/` 后面的那段（可能含 `=` 或 URL 编码）。同一 ID 只留一条。

从卡片或岗位页收集：岗位名、公司、地点、薪资（若有）、JD 链接。雇主「近 3 日活跃」是回复活跃度，不是发布时间；不要拿它过滤 30 天窗。卡片或 JD 上有发布日期的，丢掉明显超过约 30 天的。没有发布日期的先收录，备注「未见发布日期」。

collect 只打开岗位页读 JD，不要点 Apply、不要发站内消息、不要拨打或 WhatsApp 页面上的电话。
