# GLM-5.4 对比 Step 5、DeepSeek V4.1 Flash 和 Kimi K3.1

[English](../model-comparison.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

两类证据，分开呈现：

1. **我们测到的。** Lab [Evals 榜单][evals] 展示 Artificial Analysis 的数据；Lab [Pelican Test][pelican] 用同一份固定提示词跑每个模型并给结果打分。样本不大，但所有人的条件一致。
2. **创作者报告的。** 发在 X 上的同提示词对比和单项运行，附他们自己的花费和耗时。有参考价值，但我们没有验证。

GLM-5.4 于 2026 年 11 月 23 日公布。这个模型在实测一侧是空的：两个榜单上都还没有它的行。本列表里唯一的证据来自创作者，数量不多，结论也不统一。

## 我们测到的

**Lab Evals 榜单和 Pelican Test 上都没有 GLM-5.4 这一行。** 本页没有任何数字能把它和前沿模型排在一起。下面的行是最近一次实测快照中的对手模型，让你看到它们所处的位置。这些快照早于 GLM-5.4 的公布，也无法说明它的表现。

Evals 榜单，Artificial Analysis 2026-10-19 快照（指数版本 v4.3）：

| 模型（榜单上的行） | 智能指数 | 编码 | 输出速度 | 单任务成本 |
|---|---|---|---|---|
| **GLM-5.4** | **不在榜上** | — | — | — |
| GLM-5.3 (Max，上一代) | 44.8（第 38） | 74.8（第 29） | 95 tok/s（第 194） | $2.01（第 160） |
| Claude Opus 5.5 (Max) | 57.6（第 1） | 不在榜上 | 98 tok/s（第 187） | $5.98（第 188） |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1（第 36） | — | 230 tok/s（第 33） | $0.262（第 74） |
| Kimi K3 (Max) | 43.6（第 45） | 76.2（第 20） | 42 tok/s（第 337） | $2.00（第 159） |

这说明什么、不说明什么：

- **不能说明 GLM-5.4 的分数。** 上一代 GLM 在智能指数上与 DeepSeek V4.1 Flash 1017 只差不到一分，两者都远低于 Opus 5.5。新模型的价格和发布说法并不能告诉你它落在哪里。在 Artificial Analysis 测到它之前，X 上每一条"打赢 DeepSeek"都只是某位创作者的单次运行。
- **这些行里，单任务成本最高最低相差 20 倍以上**，从 DeepSeek V4.1 Flash 的 $0.262 到 Opus 5.5 的 $5.98。这种差距正是按 token 计价便宜的模型有吸引力的地方，但它并不是对 GLM-5.4 的测量。

Pelican Test，2026-10-20 快照中的对手行（LLM 裁判对"骑自行车的鹈鹕" SVG 打 0 到 5 分）：

| 模型 | 得分 | 平均成本 |
|---|---|---|
| anthropic/claude-opus-5.5 | 3.46 | $0.223 |
| deepseek/deepseek-v4.1-flash | 3.44 | $0.017 |
| moonshotai/kimi-k3 | 3.21 | — |
| z-ai/glm-5.4 | **暂无结果** | — |

[Pelican Test][pelican] 是最接近同条件实测的一项。它目前还没有 GLM-5.4 的结果，因此没有可比较的数字。

## 标价

来自 `sandbase inspect z-ai/glm-5.4`：

| | 每百万 token |
|---|---|
| 输入 | $1.40 |
| 输出 | $4.40 |
| 缓存命中的输入 | 输入价的 0.1857 倍 |

上下文窗口：100 万 token。价格为标价，可能调整；[模型页][model]为准。

## 创作者报告的

发在 X 上的同提示词对比和单项运行。数字按创作者自述：工具不同，推理强度不同，往往只跑一次。点进链接可以两边一起看。下表是本合集里公开了提示词的帖子，并非随机样本。

| 创作者 | 任务 | GLM-5.4 | 对手 | 创作者的话 |
|---|---|---|---|---|
| [@gmi_cloud](https://x.com/gmi_cloud/status/2125744736598409255) | 3D 建模 | 耗时约为对手的 10 倍；成本"暂时无法统计" | Kimi K3.1 | "GLM 5.4 just beat Kimi K3.1 at 3D modeling"（GLM 5.4 在 3D 建模上赢了 Kimi K3.1） |
| [@ivanfioravanti](https://x.com/ivanfioravanti/status/2124937274148499896) | Winterlicht 圣诞主题立体场景 | Max 推理；"this took forever"（太慢了） | — | "a second turn is nearly always needed"（几乎总要第二轮修改） |
| [@loktar00](https://x.com/loktar00/status/2124956400304398741) | 地牢游戏，与 Inkling 2 Mini 同一提示词 | — | DeepSeek Flash | 帖子正文没有结论 |
| [@mikenevermiss](https://x.com/mikenevermiss/status/2127653511156342824) | 弹珠 → 多米诺骨牌 → 铃铛连锁 | 弹珠飞离斜坡；多米诺骨牌互相穿插 | Step 5 | Step 5 "nailed the physics"（物理做得很好） |
| [@Mr_Buzzoni](https://x.com/Mr_Buzzoni/status/2127722538943840301) | 开放世界滑翔伞游戏，单个 HTML 文件 | — | Step 5 | "this is certified gold"（可见正文未说明指哪个模型） |
| [@ivanfioravanti](https://x.com/ivanfioravanti/status/2124785920683520487) | Frogger 风格街机游戏 | 精灵图和动画很有创意 | 较早的 GLM-5.2 版本 | 指出新版的精灵和动画更有创意 |
| [@cfenghub](https://x.com/cfenghub/status/2125011513195082204) | 20 秒发布片，Three.js + GLSL，300 万粒子 | 思考近 1.5 小时写出 3200 行，又修了约 1.5 小时；300 万粒子版本跑不起来，视频用了 100 万 | — | 问近 3 小时做的动效值不值 |
| [@qwjcool](https://x.com/qwjcool/status/2124823187016020441) | 海边公路上的 3D 鹈鹕，ASCII 字母风格 | 超过 6 小时；没挑出需求中的错别字，只做了汽车版本 | Gemini Neon，同一提示词 25 分钟 | 说 GLM-5.4 用时更长、结果更少 |
| [@Norwakar](https://x.com/Norwakar/status/2124755842759356504) | 体素宝塔花园，单个 HTML 文件，High 强度 | "builds in 1s"；117,000 个体素，4.7 万个面，0 个 console 错误；chat.z.ai 上免费 | — | "This is insane"（太离谱了） |
| [@aijoey](https://x.com/aijoey/status/2124853490165960815) | Game Boy Color 设备加游戏演示 | 参加三模型对决 | FABLE 5.1、ASTRA 6.2 | 结论留给观众 |
| [@avenmode](https://x.com/avenmode/status/2125898663318691924) | 等距圣诞滑冰场，各一次生成 | 70,000 个输出 token | DeepSeek V4.1 Flash | 标题："SAME PROMPT. HALF THE TOKENS."（同一提示词，只用一半 token）；可见正文在 DeepSeek 的数字前截止 |
| [@dragono64v](https://x.com/dragono64v/status/2124832903033204890) | 七层宝塔，Three.js | — | Qwen4 | 效果不错，但"很容易过度思考"；"比 Qwen4 好很多" |
| [@atomtanstudio](https://x.com/atomtanstudio/status/2124923821434265682) | 1950 年代玩具发布落地页 | — | — | "My favorite result for this prompt so far from any model."（这个提示词目前为止任何模型里我最喜欢的结果） |
| [@eatmoreduck98](https://x.com/eatmoreduck98/status/2124867138595012839) | Apple Store 3D 测试 | 1 小时 44 分钟 | — | 附可直接访问的测试页面 |

这说明什么：

- **成本数据大多缺失。** 只有一条帖子给出了成本（"暂时无法统计"），另有一位在 chat.z.ai 上免费运行。一条帖子中的 70,000 输出 token 是最接近用量的数字。请按上面的标价，用你自己的 token 数计算。
- **质量评价分歧。** 作者称赞 3D 场景和有创意的动画，但认为在物理规律和遵循需求方面较弱。凡是点名对手的物理或需求遵循对比，都偏向对手；3D 建模的对比则偏向 GLM-5.4。
- **耗时是反复出现的抱怨。** 大多数长帖都提到一小时以上的运行，不少作者需要第二轮修改。

## 重跑一次再相信对比

结果会随设置变化：推理强度、提示词措辞，甚至运行当天都有影响。自己跑一遍：把提示词粘到 [Lab 文本竞技场][arena]，选两三个模型；或者按[教程](tutorial.md)用 API。

## 更多实测

- [Lab Evals 榜单][evals]：Artificial Analysis 数据，2026-10-19 快照。搜索 "GLM" 可以亲眼看到它不在榜上。
- [Lab Pelican Test][pelican]：同一提示词、同一评分方式，画作直接展示。
- [SandBase Lab 上的全部 AI 视频合集][collections]：其他模型的同类列表，包括 [DeepSeek V4.1 Flash][ds-repo] 和 [Gemini 4 Argon][gemini-repo]。

---

Lab 数据：[Evals 榜单][evals]（Artificial Analysis，2026-10-19 快照）与 [Pelican Test][pelican]（2026-10-20 快照）。创作者数据：他们本人的帖子，已附链接，未经我们独立验证。

[evals]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[pelican]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[arena]: https://www.sandbase.ai/arena/text?models=z-ai%2Fglm-5.4&utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[model]: https://www.sandbase.ai/model/z-ai/glm-5.4?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[collections]: https://www.sandbase.ai/lab/ai-videos?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[ds-repo]: https://github.com/sandbase-lab/awesome-deepseek-v4.1-flash
[gemini-repo]: https://github.com/sandbase-lab/awesome-gemini4-argon
