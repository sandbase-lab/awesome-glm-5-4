# GLM-5.4 教程：从提示词到视频

[English](../tutorial.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

四步把提示词变成 MP4。GLM-5.4 写网页，你来播放并录制。

## 1. 从喜欢的视频开始

在[合集](../../README.zh-CN.md)里点任意标题，进入它在 [SandBase Lab][lab] 的页面：视频、原帖，以及作者公开的提示词（如果有）。点 **复刻**，Lab 会打开文本竞技场，自动填好帖子内容并选中 GLM-5.4。登录后运行，就能拿到 HTML，并带实时预览。

作者没有公开提示词？照[提示词写法](prompt-guide.md)自己写一条，里面有填空模板。

## 2. 用同一个提示词对比模型

在[文本竞技场][arena]里，在 GLM-5.4 旁边再加一两个模型，跑一次。所有模型拿到同样的文字，每个结果都显示花费和耗时。发布当天，作者们就是这样做的：本合集里有几条帖子把 GLM-5.4 和另一个模型放在一起对比，包括 DeepSeek V4.1 Flash 和 Step 5。这也是在你自己任务上验证[对比页](model-comparison.md)结论的最快方式。

## 3. 或者直接调用 API

GLM-5.4 在 SandBase 上的模型 ID 是 `z-ai/glm-5.4`，兼容 OpenAI。

1. 在[控制台][keys]创建 Key 并导出：`export SANDBASE_API_KEY=sk-sb-...`
2. 把提示词保存为 `prompt.txt`。
3. 运行：

```bash
jq -n --rawfile prompt prompt.txt '{
  model: "z-ai/glm-5.4",
  max_tokens: 128000,
  messages: [{role: "user", content: $prompt}]
}' |
curl -sS --max-time 900 https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- > response.json

jq -r '.choices[0].message.content' response.json | sed '/^```/d' > glm-5-4.html
jq '.usage' response.json
```

- `max_tokens: 128000`：这个额度覆盖整个响应，完整页面可能很长。帖子里报告过耗时一小时四十四分钟、超过六小时的运行；额度给小了，你会拿到被截断的页面，而且照样为这些 token 付费。
- `--max-time 900`：长页面要跑好几分钟。harness 运行需要更长的超时。
- `sed '/^```/d'` 去掉模型可能加上的 Markdown 代码围栏。
- `usage` 显示计费的 token。标价为每百万输入 token $1.40、每百万输出 token $4.40，因此一次运行的花费为 `prompt_tokens × 1.4 / 1,000,000 + completion_tokens × 4.4 / 1,000,000` 美元。缓存命中的输入按输入价的 0.1857 倍计费。最新价格见[模型页][model]。
- 作者在帖子里使用的推理强度有 High 和 Max。按[模型页][model]的说明设置即可。帖子中 Max 是最慢的设置。

用浏览器打开 `glm-5-4.html`。如果一片空白，打开开发者工具：常见原因是被截断的文件（加大 `max_tokens`）或 CDN 没加载（要求所有资源内联）。也要检查界面，而不只看画面：不少作者需要第二轮修改才能修好页面的部分内容（见[提示词写法 §6](prompt-guide.md#6-预留第二轮修改)）。

### 用 SandBase CLI

同一个调用也可以走 [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli)，它同样读取 `SANDBASE_API_KEY`：

```bash
npx -y @sandbaseai/cli@latest inspect z-ai/glm-5.4   # 输入字段和价格，免费
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_z_ai_glm_5_4 -f input.json --timeout 900 -o result.json
```

`-o result.json` 保存响应；页面在 assistant 消息里，和 API 一样。

## 4. 把页面录成视频

大多数作者是直接录屏。想每次得到一样的片段，可以用 [`scripts/record.mjs`](../../scripts/record.mjs) 无头录制：

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # 或使用本机 Chrome：export RECORD_CHANNEL=chrome
node scripts/record.mjs glm-5-4.html glm-5-4.mp4 12 1920 1080   # 12 秒，1080p
```

它按你给的尺寸打开页面，录指定秒数，再用 ffmpeg 转成 H.264 MP4。想要干净的效果，就在提示词里要求自动镜头巡游或定长循环（见[可以直接用的提示词](prompt-guide.md#可以直接用的提示词)），让整个画面不依赖鼠标。

录制本身只有画面，音频在剪辑里加。如果你自己录页面，记得捕获标签页音频，而不是麦克风。

## 安全运行生成的代码

这段 HTML 是你没读过的代码。单文件页面从本地打开通常没问题，但它仍然可以加载脚本、发起网络请求。对于不完全信任的内容，或者要批量运行很多页面，请使用 [SandBase Sandbox][sandbox]：一个有时限、接触不到你的文件和 Key 的隔离环境。

## 分享

把视频发到 X，附上提示词并 @ GLM-5.4。想被收录，就[提交给我们](https://github.com/sandbase-lab/awesome-glm-5-4/issues/new?template=submit-video.yml)；通过后会先进入 Lab 合集，下一次每日同步时出现在本列表。

[lab]: https://www.sandbase.ai/lab/ai-videos/glm-5-4?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[arena]: https://www.sandbase.ai/arena/text?models=z-ai%2Fglm-5.4&utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[model]: https://www.sandbase.ai/model/z-ai/glm-5.4?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[sandbox]: https://www.sandbase.ai/landing/sandbox?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
