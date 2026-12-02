# GLM-5.4 vs Step 5, DeepSeek V4.1 Flash and Kimi K3.1

English · [简体中文](zh-CN/model-comparison.md) · [← Back to the collection](../README.md)

Two kinds of evidence, kept apart:

1. **What we measured.** The Lab [Evals boards][evals] show Artificial Analysis data, and the Lab [Pelican Test][pelican] runs the same fixed prompt on every model and scores the result. Small samples, but the same conditions for everyone.
2. **What creators reported.** Head-to-heads posted on X with their own prompts, costs and times. Useful context, not verified by us.

GLM-5.4 was announced on November 23, 2026. The measured side is empty for this model: it has no row on either board yet. The creator side is the only evidence in this list, and it is small and uneven.

## What we measured

**There is no GLM-5.4 row on the Lab Evals boards or the Pelican Test.** Nothing on this page can place it against the frontier. The rows below are rival models from the last measured snapshots, so you can see where the comparison models sit. They predate GLM-5.4's announcement and say nothing about it.

Evals boards, Artificial Analysis snapshot of 2026-10-19 (index v4.3):

| Model (row on the board) | Intelligence Index | Coding | Output speed | Cost per task |
|---|---|---|---|---|
| **GLM-5.4** | **not on the board** | — | — | — |
| GLM-5.3 (Max, previous generation) | 44.8 (#38) | 74.8 (#29) | 95 tok/s (#194) | $2.01 (#160) |
| Claude Opus 5.5 (Max) | 57.6 (#1) | not on the board | 98 tok/s (#187) | $5.98 (#188) |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1 (#36) | — | 230 tok/s (#33) | $0.262 (#74) |
| Kimi K3 (Max) | 43.6 (#45) | 76.2 (#20) | 42 tok/s (#337) | $2.00 (#159) |

What this says, and what it doesn't:

- **Nothing about GLM-5.4's score.** The previous GLM generation sits within a point or two of DeepSeek V4.1 Flash 1017 on the Intelligence Index, and both are far below Opus 5.5. A new model's price and launch claims don't tell you where it lands. Until Artificial Analysis measures it, treat every "beats DeepSeek" claim on X as one creator's single run.
- **Cost per task spans more than 20x across these rows**, from $0.262 for DeepSeek V4.1 Flash to $5.98 for Opus 5.5. That gap is what makes a cheap-per-token model attractive, but it is not a measurement of GLM-5.4.

Pelican Test, rival rows from the snapshot of 2026-10-20 (a score of 0 to 5 from an LLM judge, on an SVG of a pelican riding a bicycle):

| Model | Score | Avg cost |
|---|---|---|
| anthropic/claude-opus-5.5 | 3.46 | $0.223 |
| deepseek/deepseek-v4.1-flash | 3.44 | $0.017 |
| moonshotai/kimi-k3 | 3.21 | — |
| z-ai/glm-5.4 | **no row yet** | — |

The [Pelican Test][pelican] is the closest thing to a same-prompt measurement. It has no GLM-5.4 result yet, so there is nothing to compare it against.

## List price

From `sandbase inspect z-ai/glm-5.4`:

| | Per million tokens |
|---|---|
| Input | $1.40 |
| Output | $4.40 |
| Cached input read | 0.1857 × the input price |

Context window: 1,000,000 tokens. Prices are a list price and can change; the [model page][model] is current.

## What creators reported

Same-prompt comparisons and solo runs posted on X. Numbers are as the creator stated them: different tools, different effort settings, often one run. Click through to watch both results. The posts below are the ones with prompts shared in this collection; they are not a random sample.

| Creator | Task | GLM-5.4 | Rival | Creator's words |
|---|---|---|---|---|
| [@gmi_cloud](https://x.com/gmi_cloud/status/2125744736598409255) | 3D modeling | About 10x longer than the rival; cost "N/A for now" | Kimi K3.1 | "GLM 5.4 just beat Kimi K3.1 at 3D modeling" |
| [@ivanfioravanti](https://x.com/ivanfioravanti/status/2124937274148499896) | Winterlicht Christmas diorama | Max reasoning level; "this took forever" | — | "a second turn is nearly always needed" |
| [@loktar00](https://x.com/loktar00/status/2124956400304398741) | Dungeon game, same prompt as Inkling 2 Mini | — | DeepSeek Flash | No verdict in the post text |
| [@mikenevermiss](https://x.com/mikenevermiss/status/2127653511156342824) | Marble → dominoes → bell chain | Marble floats off the ramp; dominoes clip through each other | Step 5 | Step 5 "nailed the physics" |
| [@Mr_Buzzoni](https://x.com/Mr_Buzzoni/status/2127722538943840301) | Open-world hang glider, one HTML file | — | Step 5 | "this is certified gold" (the visible text doesn't say which model it refers to) |
| [@ivanfioravanti](https://x.com/ivanfioravanti/status/2124785920683520487) | Frogger-style arcade game | Creative sprites and animations | Older GLM-5.2 build | Notes the newer sprites and animations |
| [@cfenghub](https://x.com/cfenghub/status/2125011513195082204) | 20-second launch film, Three.js + GLSL, 3 million particles | About 1.5 hours of thinking for 3,200 lines, then about 1.5 hours of fixes; the 3-million-particle version wouldn't run, so the video used 1 million | — | Asks whether an animation that took nearly 3 hours is worth it (translated) |
| [@qwjcool](https://x.com/qwjcool/status/2124823187016020441) | 3D pelican on a seaside road, ASCII-letter style | Over 6 hours; missed a typo in the brief and made only the car version | Gemini Neon, 25 minutes on the same prompt | Says GLM-5.4 took much longer for less (translated) |
| [@Norwakar](https://x.com/Norwakar/status/2124755842759356504) | Voxel pagoda garden, one HTML file, High effort | Builds in 1s; 117,000 voxels, 47k faces, 0 console errors; free on chat.z.ai | — | "This is insane" |
| [@aijoey](https://x.com/aijoey/status/2124853490165960815) | Game Boy Color device with a game demo | Entered in a three-model face-off | FABLE 5.1, ASTRA 6.2 | Leaves the verdict to viewers |
| [@avenmode](https://x.com/avenmode/status/2125898663318691924) | Isometric Christmas skating park, one shot each | 70,000 output tokens | DeepSeek V4.1 Flash | Headline: "SAME PROMPT. HALF THE TOKENS." The visible text stops before DeepSeek's count |
| [@dragono64v](https://x.com/dragono64v/status/2124832903033204890) | Seven-tier pagoda, Three.js | — | Qwen4 | Good result, but "very easy to overthink"; "much better than Qwen4" (translated) |
| [@atomtanstudio](https://x.com/atomtanstudio/status/2124923821434265682) | 1950s toy release landing page | — | — | "My favorite result for this prompt so far from any model." |
| [@eatmoreduck98](https://x.com/eatmoreduck98/status/2124867138595012839) | Apple Store 3D test | 1 hour 44 minutes | — | Links a live test page (translated) |

What this says:

- **Costs are mostly missing.** Only one post gives a cost ("N/A for now"), and one ran free on chat.z.ai. The output-token count in one post (70,000) is the closest thing to a usage number. Use the list price above with your own token counts.
- **Quality reports split.** Creators praised the 3D scenes and creative animation and called the physics and brief-following weaker. Where a rival was named, the posts that compare on physics or brief adherence favor the rival; the 3D-modeling comparison favors GLM-5.4.
- **Time is the recurring complaint.** Runs of one hour and more appear in most long posts, and several creators needed a second turn.

## Rerun before you trust a comparison

Results move with the setup: effort level, prompt wording and the day of the run. Run the prompt yourself: paste it into the [Lab text arena][arena] with two or three models selected, or see the [tutorial](tutorial.md).

## More measurements

- [Lab Evals boards][evals]: Artificial Analysis data, snapshot 2026-10-19. Search for "GLM" to see the absence yourself.
- [Lab Pelican Test][pelican]: same prompt on every model, scored the same way, with the drawings on screen.
- [All AI video collections on SandBase Lab][collections]: the same list for other models, including [DeepSeek V4.1 Flash][ds-repo] and [Gemini 4 Argon][gemini-repo].

---

Lab data: [Evals boards][evals] (Artificial Analysis, snapshot 2026-10-19) and [Pelican Test][pelican] (snapshot 2026-10-20). Creator data: their posts, linked; not independently verified.

[evals]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[pelican]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[arena]: https://www.sandbase.ai/arena/text?models=z-ai%2Fglm-5.4&utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[model]: https://www.sandbase.ai/model/z-ai/glm-5.4?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[collections]: https://www.sandbase.ai/lab/ai-videos?utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4
[ds-repo]: https://github.com/sandbase-lab/awesome-deepseek-v4.1-flash
[gemini-repo]: https://github.com/sandbase-lab/awesome-gemini4-argon
