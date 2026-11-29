# schoolnot.top v1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 上线 schoolnot.top：首页 + Kids 每日双语区（自动发布）+ 成人文章区（网页后台发文），为课程/活动/比赛/证书预留扩展。

**Architecture:** Astro 静态站，内容为仓库内 Markdown 内容集合；GitHub 私有仓库 `schoolnot-site`；Cloudflare Pages 自动构建；Pages CMS 作网页后台；Kids 定时任务用 Python 脚本把当期内容写入仓库并推送。

**Tech Stack:** Astro 5、TypeScript、Vitest、@fontsource（自托管字体）、Python 3 + Pillow + pytest、Pages CMS、Cloudflare Pages。

**Spec:** `docs/superpowers/specs/2026-11-29-schoolnot-site-design.md`

## Global Constraints
- 输出纯静态（`output: 'static'`），`dist/` 可原样放到阿里云 OSS。
- 不引用 `fonts.googleapis.com`、`fonts.gstatic.com` 或任何境外 CDN 脚本。
- 图卡存为 WebP，单张 ≤ 250KB，路径 `public/kids/day-NN/PNN.webp`。
- 网站显示名集中在 `src/site.config.ts` 一处（备案时可能要改名）。
- 预留路由 `/courses` `/events` `/competitions` `/certificates` 只出现在 `nav` 配置里，`visible: false`，v1 不生成页面。
- 页面内容不得含孩子正脸照片、全名、学校、住址。
- 手机优先：375px 宽下无横向滚动。

## Review Focus
1. Kids 期数 ≥ 10 时排序：Day 10 必须排在 Day 9 之后（按数字不是字符串）——Task 1 测试。
2. 后台上传的大图（如 5MB 手机照片）——Pages CMS 媒体目录限定 `public/uploads/notes`，Task 5 写明；文章页图片 `max-width:100%`，Task 2 检查 375px 无横滚。
3. 同一天定时任务重跑：发布脚本对已存在的 `day-NN` 覆盖而不是生成重复期——Task 3 测试。
4. 文章含中英混排长链接/长单词撑破手机屏——Task 2 正文 `overflow-wrap:anywhere`，Task 2 测试检查 CSS。
5. 草稿：成人文章 `draft: true` 不应出现在列表和生成页面——Task 1 测试。

---

### Task 1: 项目骨架与内容模型

**Files:**
- Create: `package.json`, `astro.config.mjs`, `tsconfig.json`, `src/site.config.ts`, `src/content.config.ts`, `src/lib/content.ts`
- Test: `tests/content.test.ts`

**Interfaces:**
- Produces:
  - `site` 对象：`{ name: string; tagline: string; nav: {label: string; href: string; visible: boolean}[] }`
  - 集合 `kids`：`{ day: number; titleEn: string; titleZh: string; domain: string; ages: string; date: Date; cards: string[] }`
  - 集合 `notes`：`{ title: string; date: Date; tags: string[]; cover?: string; summary?: string; draft: boolean }`
  - `sortKids(entries) -> entries`（按 `day` 降序）、`publishedNotes(entries) -> entries`（去掉 draft，按 date 降序）

- [ ] Step 1: 写测试 `sortKids orders day 10 after day 9 numerically`（输入 day 9、10、2 → 输出 [10,9,2]）；`publishedNotes drops drafts`；`reserved nav items are hidden`（四个预留 href 的 visible 全为 false）。
- [ ] Step 2: `npx vitest run` → FAIL。
- [ ] Step 3: `npm create astro@latest`（minimal, TS strict），加 vitest；实现上述配置与函数。
- [ ] Step 4: `npx vitest run` → PASS；`npm run build` 成功。
- [ ] Step 5: commit `feat: scaffold astro site and content model`。

### Task 2: 布局与页面

**Files:**
- Create: `src/layouts/Base.astro`, `src/layouts/Kids.astro`, `src/layouts/Notes.astro`, `src/styles/kids.css`, `src/styles/notes.css`, `src/pages/index.astro`, `src/pages/kids/index.astro`, `src/pages/kids/[slug].astro`, `src/pages/notes/index.astro`, `src/pages/notes/[slug].astro`, `src/pages/404.astro`
- Test: `tests/build.test.ts`（对 `dist/` 做断言）

**Interfaces:** Consumes Task 1 的 `site`、`sortKids`、`publishedNotes`。

- [ ] Step 1: 测试：构建后 `dist/index.html`、`dist/kids/index.html`、`dist/notes/index.html` 存在；`dist/` 全部文件不含 `fonts.googleapis.com`；`dist/courses` 不存在；`notes.css` 含 `overflow-wrap:anywhere`。
- [ ] Step 2: 运行 → FAIL。
- [ ] Step 3: 实现。字体：`@fontsource/andika`、`@fontsource/montserrat-alternates`（Kids 标题），中文用系统字体栈 `"PingFang SC","Noto Sans SC","Microsoft YaHei",sans-serif`。Kids 风格：底色 `#FFF9EF`、墨色 `#22223B`、强调色 `#FF6B6B #4D96FF #2EC4B6 #FFC93C #9B5DE5`、5px 描边圆角卡。成人区：底色 `#F6F4EF`、正文 `#17181C`、强调色 `#C2410C`、正文宽 ≤ 720px、18px/1.8。Kids 详情页底部 9 张图卡网格（手机 1 列、桌面 3 列），图片 `loading="lazy"`。首页：tagline + Kids / 成人两张入口卡 + 各自最新 3 条。
- [ ] Step 4: 测试 PASS；用 Playwright 截 375px 与 1280px 首页、Kids 详情、文章页，目检无横滚。
- [ ] Step 5: commit `feat: layouts and pages`。

