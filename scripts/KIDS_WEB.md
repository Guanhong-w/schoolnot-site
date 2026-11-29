# 把 Kids Day 发布到 schoolnot.top

由每日任务「AI for Everything School Kids 每日双语 Project」调用。

1. 仓库：`Guanhong-w/schoolnot-site`（用 add_repo 取得 push 权限后 `git clone --depth 1`）。
2. 写 `body.md`（只放网站读者需要的教程，不放运营素材）：
   - `## At a glance 本期概览`：概览表 + Safety first + Language mix
   - `## Three age tracks 三个年龄段`：表格
   - `## Step by step 分步教程`：公众号版的 Step 1–4（每步 Why / How / Done right、Parent tip），去掉【配图】标注行
   - `## Word Bank 词库` + `### Think about it 想一想`
   - `## Toolkit 附录`：Prompt cards、Sentence frames、Worksheet、Parent safety checklist（`- [ ]`）、FAQ、Sources
   - 不放：小红书版、视频版、Publishing order、话题标签、发布时间
   - 标题层级：二级标题 `##` 为节，`###` 为小节；表格用 Markdown 管道表；不要写一级标题（页面已有）。
3. 运行（`pip install Pillow --break-system-packages` 如缺）：
   `python scripts/publish_kids.py --day N --title-en "..." --title-zh "..." --domain "<英文领域词>" --date YYYY-MM-DD --body body.md --cards <PNG 目录或空目录> --repo .`
   - 退出码 2 = 隐私检查失败：不要提交，把 stderr 告诉用户。
4. `npm ci && npm run build && npx vitest run` 全部通过后：
   `git add -A && git commit -m "content: kids day N" && git -c push.negotiate=true push origin main`
5. Cloudflare Pages 会自动部署，约 1–2 分钟后可访问 `https://schoolnot.top/kids/day-NN/`。
