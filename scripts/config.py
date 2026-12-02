"""Every model-specific value for this list. The other scripts are generic and read from here."""
import os

ORIGIN = os.environ.get('LAB_ORIGIN', 'https://www.sandbase.ai').rstrip('/')
SITE = 'https://www.sandbase.ai'  # public links in READMEs and docs always use the canonical host

SLUG = 'glm-5-4'
REPO = 'sandbase-lab/awesome-glm-5-4'

CFG = dict(
    slug=SLUG,
    kind='code',
    name='GLM-5.4',
    short='GLM-5.4',  # how the prose refers to the model after the first mention
    vendor='Z.ai',
    model_id='z-ai/glm-5.4',
    repo=REPO,
    repo_url=f'https://github.com/{REPO}',
    campaign='awesome-glm-5-4',
    lab_collection=f'{SITE}/lab/ai-videos/{SLUG}',
    lab_data=f'{ORIGIN}/lab/data/ai-videos/{SLUG}.json',
    media_prefix=f'{SITE}/lab/media/x/{SLUG}/',
    model_page=f'{SITE}/model/z-ai/glm-5.4',
    arena=f'{SITE}/arena/text?models=z-ai%2Fglm-5.4',
    evals=f'{SITE}/leaderboards',
    pelican=f'{SITE}/arena/pelican-test',
    keys=f'{SITE}/console/keys',
    sandbox=f'{SITE}/landing/sandbox',
    lab_home=f'{SITE}/lab/',
    all_collections=f'{SITE}/lab/ai-videos',
    user_agent=f'awesome-glm-5-4-sync/1.0 (+https://github.com/{REPO})',
    html_out='glm-5-4.html',
    max_tokens=128000,  # output budget for the curl example
    max_tokens_limit=None,  # not in the sandbase inspect data this list was built from; fill in from inspect
    context_length=1000000,
    guide_patterns=7,  # numbered sections in docs/prompt-guide.md
    banner_title='Awesome GLM-5.4',
    banner_sub='Videos · prompts · tutorial · model comparison',
    # Finished pieces only on the banner: no comparisons or other models' names.
    banner_skip=('vs', 'versus', 'comparison', 'compar', 'benchmark', 'test', 'opus', 'claude', 'sonnet',
                 'haiku', 'gpt', 'gemini', 'argon', 'deepseek', 'kimi', 'grok', 'qwen', 'glm'),
    not_affiliated={'en': 'Not affiliated with or endorsed by Z.ai.', 'zh-CN': '与 Z.ai 无隶属或背书关系。'},
    # No SandBase blog post on this model exists yet. build_readme.py skips the reading section
    # while this is empty; do not invent links here.
    reading=[],
)

