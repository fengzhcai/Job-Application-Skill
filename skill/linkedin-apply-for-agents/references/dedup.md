# 跨平台去重

用户勾选了多个已注册平台时，同一份工作只能留下一条。Indeed 经常转载 JobsDB、LinkedIn、CTgoodjobs、OfferToday 或公司官网的同一广告，不能因为链接不同就各收一条。只跑一个平台时，仍做平台内与跟踪表去重。

先在每个平台内按岗位 ID 去重，再把**这次各平台新发现的岗合成一个列表**，和跟踪表一起交给脚本。不要只和旧表比、漏掉同一次搜出来的重复。

```bash
python3 "$SKILL_DIR/scripts/dedup.py" --jobs jobs.json --tracker tracker.json
python3 "$SKILL_DIR/scripts/dedup.py" --self-check
```

`jobs.json` 和 `tracker.json` 都是对象数组，字段至少包括 `company`、`title`、`url`、`platform`。跟踪表行还应有 `status`。脚本会给每条待处理岗位标上是否重复、命中了哪条记录，以及原因。同一批里的直接招聘站会先保留；Indeed 与它们重复时，Indeed 那条标成重复。

判定规则：

- 同一个规范链接算重复。LinkedIn 用岗位数字 ID，JobsDB 用 `/job/{id}`，CTgoodjobs 用 `/job/{id}`，OfferToday 用 `/hk/job/{id}`，Indeed 用 `jk`。同一 ID 上的跟踪参数忽略。
- 同一家公司加实质相同的岗位名算重复，即使链接分属不同网站。公司名忽略大小写、标点和 `Limited` / `Ltd` / `Holdings` / `有限公司` 等后缀，也忽略 `via JobsDB` 这类来源字样和「香港 / Hong Kong」。岗位名忽略末尾的地区。`Assistant RM`、`Assistant Relationship Manager` 与 `ARM` 算同一岗。较短的公司名至少两个词且包含在较长名称里时，也算同一家。
- 若跟踪表或本批已保留的记录是「已投递」或「待你投」，不要在另一个平台再收录/再投，记成「不投」并备注「与 [平台名] 已收录或已投递岗位重复」。
- Indeed 命中原站点时，备注写「与 [平台名] 同一职位，Indeed 为转载」。保留原站点那条和它的 JD 链接。两边都是原站点时，保留先进入跟踪表的那条；都是新发现时保留脚本标成非重复的那条。
- 若表里已是「不投」且原因仍适用，也不要再收录/再投，备注「与 [平台名] 不投记录重复」。
- 同一公司的不同岗位（例如 KYC 与 RM）不算重复，要独立按选岗规则判。

脚本给出 `duplicate: true` 后，仍要看跟踪表状态和原备注是否仍然适用，再写「不投」备注。发现与投递记录里，重复岗不要再列进「找到了什么」的主名单；可以在备注或短列表写跨平台重复数。
