# GLM-5.4 prompt guide: how to prompt GLM-5.4 for video

English · [简体中文](zh-CN/prompt-guide.md) · [← Back to the collection](../README.md)

GLM-5.4 doesn't output video. It writes code, usually one HTML page with Three.js, WebGL, Canvas or SVG, and the creator records that page playing. At launch, creators shared prompts for 14 of the videos in this collection. The patterns below come from those posts, and each one links to the post it came from. The guide grows as more prompts are shared.

## 1. Name the format and the renderer

Say what file you want and which renderer it uses. Creators who named Three.js or WebGL got 3D scenes, and the other pieces came from naming a single HTML file:

- "Create an ultra high-end premium landing page for a 1950's toy release. Use threejs and/or WebGL." ([@atomtanstudio](https://x.com/atomtanstudio/status/2124923821434265682)). The creator called it "my favorite result for this prompt so far from any model."
- "voxel pagoda garden, single HTML file" ([@Norwakar](https://x.com/Norwakar/status/2124755842759356504)): a short brief that named both the subject and the file format.
- A seven-tier Chinese pagoda built with Three.js in an HTML file ([@dragono64v](https://x.com/dragono64v/status/2124832903033204890)). The creator said the result was good but that the model "overthinks easily".

## 2. Ask for one self-contained HTML file

Every prompt shared here asks for a single file, and most ban outside assets. That keeps the page running from disk and makes a recording repeatable:

- "one prompt, one HTML file, Three.js from a CDN / no external models or textures" ([@Mr_Buzzoni](https://x.com/Mr_Buzzoni/status/2127722538943840301)).
- "Build a Frogger style arcade game in a single self-contained HTML file with inline CSS and JS." ([@ivanfioravanti](https://x.com/ivanfioravanti/status/2124785920683520487)), a comparison against an older GLM-5.2 build on the same prompt.

## 3. Write down the rules the scene must obey

Physics, counts and mechanics are where the model failed in the posts. One creator gave both models the same chain-reaction job. The other model got the physics right, and GLM-5.4 did not:

- "build a marble → dominoes → bell chain reaction" ([@mikenevermiss](https://x.com/mikenevermiss/status/2127653511156342824)). The creator reported that the marble floated off the ramp and the dominoes clipped through each other, while the other model's chain ran clean.

Brief checks matter too. One creator asked for a 3D pelican on a seaside road in ASCII-letter style, and reported that GLM-5.4 missed a typo in the brief and made only the car version ([@qwjcool](https://x.com/qwjcool/status/2124823187016020441), translated). Write each object and rule as its own line, so nothing can be dropped.

## 4. Ask the page to check itself

The best-reported run here came with a check the creator could read off the page. One creator reported a voxel pagoda that "builds in 1s" with "0 console errors" ([@Norwakar](https://x.com/Norwakar/status/2124755842759356504)). Ask for the same check in the prompt: zero console errors, every control working, and a short list of what it tested.

## 5. Pick the effort level and budget the wait

Effort settings changed the run time more than the prompt did. One creator ran Max and said "this took forever" ([@ivanfioravanti](https://x.com/ivanfioravanti/status/2124937274148499896)). Another ran High, said "not Max", and reported a scene that "builds in 1s" ([@Norwakar](https://x.com/Norwakar/status/2124755842759356504)). A third reported about ten times longer runs and attributed it to the model's design ([@gmi_cloud](https://x.com/gmi_cloud/status/2125744736598409255)).

- Start with High. Move to Max only when the first page is close and needs more depth.
- Set `max_tokens` high enough for the whole run. A one-shot page can take a long time, and the call in the [tutorial](tutorial.md) asks for 128,000.

## 6. Plan for a second turn

Most creators who posted their process needed a follow-up. One said "a second turn is nearly always needed to fix up some parts, but the overall result is pretty good" ([@ivanfioravanti](https://x.com/ivanfioravanti/status/2124937274148499896)). Another spent nearly an hour and a half thinking and writing about 3,200 lines, then spent another hour and a half fixing them. The three-million-particle version still would not run, so the video used one million ([@cfenghub](https://x.com/cfenghub/status/2125011513195082204), translated).

Write the follow-up as a list of specific failures ("the marble floats off the ramp"), not "make it better". It is faster and less likely to break what already works.

## 7. Set a concrete brief and ban the clichés

Concrete nouns and a clear quality bar gave the strongest results. One creator listed the world, flight and controls as separate lines: "a spring valley on a sunny morning / lavender and wheat fields, forests / a river with a waterfall / a village with windmills and a castle ruin" ([@Mr_Buzzoni](https://x.com/Mr_Buzzoni/status/2127722538943840301)). Another asked for a "realistic gameboy color device with a demo of a gameboy color game on screen" in a three-model face-off ([@aijoey](https://x.com/aijoey/status/2124853490165960815)). The landing-page prompt above added "Avoid AI cliches" ([@atomtanstudio](https://x.com/atomtanstudio/status/2124923821434265682)).

## A prompt to start from

```text
Build [subject] as ONE self-contained HTML file that opens directly from disk.

Renderer: [Three.js / WebGL / Canvas / SVG]. Use Three.js as an ES module from a CDN import map if you need 3D. No other libraries.
Look: [style, materials, lighting, palette]. Avoid [clichés you don't want].
Scene: [list each object and where it sits].
Motion: [what moves and how]. Autoplay a [10]-second camera tour on load, then loop.
Interaction: [keys, mouse or click behavior].
Rules: [the physics, counts and mechanics the scene must obey, one per line].

Technical:
- No external images, fonts, models or audio. Generate textures in code and sound with Web Audio.
- Fill the viewport, no scrolling, 60 fps on a laptop.
- Before you finish, check that the page loads with zero console errors, that every control works, and list what you tested.
- Return only the complete HTML, from <!DOCTYPE html> to </html>. Do not abbreviate.
```

Try it on the [Lab text arena](https://www.sandbase.ai/arena/text?models=z-ai%2Fglm-5.4&utm_source=github&utm_medium=docs&utm_campaign=awesome-glm-5-4) with GLM-5.4 and one or two other models selected, or with the API in the [tutorial](tutorial.md).

## Settings

- **Effort.** Creators reported High and Max. The Max runs were the slowest. The High run here reported 0 console errors ([@Norwakar](https://x.com/Norwakar/status/2124755842759356504)).
- **Output budget.** Long runs produce many tokens. One creator reported 70,000 output tokens for a single page ([@avenmode](https://x.com/avenmode/status/2125898663318691924)). Keep `max_tokens` at 128,000 unless you know your page is small.
- **Iteration.** Plan for a second turn (§6). Keep the same rules in every turn so the fixes don't drift.

---

Quotes are short excerpts credited to their authors; follow the links for full prompts and videos. Translations from Chinese are ours.