### Task 3: Kids 发布脚本

**Files:**
- Create: `scripts/publish_kids.py`, `scripts/requirements.txt`（Pillow）
- Test: `scripts/test_publish_kids.py`

**Interfaces:**
- Produces: CLI `python scripts/publish_kids.py --day N --title-en .. --title-zh .. --domain .. --date YYYY-MM-DD --body body.md --cards DIR --repo PATH`；写 `src/content/kids/day-NN.md`（frontmatter 按 Task 1 schema，`cards` 为 `/kids/day-NN/PNN.webp` 列表）与 `public/kids/day-NN/PNN.webp`；退出码 0 成功，2 为隐私检查失败。

- [ ] Step 1: 测试：`test_writes_frontmatter_and_webp`（3 张 PNG → 3 个 webp 且各 ≤ 250KB）；`test_rerun_overwrites_same_day`（跑两次 day 5 只有一个 day-05.md、卡片数不变）；`test_privacy_check_blocks`（body 含 `学校：` 或 `School:` 后接具体名称、或 `住址` → 退出码 2，不写文件）。
- [ ] Step 2: `pytest scripts` → FAIL。
- [ ] Step 3: 实现（WebP quality 80，宽度缩到 1080 以内；先删旧 `public/kids/day-NN/` 再写）。
- [ ] Step 4: PASS。
- [ ] Step 5: commit `feat: kids publish script`。

### Task 4: 导入已有内容

**Files:** Create `src/content/kids/day-01.md`…`day-04.md`, `src/content/notes/2026-11-26-personal-knowledge-base.md`

- [ ] Step 1: 用 Claude Docs 读取 4 期 Kids 文档与成人 Day 1 文档；Kids 取「公众号版」+「Toolkit」两节转 Markdown，经 `publish_kids.py` 写入（`--cards` 为空目录，cards 为空列表时详情页不渲染图卡区）。
- [ ] Step 2: 成人文档整篇转 Markdown，`tags: [AI, 知识库]`，`draft: false`。
- [ ] Step 3: `npm run build && npx vitest run` → PASS；commit `content: import kids day 1-4 and first note`。

### Task 5: 网页后台

**Files:** Create `.pages.yml`

- [ ] Step 1: 配置两个集合：`notes`（字段与 Task 1 schema 一致，正文 rich-text 存 Markdown）、`kids`（只读展示用，允许修正错字）；`media` 目录 `public/uploads/notes`，输出路径 `/uploads/notes`。
- [ ] Step 2: commit `feat: pages cms config`。（实际登录验证在 Task 7。）

### Task 6: 仓库与部署（需网站主人在浏览器操作）

- [ ] Step 1: 网站主人在 GitHub 新建私有仓库 `schoolnot-site`；我用 add_repo（push 权限）接入并推送。
- [ ] Step 2: 网站主人注册 Cloudflare；在 Workers & Pages 连接仓库，构建命令 `npm run build`，输出 `dist`。
- [ ] Step 3: 打开 `*.pages.dev` 预览，发给网站主人看视觉；按反馈调整。
- [ ] Step 4: Cloudflare 添加站点 schoolnot.top（Free）→ 记下两个 nameserver → 网站主人在阿里云「DNS修改」中替换（需其确认）→ Pages 绑定 `schoolnot.top` 和 `www.schoolnot.top`。
- [ ] Step 5: 验证 `https://schoolnot.top` 与 `https://www.schoolnot.top` 均 200，证书有效；开启 Web Analytics。

### Task 7: 后台发文验证
- [ ] Step 1: 网站主人用 GitHub 登录 app.pagescms.org，选择仓库，新建测试文章并上传 1 张图 → 2 分钟内线上可见 → 删除测试文章。

### Task 8: 接入每日 Kids 定时任务
- [ ] Step 1: update_trigger 修改「AI for Everything School Kids 每日双语 Project」：prompt 第五步前插入「六、发布到网站」——clone `schoolnot-site`，把当期公众号版 + Toolkit 写成 body.md，用 `out/kidsNN` 的 PNG 运行 `publish_kids.py`，`npm ci && npm run build` 通过后 commit `content: kids day N` 并 push；隐私检查失败则不发布并在 SendUserMessage 里说明；最终消息附上 `https://schoolnot.top/kids/day-NN/`。给任务开通仓库 push 权限。
- [ ] Step 2: fire_trigger 手动触发一次（或等明早 7:41），确认 Day 5 自动出现在网站。

### Task 9（上线后）: 补渲染 Day 1–4 图卡
- [ ] Step 1: 按各期文档「9 张图卡方案表」用 render_kids.py 重渲染，`publish_kids.py` 覆盖写入，build 后推送。
