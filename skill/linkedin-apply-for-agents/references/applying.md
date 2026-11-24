# 填写申请与外部申请页

**仅 `apply` 模式或用户明确说「帮我投 / 自动投」时读取并执行本节。** 默认 **`collect` 模式禁止执行本节**：不要点 Easy Apply / Quick Apply / 外部 Apply，不要把岗记成已投递。模式说明见 [run-modes.md](run-modes.md)。

候选人怎么填，只以这份简历和 intake 问到的信息为准。不要编造年限、牌照、语言、地址或证件号。平台登录按 [runtime.md](runtime.md) 在实际使用的那台电脑上完成。不要为了投一个岗去新建需要密码的雇主网站账号。

## LinkedIn Easy Apply / 轻松申请

留在 LinkedIn 站内完成。投递本身必须在已登录会话里做。

1. 打开 `https://www.linkedin.com/jobs/view/{job_id}`，先读现场 JD，再决定投还是不投。若 JD 因 429、超时或页面不完整读失败，按 [queue.md](queue.md) 写入 `deferred.jsonl` 并安排重试，**不要**直接记入 `apply_log` 的 `skipped`。
2. 点 Easy Apply / 轻松申请。多页时按 Next / 下一步走到 Review，核对后再 Submit / 提交。
3. 确认页上当前选中的简历必须是用户这次交来的那份。账号里若还列着旧文件，先换成这次的。
4. 可选的封面信跳过。若系统必填封面信，只根据简历写一小段事实，不要发挥。
5. 筛选题用 intake 和简历里已有的答案：工作身份或签证、期望月薪（问年薪就换算）、可入职时间、电话、邮箱、语言。简历没写粤语，就不要填会粤语。
6. 可选的人口统计或自我识别题留空。若这类题是必填、而用户又没给过答案，跳过该岗，不要代选。
7. 必填字段不知道就跳过该岗，备注 `unknown_required_field`，不要填假。
8. 操作慢一点。LinkedIn 容易限流或再次要求设备确认；遇到验证墙不要死循环。过不去就停下来告诉用户。

只有看到成功确认，才记成已投递。常见原文包括：`申请已提交`、`现已申请`、`Your application was sent`、`application sent`、`您的申请已发送给` 公司名。把页面上的原文记进 `confirmation`。

平台已经显示 Applied / 已申请的，记成已投递并备注「LinkedIn 已显示已申请」，不要再点一次申请。

## JobsDB Quick Apply

留在 JobsDB 站内。路径大致是 `/job/{id}/apply` → 角色要求 → 资料 → 确认 → `/job/{id}/apply/success`。成功页会出现 `Your application has been sent to {公司}`。站内通知邮件的标题也可能是 `Your application was successfully submitted`。

不要盲目点会跳到外部公司申请页的 Apply：JobsDB 有可能在外部表单还没填完时就把该岗标成已申请。没有 Quick Apply 的 Private Advertiser 广告，跳过一键投递。

## CTgoodjobs APPLY NOW

先按 [ctgoodjobs-search.md](ctgoodjobs-search.md) 打开岗位页并读完 JD。站内按钮一般是 `APPLY NOW with Cover Letter` 或 `APPLY NOW without Cover Letter`。优先用不附求职信的那个。只有求职信必填时，才根据简历写一小段事实。

申请前要登录 `https://www.ctgoodjobs.hk/member/login/`。没有账号先问用户用哪个邮箱，不要擅自用私人邮箱注册。发出前核对简历是用户这次交来的那份。没看到成功确认，不要记成已投递。

## OfferToday

先按 [offertoday-search.md](offertoday-search.md) 打开 `https://www.offertoday.com/hk/job/{job_id}` 并读完 JD。站内 Apply Now 留在本站、字段不多、答案都在简历或 intake 里时，可以提交。页面要求登录或注册时先问用户用哪个邮箱或手机。

广告只给 WhatsApp、电话，或跳到公司自己的表单时，按下面的外部申请页规则处理。不要自行发 WhatsApp、打电话或替用户留手机号，除非用户明确要求。没看到成功确认，不要记成已投递。

## Indeed

先按 [indeed-search.md](indeed-search.md) 打开 `https://hk.indeed.com/viewjob?jk={jk}` 并读完 JD。若这岗位已在其他平台收录，按 [dedup.md](dedup.md) 不要再投。

按钮是 Indeed Apply 时，留在 Indeed 内提交，提交前必须已登录。按钮是 Apply on company site，或页面写明要先建 Indeed 账号才能去公司网站时：没有用户同意的账号就不要注册；离开 Indeed 之后按下面的外部申请页规则处理。没看到成功确认，不要记成已投递。

## 外部雇主申请页

没有 JobsDB Quick Apply 或 LinkedIn Easy Apply、要点进公司自己的申请页时，先看用户选的策略。没选就用默认的「海王模式」。Apply 也可能跳到 PageUp、Workday、Avature、北森、Workable、Greenhouse、Taleo、Oracle HCM、Aplitrak 等。

### 海王模式（默认）

看一眼，简单就填，复杂就不要纠结，直接跳过并记成 `external_ats_complex`。外部申请放弃只算跳过，不算投出。

**可以填的简单页**大致是：字段不多，答案在简历或 intake 里都有；不用注册新账号；不用新设密码；一两页就能提交；提交后能看到明确的收到申请原文（例如 `Thanks for applying`、`Thank you for your submission`）。

**应该放弃的复杂页**包括：

- 要注册新账号或设置密码
- 一打开就是 Workday / Taleo / Oracle HCM 等登录墙
- 要上传身份证、护照扫描件，或要录视频、做很长的测评
- 多页大量自定义题，且有必填项简历和 intake 都答不了
- 流程明显填不完，或看不出怎样才算提交成功

不要为了投递去猜一个密码，或在雇主网站上新开账号，除非用户明确要求这么做。

### 一家都不能放过

用户明确要求这个模式时，对每一家外部申请页都尽量跟下去：多页表单继续填，短暂的页面错误可以重试一次，不要因为流程比快捷投递长就立刻放弃。事先告诉用户：这会明显更慢，也更容易在登录墙、验证码、超时或页面结构变化上报错。

即使在这个模式里：

- 仍然不要编造年限、牌照、语言、地址、证件号或密码
- 必填项简历和 intake 都答不了，记下来并跳过该岗，不要填假
- 若必须注册新的雇主网站账号或设置密码，先告诉用户，不要擅自注册
- 若要上传身份证、护照扫描件，或要录视频、做很长的测评，先告诉用户，不要自行发明材料

## 成功才算投出

没看到成功确认，就不要把该岗写成已投递。确认原文原样记下来，不要改写。
