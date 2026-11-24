# Indeed 搜岗（香港站，近约 30 天）

香港站是 `https://hk.indeed.com/`。Indeed 会汇总公司官网和其他招聘站的广告，所以同一份工作经常和 JobsDB、LinkedIn、CTgoodjobs、OfferToday 重复。收录前必须按 [dedup.md](dedup.md) 做跨平台查重；原站点那条留下，Indeed 转载标成重复。填写申请见 [applying.md](applying.md)，仅 apply 模式。中断后续跑见 [queue.md](queue.md)。顶层翻页节流与覆盖分区见 [rate-limit-and-pacing.md](rate-limit-and-pacing.md) 与 [search-coverage.md](search-coverage.md)。分区 `platform` 用 `indeed`。

这是香港站点。投递地区不是香港时，先告诉用户 `hk.indeed.com` 搜的是香港职位，再按用户是否仍要搜来决定。不要改用第三方抓取 API。

## 怎么搜

官方搜索参数：`q` 是关键词，`l` 是地点，`fromage` 是发布距今天数。首轮用近 30 天：

```
https://hk.indeed.com/jobs?q={URL编码的词}&l=Hong%20Kong&fromage=30&sort=date
```

地点用已确认的投递地区。香港写 `Hong Kong`。按选岗规则生成多个 `q`，不要只搜一两个词就声称没有岗。

在浏览器里打开结果页。若出现 Security Check、验证码或登录墙，停在该分区，标 `truncated` 或 `deferred`，告诉用户。不要循环重试，不要为了翻页去注册。

翻页只跟页面上的下一页。下一页地址里的 `start` 是偏移，从失败的那个 `start` 续跑，不要跳页。没有新的 `jk` 时，该分区才可标 `complete`。若第二页起跳到 `secure.indeed.com/auth`，停止继续翻页并标明未登录所以后面的页没搜到；collect 不为此注册。

平台内用 `jk` 去重。同一 `jk` 的赞助卡和普通卡只留一条。规范链接写成：

```
https://hk.indeed.com/viewjob?jk={jk}
```

`jk` 从 `viewjob?jk=` 或 `clk?jk=` 读取，一般是 16 位十六进制。丢掉跟踪参数。

从卡片或岗位页收集：岗位名、公司、地点、发布时间、JD 链接。`fromage=30` 已经限制约 30 天；卡片若仍明显更旧，丢掉。看不出日期的先收录，备注「未见发布日期」。

collect 只读 JD。不要点 Apply、Indeed Apply 或 Apply on company site，也不要上传简历。