# README and prompt-index copy. Placeholders in {braces} are filled by build_readme.py
# ({name}, {short}, {model_id}, {html_out}, links such as {model_page}, counts {n}/{a}/{p}).
# Every fact here is sourced: `sandbase inspect z-ai/glm-5.4`, the creator posts linked in the
# prompt index and docs, and the list's announcement date. No Evals or Pelican Test row exists yet.
COPY = {
    'en': {
        'switch': 'English · [简体中文](README.zh-CN.md)',
        'tagline': 'A curated list of **GLM-5.4 examples**: videos, prompts and demos made with GLM-5.4, Z.ai\'s model announced on November 23, 2026. Three.js and WebGL 3D scenes, Canvas games, SVG and CSS animation, motion graphics, product pages and comparison tests, most of them written as one self-contained HTML page from a prompt, each one credited to its creator and linked to the original post.',
        'alt': 'Awesome GLM-5.4: videos, prompts, tutorial and model comparison',
        'stats': '**{n} videos** from **{a} creators** · **{p}** with the creator\'s prompt · synced daily from [SandBase Lab]({lab_stats})',
        'start': 'Start here',
        'start_rows': [
            ('Watch the videos', '[Browse by category](#contents) below, or [play them full-size on SandBase Lab]({lab_quickstart})'),
            ('Copy a prompt', '[Prompt index](docs/prompts.md): every video that comes with its prompt'),
            ('Write your own prompt', '[Prompt guide](docs/prompt-guide.md): {guide_patterns} patterns and a fill-in template'),
            ('Make a video', '[Tutorial](docs/tutorial.md): prompt → HTML → MP4, with the API, the arena and a recording script'),
            ('Pick a model', '[GLM-5.4 vs. Step 5 and DeepSeek V4.1 Flash](docs/model-comparison.md): what was measured and what creators reported'),
            ('Try it now', '[Run GLM-5.4 in the Lab arena]({arena_quickstart}), next to other models'),
        ],
        'goal': 'I want to…', 'where': 'Go to',
        'how': 'Click a preview to play the video. Click a title for the post, the prompt and **Recreate** on SandBase Lab. **@handle** links to the creator\'s post on X.',
        'contents': 'Contents',
        'featured': 'Featured',
        'show_all': 'Show all {n}',
        'recreate': 'Recreate a video with {name}',
        'recreate_body': [
            'Every video page on [SandBase Lab]({lab_recreate}) has a **Recreate** button: it sends the post to {short} in the Lab text arena and returns the code, ready to play in the browser.',
            '',
            'With the API, {name} is `{model_id}` on SandBase (OpenAI-compatible). Put a prompt in `prompt.txt`, create a key in the [console]({keys}), and run:',
        ],
        'recreate_after': 'Open `{html_out}` in a browser, or run it in a [SandBase Sandbox]({sandbox}) to keep generated code isolated. The call above asks for 128,000 `max_tokens` to leave room for a long page. Full walkthrough: [tutorial](docs/tutorial.md). Pricing: [model page]({model_page}).',
        'prompt_tag': 'prompt',
        'more': '**[See all {n} on SandBase Lab →]({lab_section})**',
        'faq': 'FAQ',
        'faq_items': [
            ('What is GLM-5.4?', 'GLM-5.4 is Z.ai\'s model, announced on November 23, 2026. It has a 1,000,000-token context window. On SandBase it is `{model_id}`, listed at $1.40 per million input tokens and $4.40 per million output tokens, with cached input read at 0.1857 times the input price. One creator describes it as Z.ai\'s first Loop Transformer, the same 28 layers run twice per token (@gmi_cloud). Source for the price and context: `sandbase inspect z-ai/glm-5.4`.'),
            ('How are these GLM-5.4 videos made?', 'The model doesn\'t render video. Most of these posts describe a web page written as one HTML file (Three.js, WebGL, Canvas or SVG), and the creator records the page playing. See the [tutorial](docs/tutorial.md).'),
            ('Where do I find the prompt for a video?', 'Videos tagged **prompt** come with the creator\'s prompt on their Lab page. The [prompt index](docs/prompts.md) lists all of them.'),
            ('How do I write a good GLM-5.4 prompt?', 'Name one self-contained HTML file and the renderer you want (Three.js, WebGL, Canvas or SVG), describe the scene and the state a recording should catch, ban external assets, and write down the rules the scene must obey. Check the effort setting: creators who ran Max reported long waits, and several needed a second turn. Details and a template: [prompt guide](docs/prompt-guide.md).'),
            ('How do I use the GLM-5.4 API?', 'On SandBase the model id is `{model_id}` on the OpenAI-compatible `/v1/chat/completions` endpoint. One key works for every model. See [Recreate](#recreate) and the [model page]({model_page}).'),
            ('Is GLM-5.4 better than Step 5, DeepSeek V4.1 Flash or Kimi K3.1?', 'Creators disagree, and there is no measured answer yet: the Lab [Evals boards]({evals}) and the [Pelican Test]({pelican}) have no GLM-5.4 row. Creators reported mixed results. One said it beat Kimi K3.1 at 3D modeling, another said Step 5 nailed the physics where GLM-5.4\'s marble floated off the ramp, and a third ran it against DeepSeek V4.1 Flash on one prompt. Details: [model comparison](docs/model-comparison.md).'),
            ('How much does one video cost?', 'Creators report little cost data: one said the cost was N/A for now, and another ran it free on chat.z.ai. The list price on SandBase is $1.40 per million input tokens and $4.40 per million output tokens. Long runs cost more: one creator reported over 70,000 output tokens for a single one-shot page.'),
            ('Can I reuse these videos?', 'No, not by default. They belong to their creators. See [MEDIA-RIGHTS](MEDIA-RIGHTS.md).'),
        ],
        'contribute': 'Suggest a video',
        'contribute_body': 'Know a GLM-5.4 creation that should be here? [Open a submission]({repo_url}/issues/new?template=submit-video.yml) with the original X post. Accepted posts are added on SandBase Lab and show up here on the next daily sync. If this list helped you, a ⭐ helps others find it.',
        'credits': 'Credits & rights',
        'credits_body': [
            'Every video, prompt and post belongs to its creator. Cards credit the author and link to the original post. The MIT license covers this repository\'s scripts only. To correct a credit or remove a video, see [MEDIA-RIGHTS](MEDIA-RIGHTS.md).',
            '{not_affiliated}',
        ],
        'footer': 'Maintained by [SandBase Lab]({lab_home}) · [All AI video collections]({all_collections})',
        'p_title': 'GLM-5.4 prompts',
        'p_switch': 'English · [简体中文](zh-CN/prompts.md) · [← Back to the collection](../README.md)',
        'p_intro': '{n} GLM-5.4 videos whose creators shared the prompt. Open one to read the prompt, watch the video and **Recreate** it with {short} on SandBase Lab. New to prompting {short}? Start with the [prompt guide](prompt-guide.md).',
        'p_note': 'Each entry quotes the creator\'s post as published on X, where the prompt is shared. Some creators describe the task rather than pasting the whole prompt, and some put the full text in a reply: open the post on X to read the thread. Posts keep the creator\'s language.',
        'p_watch': 'Watch',
        'p_open': 'Recreate on SandBase Lab',
    },
    'zh-CN': {
        'switch': '[English](README.md) · 简体中文',
        'tagline': '精选 **GLM-5.4 案例**合集：用 GLM-5.4（Z.ai 的模型，2026 年 11 月 23 日公布）做出的视频、提示词和演示。包括 Three.js 与 WebGL 3D 场景、Canvas 游戏、SVG 与 CSS 动画、动效、产品页面和对比测试，大多是模型根据提示词写成的单文件网页，均注明作者并链接原帖。',
        'alt': 'Awesome GLM-5.4：视频、提示词、教程和模型对比',
        'stats': '共 **{n} 条视频**，来自 **{a} 位创作者** · **{p} 条**附作者提示词 · 每天从 [SandBase Lab]({lab_stats}) 同步',
        'start': '从这里开始',
        'start_rows': [
            ('看视频', '在下方 [按分类浏览](#contents)，或 [在 SandBase Lab 大屏播放]({lab_quickstart})'),
            ('复制提示词', '[提示词索引](docs/zh-CN/prompts.md)：所有附带提示词的视频'),
            ('自己写提示词', '[提示词写法](docs/zh-CN/prompt-guide.md)：{guide_patterns} 条写法和一个填空模板'),
            ('做一个视频', '[教程](docs/zh-CN/tutorial.md)：提示词 → HTML → MP4，含 API、竞技场和录屏脚本'),
            ('选模型', '[GLM-5.4 对比 Step 5 和 DeepSeek V4.1 Flash](docs/zh-CN/model-comparison.md)：实测结果与创作者报告分开呈现'),
            ('马上试试', '[在 Lab 竞技场运行 GLM-5.4]({arena_quickstart})，和其他模型并排对比'),
        ],
        'goal': '我想…', 'where': '去这里',
        'how': '点击预览图播放视频；点击标题前往 SandBase Lab 查看原帖、提示词，并一键 **复刻**；**@作者** 链接到 X 原帖。',
        'contents': '目录',
        'featured': '精选',
        'show_all': '展开全部 {n} 条',
        'recreate': '用 {name} 复刻视频',
        'recreate_body': [
            '[SandBase Lab]({lab_recreate}) 的每个视频页都有 **复刻** 按钮：在 Lab 文本竞技场把帖子内容发给 {short}，返回可在浏览器直接播放的代码。',
            '',
            '用 API 的话，{name} 在 SandBase 上的模型 ID 是 `{model_id}`（兼容 OpenAI）。把提示词写进 `prompt.txt`，在 [控制台]({keys}) 创建 Key，然后运行：',
        ],
        'recreate_after': '用浏览器打开 `{html_out}`，或在 [SandBase Sandbox]({sandbox}) 中运行，让生成的代码保持隔离。上面的示例把 `max_tokens` 设为 128000，给长页面留出空间。完整步骤见 [教程](docs/zh-CN/tutorial.md)，价格见 [模型页]({model_page})。',
        'prompt_tag': '提示词',
        'more': '**[在 SandBase Lab 查看全部 {n} 条 →]({lab_section})**',
        'faq': '常见问题',
        'faq_items': [
            ('GLM-5.4 是什么？', 'GLM-5.4 是 Z.ai 的模型，2026 年 11 月 23 日公布。上下文窗口 100 万 token。在 SandBase 上它是 `{model_id}`，标价为每百万输入 token $1.40、每百万输出 token $4.40，缓存命中的输入按输入价的 0.1857 倍计费。有作者把它描述为 Z.ai 的第一个 Loop Transformer：同样 28 层，每个 token 运行两次（@gmi_cloud）。价格和上下文来源：`sandbase inspect z-ai/glm-5.4`。'),
            ('这些 GLM-5.4 视频是怎么做出来的？', '模型并不直接渲染视频。这些帖子大多描述的是写成一个 HTML 文件的网页（用 Three.js、WebGL、Canvas 或 SVG），作者再把页面播放过程录下来。见[教程](docs/zh-CN/tutorial.md)。'),
            ('在哪里找到视频的提示词？', '标有 **提示词** 的视频，其 Lab 页面上有作者的提示词。[提示词索引](docs/zh-CN/prompts.md) 列出了全部。'),
            ('怎么写好 GLM-5.4 提示词？', '指定输出一个独立的 HTML 文件，并说明用哪个渲染方式（Three.js、WebGL、Canvas 或 SVG）；描述场景和录屏需要捕捉的状态；禁止外部素材；把场景必须遵守的规则写清楚。注意推理强度：开到 Max 的作者报告等待很久，不少人还需要第二轮修改。详细写法和模板见[提示词写法](docs/zh-CN/prompt-guide.md)。'),
            ('怎么调用 GLM-5.4 API？', '在 SandBase 上模型 ID 是 `{model_id}`，使用兼容 OpenAI 的 `/v1/chat/completions` 接口，一个 Key 调用所有模型。见 [复刻](#recreate) 和 [模型页]({model_page})。'),
            ('GLM-5.4 比 Step 5、DeepSeek V4.1 Flash 或 Kimi K3.1 更强吗？', '创作者的结论不一致，而且目前没有实测结论：Lab [Evals 榜单]({evals}) 和 [Pelican Test]({pelican}) 都还没有 GLM-5.4 这一行。创作者报告的结果各不相同：有人说它在 3D 建模上赢过 Kimi K3.1；有人说 Step 5 的物理效果做得更好，GLM-5.4 的弹珠飞离了斜坡；还有人拿它和 DeepSeek V4.1 Flash 在同一提示词上对比。详见[模型对比](docs/zh-CN/model-comparison.md)。'),
            ('做一个视频要花多少钱？', '创作者公布的花费数据很少：有人写的是"暂时无法统计"，另一位是在 chat.z.ai 上免费运行的。SandBase 标价为每百万输入 token $1.40、每百万输出 token $4.40。运行时间长的话花费更高：有作者报告一次生成的页面用了超过 7 万输出 token。'),
            ('可以转用这些视频吗？', '默认不可以，视频归作者所有。见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。'),
        ],
        'contribute': '推荐作品',
        'contribute_body': '发现了应该收录的 GLM-5.4 作品？附上 X 原帖 [提交给我们]({repo_url}/issues/new?template=submit-video.yml)。通过后会先加入 SandBase Lab，下一次每日同步时出现在这里。觉得有用的话，点个 ⭐ 能让更多人看到。',
        'credits': '致谢与权利',
        'credits_body': [
            '所有视频、提示词和帖子归作者所有。每张卡片都注明作者并链接原帖。MIT 许可证只覆盖本仓库的脚本。更正署名或下架视频请见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。',
            '{not_affiliated}',
        ],
        'footer': '由 [SandBase Lab]({lab_home}) 维护 · [全部 AI 视频合集]({all_collections})',
        'p_title': 'GLM-5.4 提示词',
        'p_switch': '[English](../prompts.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)',
        'p_intro': '共 {n} 条 GLM-5.4 视频，作者公开了提示词。打开即可查看提示词、观看视频，并在 SandBase Lab 上用 {short} 一键 **复刻**。第一次写 {short} 提示词？先看 [提示词写法](prompt-guide.md)。',
        'p_note': '每条都按 X 上发布的原文引用作者帖子。有的作者描述的是任务而不是完整提示词，有的把全文放在回复里，请打开 X 原帖查看讨论串。帖子原文保留作者语言。',
        'p_watch': '观看',
        'p_open': '在 SandBase Lab 复刻',
    },
}

# Labels mirror shared/ai-videos.ts VIDEO_CATEGORIES in the Lab repo.
CATEGORIES = {
    '3d-scene': ('3D scenes', '3D 场景'),
    'motion-graphics': ('Motion graphics', '动效'),
    'game': ('Games', '游戏'),
    'ui-demo': ('Product UI', '产品界面'),
    'particles': ('Particles & shapes', '粒子与形状'),
    'data-viz': ('Charts & diagrams', '图表图解'),
    'kinetic-type': ('Kinetic type', '文字动效'),
    'explainer': ('Explainers', '讲解'),
    'launch-film': ('Launch films', '发布片'),
    'short-film': ('Short films', '短片'),
    'music-video': ('Music videos', '音乐视频'),
    'anime': ('Anime', '动画'),
    'action': ('Action', '动作'),
    'ad': ('Ads', '广告'),
    'comparison': ('Tests & comparisons', '测试对比'),
    'showcase': ('Model showcases', '模型展示'),
}


def utm(medium, content=None):
    q = f'utm_source=github&utm_medium={medium}&utm_campaign={CFG["campaign"]}'
    return q + (f'&utm_content={content}' if content else '')
