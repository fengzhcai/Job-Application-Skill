# 平台注册表与操作

平台由用户在 intake 中勾选，**不**由投递地区自动决定。只跑「用户已选 **且** 已在下方注册表登记」的平台。未知或未注册的 id：记入偏好「待支持」，告知用户本次不搜，不要编造搜岗或投递流程。

地区仍用于各站搜岗参数（例如 LinkedIn `geoId`），见各站搜索文档。

## 注册表（当前）

| id | 显示名 | 搜岗是否通常需登录 | 搜索文档 | 投递文档（仅 apply） | 地区说明 |
| --- | --- | --- | --- | --- | --- |
| `linkedin` | LinkedIn | 否（guest 接口；遇 429/挑战可改已登录浏览器） | [linkedin-search.md](linkedin-search.md) | [applying.md](applying.md) | 用已确认地区的 geoId；香港必须 `geoId=103291313` |
| `jobsdb` | JobsDB | 是（资料与部分搜岗/投递） | [jobsdb-search.md](jobsdb-search.md) | [applying.md](applying.md) | 站点为 `hk.jobsdb.com`；非香港地区若用户仍选，先说明可能不匹配 |

intake 里用显示名或 id 均可；落盘与跟踪表「平台」列统一写成显示名或稳定 id，同一次运行保持一致。

## 如何加新平台

1. 新增 `references/<site>-search.md`（搜岗路径、分页、卡片字段、限流）。
2. 若支持代投，在 [applying.md](applying.md) 增加该站一节，或单独 `references/<site>-apply.md` 并在注册表「投递文档」列指向它。
3. 在上方注册表增加一行（`id`、显示名、是否需登录搜岗、文档路径、地区限制）。
4. 更新 [intake.md](intake.md) 的可选平台列举，以及跟踪表「平台」枚举说明。

未完成以上步骤前，不得对该站执行搜岗或投递。

## JobsDB（`jobsdb`）

仅当用户勾选本平台时执行。

- 网站是 `hk.jobsdb.com`，由 SEEK 驱动，登录走 `login.seek.com`。求职者登录通常是无密码邮箱验证码。
- **collect**：若搜岗或读 JD 需要登录，按 [runtime.md](runtime.md) 登录，但仍不点 Quick Apply。
- **apply**：还没有账号就先注册。邮箱优先用用户允许使用的 bot 信箱，或用户指定的邮箱。不要擅自用他们的私人邮箱去注册。验证码发到 bot 信箱或已连接的邮箱时，自己去取。Google 等单点登录、passkey 或需要用户本人操作时，让用户接管这台电脑完成。登录后把简历上传到 JobsDB 资料，并设为对雇主可见。职业分类按简历和选岗范围选最接近的一项；拿不准再问一次。
- 怎么搜、如何翻页、卡片里取哪些字段，见 [jobsdb-search.md](jobsdb-search.md)。不要用 `keywords=...&where=All Hong Kong` 判断没有岗。
- 怎么填 Quick Apply、何时不要点外部 Apply，见 [applying.md](applying.md)（仅 apply）。没有 Quick Apply 的 Private Advertiser 广告，跳过一键投递。

## LinkedIn（`linkedin`）

仅当用户勾选本平台时执行。

- 登录走 `https://www.linkedin.com/login`。
- **collect**：优先用公开 guest jobs 接口搜岗；遇 429 或挑战页再按 [linkedin-search.md](linkedin-search.md) 改到已登录浏览器搜。**不要**点 Easy Apply。
- **apply**：用户自行接管时，等他们在浏览器里登完再继续。用户把账号密码或登录方式交给助手时，在这台电脑的浏览器打开登录页并走流程；若要求在手机 App 里点 Yes、发验证码或出现设备确认，把屏幕交给用户完成。登录后确认资料姓名与候选人一致，并把这次的简历上传为 Easy Apply 使用的那份。账号里若已有旧简历，优先换成用户这次交来的那份。投递本身必须在已登录会话里做。
- 搜索用公开的 guest jobs 接口拆近约 30 天、已确认投递地区的岗位卡片；香港必须使用 `geoId=103291313`。完整地址、分页、卡片字段、geoId 解析和 429 处理见 [linkedin-search.md](linkedin-search.md)。
- Easy Apply / 轻松申请见 [applying.md](applying.md)（仅 apply）。平台已显示 Applied / 已申请的，记成已投递或跳过重复，不要再点一次。
- 慢一点操作。LinkedIn 容易限流或再次要求设备确认；遇到就停下来告诉用户，不要死循环。

## 多站通用

- 从岗位范围推出多个搜索词，搜近约 30 天、已确认投递地区的岗位。按当前选岗规则增减关键词，不要只搜一两个词就声称没有岗。只对用户勾选的已注册平台搜岗；勾选 ≥2 个时做跨平台去重。
- 先在平台内按岗位 ID 去重，丢掉超出大约 30 天时间窗的卡片，再按 [dedup.md](dedup.md) 和跟踪表做跨平台去重。
- **collect**：符合规则的岗写入跟踪表「待你投」，JD 链接必填；硬不匹配写「不投」。不要执行申请步骤。
- **apply**：外部申请页「简单就填、复杂就跳」见 [applying.md](applying.md)。外部 ATS 放弃只算跳过，不算投出。可选封面信就跳过；必填时只根据简历写一小段事实。必填字段不知道就跳过该岗并记到表里，不要填假。只有看到成功确认，才把该岗记成已投递。
- 长队列的落盘和续跑见 [queue.md](queue.md)。每发现、收录、投出或跳过一个岗，马上更新跟踪表，并填上正确的「平台」。
