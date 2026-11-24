# CTgoodjobs 搜岗（香港，近约 30 天）

网站是 `https://jobs.ctgoodjobs.hk/`（Career Times）。官方说明：搜岗对非会员开放；在线申请才要注册登录。填写申请见 [applying.md](applying.md)，仅 apply 模式。中断后续跑见 [queue.md](queue.md)。顶层翻页节流与覆盖分区见 [rate-limit-and-pacing.md](rate-limit-and-pacing.md) 与 [search-coverage.md](search-coverage.md)。分区 `platform` 用 `ctgoodjobs`。

这是香港站点。投递地区不是香港时，先告诉用户结果主要是香港职位，再按用户是否仍要搜来决定。

## 怎么搜

用关键词斜杠路径，空格换成连字符，末尾加 `-jobs`。例如：

```
https://jobs.ctgoodjobs.hk/jobs/ai-data-scientist-jobs
https://jobs.ctgoodjobs.hk/jobs/banking-jobs
```

按选岗规则生成多个路径，不要只搜一两个词就声称没有岗。页面上的 Quick Search 也可以用；以实际打开后的结果列表为准，不要编造查询参数。

在浏览器里打开结果页。若直接请求返回 405 或空壳，改用浏览器，不要据此判断没有岗。

时间窗约 30 天。卡片上的相对时间（如 `6d ago`、`14d ago`）超过约 30 天，或标成 `30d+ ago` 的，丢掉。看不出发布时间的，打开岗位页再判断；仍看不出就先收录并在备注写「未见发布日期」，不要假装它在 30 天内。

翻页：只点页面上真实的下一页或分页链接。没有下一页、或下一页不再出现新的岗位链接时，该分区才可标 `complete`。不要自造 `?page=`。

平台内用岗位 ID 去重。规范链接优先写成岗位页上的规范 URL，形如：

```
https://jobs.ctgoodjobs.hk/job/{job_id}/{slug}
```

`job_id` 取路径里的数字 ID（例如 `09968456`）。同一 ID 的不同 slug 算同一岗。

从卡片或岗位页收集：岗位名、公司、地点、发布时间、JD 链接。是否站内申请只在 apply 模式、打开岗位页后判断；collect 不要点 Apply。

## 登录

collect 不登录。apply 且该岗是站内 `APPLY NOW` 时，登录页是 `https://www.ctgoodjobs.hk/member/login/`。没有账号先问用户用哪个邮箱，不要擅自用私人邮箱去注册。
