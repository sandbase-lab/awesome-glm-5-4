# GLM-5.4 提示词写法：如何为视频提示 GLM-5.4

[English](../prompt-guide.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

GLM-5.4 不直接输出视频。它写代码，通常是一个用 Three.js、WebGL、Canvas 或 SVG 写成的 HTML 页面，作者再把页面播放过程录下来。发布时，有 14 条视频的作者公开了提示词。下面的写法来自这些帖子，每条都链接到它的来源。随着更多提示词公开，这份指南会继续补充。

## 1. 指明文件和渲染方式

说清楚要什么文件、用哪种渲染方式。点名 Three.js 或 WebGL 的作者得到了 3D 场景，其余作品则来自"单个 HTML 文件"这一要求：

- "Create an ultra high-end premium landing page for a 1950's toy release. Use threejs and/or WebGL."（为一款 1950 年代玩具发布做一个超高端的落地页，使用 threejs 和/或 WebGL）（[@atomtanstudio](https://x.com/atomtanstudio/status/2124923821434265682)）。作者称这是"目前为止任何模型对这个提示词的最佳结果"。
- "voxel pagoda garden, single HTML file"（体素宝塔花园，单个 HTML 文件）（[@Norwakar](https://x.com/Norwakar/status/2124755842759356504)）：一句话同时点明了主题和文件格式。
- 用 Three.js 在 HTML 文件里做的七层中式宝塔（[@dragono64v](https://x.com/dragono64v/status/2124832903033204890)）。作者认为效果不错，但模型"很容易过度思考"。

## 2. 要求单个自包含的 HTML 文件

这里公开的每条提示词都要求单个文件，多数还禁止外部素材。这样页面可以直接从本地打开，录制也能重复：

- "one prompt, one HTML file, Three.js from a CDN / no external models or textures"（一个提示词，一个 HTML 文件，Three.js 从 CDN 加载，不用外部模型或贴图）（[@Mr_Buzzoni](https://x.com/Mr_Buzzoni/status/2127722538943840301)）。
- "Build a Frogger style arcade game in a single self-contained HTML file with inline CSS and JS."（用单个自包含的 HTML 文件做一个 Frogger 风格的街机游戏，CSS 和 JS 内联）（[@ivanfioravanti](https://x.com/ivanfioravanti/status/2124785920683520487)），同一提示词与较早的 GLM-5.2 版本对比。

## 3. 把场景必须遵守的规则写下来

帖子里模型出错的地方，多是物理规律、数量和机制。一位作者给两个模型同一个连锁反应任务，另一个模型物理做得对，GLM-5.4 没有：

- "build a marble → dominoes → bell chain reaction"（做一个弹珠 → 多米诺骨牌 → 铃铛的连锁反应）（[@mikenevermiss](https://x.com/mikenevermiss/status/2127653511156342824)）。作者报告，GLM-5.4 的弹珠飞离了斜坡，多米诺骨牌互相穿插滑落；另一个模型的连锁则干净完成。

需求本身也要仔细核对。有作者要求"一只鹈鹕在海边公路汽车旁，3D，ASCII 字母风格"，并报告 GLM-5.4 没有挑出提示词里的错别字，只做了汽车版本（[@qwjcool](https://x.com/qwjcool/status/2124823187016020441)）。把每个物体和每条规则各写一行，避免有东西被漏掉。

## 4. 让页面自检

这里报告效果最好的一次运行，附带了作者能直接从页面上读到的检查结果。有作者报告一个体素宝塔"builds in 1s"，并且"0 console errors"（[@Norwakar](https://x.com/Norwakar/status/2124755842759356504)）。请在提示词里也加上同样的检查：零 console 错误，每个控件都能用，并列出测试过的项目。

## 5. 选好推理强度，预估等待时间

推理强度对运行时间的影响，大过提示词本身。有作者开到 Max，说"this took forever"（太慢了）（[@ivanfioravanti](https://x.com/ivanfioravanti/status/2124937274148499896)）。另一位用 High，说"HIGH effort. Not Max"，并报告场景"builds in 1s"（[@Norwakar](https://x.com/Norwakar/status/2124755842759356504)）。第三位报告运行时间约为十倍，并把原因归于模型结构（[@gmi_cloud](https://x.com/gmi_cloud/status/2125744736598409255)）。

- 先从 High 开始。只有第一版已经接近、还需要更深入的思考时，再切到 Max。
- `max_tokens` 要给足整次运行的额度。一次生成的页面可能耗时很长，[教程](tutorial.md)里的调用给的是 128,000。

## 6. 预留第二轮修改

多数公开过过程的作者都需要后续修改。有人说"a second turn is nearly always needed to fix up some parts, but the overall result is pretty good"（几乎总要第二轮修补一些部分，但整体效果不错）（[@ivanfioravanti](https://x.com/ivanfioravanti/status/2124937274148499896)）。另一位先花了将近一个半小时思考并写出约 3200 行，又花了一个半小时修改。300 万粒子的版本最终跑不起来，视频只用了 100 万粒子（[@cfenghub](https://x.com/cfenghub/status/2125011513195082204)）。

后续修改要写成具体的失败项（"弹珠飞离了斜坡"），而不是"做得更好"。这样更快，也不容易弄坏已经正常的部分。

## 7. 给出具体的创作要求，并禁止套路

具体的名词和明确的质量标准，效果最好。有作者把世界、飞行和操作分成独立的几行："a spring valley on a sunny morning / lavender and wheat fields, forests / a river with a waterfall / a village with windmills and a castle ruin"（阳光明媚的早晨，春天的山谷 / 薰衣草和麦田、森林 / 一条带瀑布的河 / 一个有风车和城堡遗址的村庄）（[@Mr_Buzzoni](https://x.com/Mr_Buzzoni/status/2127722538943840301)）。另一位在三模型对比中要求"realistic gameboy color device with a demo of a gameboy color game on screen"（写实的 Game Boy Color 设备，屏幕上运行一个游戏演示）（[@aijoey](https://x.com/aijoey/status/2124853490165960815)）。前面的落地页提示词还加了"Avoid AI cliches"（避免 AI 套路）（[@atomtanstudio](https://x.com/atomtanstudio/status/2124923821434265682)）。

## 可以直接用的提示词

```text
把 [主题] 做成一个从磁盘直接打开就能跑的独立 HTML 文件。

渲染：[Three.js / WebGL / Canvas / SVG]。需要 3D 时，用 CDN import map 以 ES module 引入 Three.js，不要其他库。
画面：[风格、材质、光照、配色]。避免 [不想要的套路]。
场景：[逐条列出每个物体及其位置]。
运动：[什么在动、怎么动]。加载后自动播放 [10] 秒的镜头巡游，然后循环。
交互：[按键、鼠标或点击的行为]。
规则：[场景必须遵守的物理、数量和机制，每条一行]。

技术：
- 不要外部图片、字体、模型或音频。贴图用代码生成，声音用 Web Audio。
- 铺满视口、不出现滚动条、笔记本上 60 fps。
- 完成前自检：页面加载零 console 错误，每个操作都可用，并列出你测试过的内容。
- 只返回完整的 HTML，从 <!DOCTYPE html> 到 </html>，不要省略。
```

可以到 [Lab 文本竞技场](https://www.sandbase.ai/arena/text?models=z-ai%2Fglm-5.4&utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4)，选中 GLM-5.4 和一两个其他模型，把这段提示词并排对比；用 API 的方式见[教程](tutorial.md)。

## 参数设置

- **推理强度。** 作者报告过 High 和 Max。Max 的运行最慢；这里 High 的那次运行报告了 0 个 console 错误（[@Norwakar](https://x.com/Norwakar/status/2124755842759356504)）。
- **输出预算。** 长运行会产生大量 token。有作者报告一个页面用了 70,000 个输出 token（[@avenmode](https://x.com/avenmode/status/2125898663318691924)）。除非你确定页面很小，否则 `max_tokens` 保持 128,000。
- **迭代。** 预留第二轮修改（见 §6）。每一轮保持同样的规则，避免修改时偏离原来的要求。

---

引文均为短摘录并注明作者，完整提示词和视频请点链接。中文、日文原文的翻译为我们所做。
