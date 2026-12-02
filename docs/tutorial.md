# GLM-5.4 tutorial: from prompt to video

English · [简体中文](zh-CN/tutorial.md) · [← Back to the collection](../README.md)

From a prompt to an MP4 in four steps. GLM-5.4 writes a web page; you play it and record it.

## 1. Start from a video you like

Open any title in the [collection](../README.md) to reach its page on [SandBase Lab][lab]: the video, the original post and, when the creator shared one, the prompt. Press **Recreate**. Lab opens the text arena with the post loaded and GLM-5.4 selected. Sign in, run it, and you get the HTML back, with a live preview.

No prompt shared? Write one with the [prompt guide](prompt-guide.md). It has a fill-in template.

## 2. Compare models on the same prompt

In the [text arena][arena], add one or two more models next to GLM-5.4 and run once. Every model gets the same words, and each result shows its cost and time. Creators did this on launch day: several posts in this collection compare GLM-5.4 with another model, including DeepSeek V4.1 Flash and Step 5. This is the quickest way to check a claim from the [comparison page](model-comparison.md) on your own task.

## 3. Or call the API

GLM-5.4 is `z-ai/glm-5.4` on SandBase, OpenAI-compatible.

1. Create a key in the [console][keys] and export it: `export SANDBASE_API_KEY=sk-sb-...`
2. Save your prompt as `prompt.txt`.
3. Run:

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

- `max_tokens: 128000`: the budget covers the whole response, and a full page can be long. Creators in the posts reported runs of an hour and 44 minutes, and more than six hours, and a tight limit gives you a truncated page that you still pay for.
- `--max-time 900`: a long page can take several minutes. Raise it for harness runs.
- `sed '/^```/d'` removes Markdown fences if the model added them.
- `usage` shows the tokens you were billed for. The list price is $1.40 per million input tokens and $4.40 per million output tokens, so one run costs `prompt_tokens × 1.4 / 1,000,000 + completion_tokens × 4.4 / 1,000,000` dollars. Cached input reads at 0.1857 times the input price. Current prices are on the [model page][model].
- Creators ran this model at High and Max effort. Set the effort the way the [model page][model] describes. Max was the slowest setting in the posts.

Open `glm-5-4.html` in a browser. If it is blank, open the developer console: the usual causes are a truncated file (raise `max_tokens`) or a CDN that did not load (ask for everything inline). Check the UI too, not only the render: several creators needed a second turn to fix parts of the page (see [prompt guide §6](prompt-guide.md#6-plan-for-a-second-turn)).

### With the SandBase CLI

The same call through the [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli), which reads `SANDBASE_API_KEY` as well:

```bash
npx -y @sandbaseai/cli@latest inspect z-ai/glm-5.4   # input fields and price, free
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_z_ai_glm_5_4 -f input.json --timeout 900 -o result.json
```

`-o result.json` saves the response; the page is in the assistant message, as with the API.

## 4. Turn the page into a video

Most creators screen-record the page. To get the same clip every time, record it headlessly with [`scripts/record.mjs`](../scripts/record.mjs):

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # or use your installed Chrome: export RECORD_CHANNEL=chrome
node scripts/record.mjs glm-5-4.html glm-5-4.mp4 12 1920 1080   # 12 seconds at 1080p
```

It opens the page at the size you give, records for that many seconds, and converts to H.264 MP4 with ffmpeg. For a clean result, ask in the prompt for an autoplay camera tour or a fixed-length loop (see the [prompt template](prompt-guide.md#a-prompt-to-start-from)), so nothing depends on a mouse.

The recording is picture only. Add audio in the edit. If you record the page yourself, capture the tab audio, not the microphone.

## Run generated code safely

The HTML is code you haven't read. Opening it from disk is usually fine for a single-file page, but it can still load scripts and make network requests. For anything you don't trust, or to run many pages automatically, use a [SandBase Sandbox][sandbox]: an isolated environment with a time limit and no access to your files or keys.

## Share it

Post your video on X with the prompt and mention GLM-5.4. To have it added here, [submit it](https://github.com/sandbase-lab/awesome-glm-5-4/issues/new?template=submit-video.yml); accepted posts go into the Lab collection and show up in this list on the next daily sync.

[lab]: https://www.sandbase.ai/lab/ai-videos/glm-5-4?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[arena]: https://www.sandbase.ai/arena/text?models=z-ai%2Fglm-5.4&utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[model]: https://www.sandbase.ai/model/z-ai/glm-5.4?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[sandbox]: https://www.sandbase.ai/landing/sandbox?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
