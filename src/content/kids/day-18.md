---
day: 18
titleEn: "My Bilingual Quiz Show Game"
titleZh: "我的双语知识问答小游戏"
domain: "Coding"
ages: "4–18"
date: 2026-12-15
cards: ["/kids/day-18/P01.webp", "/kids/day-18/P02.webp", "/kids/day-18/P03.webp", "/kids/day-18/P04.webp", "/kids/day-18/P05.webp", "/kids/day-18/P06.webp", "/kids/day-18/P07.webp", "/kids/day-18/P08.webp", "/kids/day-18/P09.webp"]
---

## At a glance 本期概览

Today kids build a talking quiz game: they write the questions, code the game in blocks, and use AI only to check facts and explain bugs. 今天孩子自己出题、自己搭积木编程，做一个会"开口说英文"的双语问答小游戏；AI 只负责核对事实、解释 bug。

| Item 项目 | Details 内容 |
| --- | --- |
| Project 项目 | My Bilingual Quiz Show Game 我的双语知识问答小游戏（主题示例：Winter Animals 冬天的动物） |
| Ages 年龄 | 4–18, three tracks 三个年龄档 |
| Time 耗时 | 45–90 min 分钟 |
| English goals 英语目标 | Ask and answer questions (What / Which / How many); say "Correct!" / "Try again!"; read 3–10 quiz questions aloud |
| AI literacy 目标 | 1) A computer voice and a translation block are AI tools — they can be wrong. 2) AI can check a fact, but we double-check with a book. 3) Ask AI to explain a bug, not to write the game. |
| Coding goals 编程目标 | ask and wait, answer, if / else, variable (score) 分数变量；13+ 加 list 列表、random 随机出题 |
| China tools 国内工具 | 慧编程 mBlock（Makeblock，免费，App Store 4+，有文字朗读积木）；AI 助手：豆包 / DeepSeek（条款面向成年人，未成年人须监护人同意，家长账号使用） |
| Overseas tools 海外工具 | Scratch 3（免费；Text to Speech 与 Translate 扩展）；ChatGPT（13+，18 岁以下需家长许可）；Claude（仅限 18+，只供家长使用） |
| Final product 成果 | A playable quiz game with 3–10 questions, a score, and an English voice; plus a paper "Quiz Card" 题目卡 |

**Safety first 安全规则**

- **Under 13? Create with a grown-up.** 13 岁以下用家长账号、家长操作，孩子当创意总监（出题、选角色、决定对错音效）。
- **No real you in the game.** 游戏里不放孩子正脸照片、全名、学校、住址；角色用卡通 sprite 或孩子画的画。
- **Save, don't share (yet).** Scratch 16 岁以下注册需家长邮箱确认；作品先保存在本地或私人项目，是否公开分享由家长决定。
- **AI checks, kids create.** AI 只用于"核对答案对不对""解释为什么程序不动"，不让 AI 代出全部题目或代写整段代码；不做开放式陪聊。
- **Double-check facts.** AI 给的事实和翻译要和家长一起用书本或百科再查一次。

**Language mix 语言比例**：约 60% 英文：题目、按钮台词、步骤标题、孩子读的句子用英文；家长提示、安全说明、原理解释用中文。4–8 岁以英文单词 + 短句为主，家长用中文解释规则。

## Three age tracks 三个年龄段

Every track ends with a game someone else can play; only the size and who holds the mouse change. 三档都以"别人能玩"的游戏收尾，区别在于题量和谁握鼠标。

|  | Little Creators 4–8 | Junior Authors 9–12 | Teen Designers 13–18 |
| --- | --- | --- | --- |
| Who operates 谁操作 | 家长操作电脑和账号；孩子口述、指挥、试玩 | 孩子拖积木，家长陪同、帮忙打字；AI 用家长账号 | 孩子独立完成；家长把关账号（ChatGPT 18 岁以下需家长许可，Claude 仅 18+） |
| What the child does 孩子做什么 | 画题目卡、口头出 3 道二选一题、选角色和"答对音效"、给游戏起名 | 写 5–8 道题和答案、搭 ask / if / score 积木、加中文提示、请朋友试玩 | 写 10 道题、用 list 随机出题、加计时或关卡；或用 HTML/JS 做网页版 |
| Scale 规模 | 3 questions，A/B 两个选项 | 5–8 questions，填空或选择 | 10+ questions，随机顺序 + 结算页 |
| English per step 每步英文量 | 每题 1 个短句（Which animal is white?）+ Correct! / Try again! | 每题 1–2 句 + 一句英文提示 Hint | 每题完整问句 + 英文讲解一句 Fun fact |
| What AI does 交给 AI 什么 | 家长问 AI："这 3 个答案对吗？"；用文字朗读积木把题目读出来 | 核对 5–8 个事实；程序不动时请 AI "用孩子听得懂的话解释原因"，孩子自己改 | 代码 review：让 AI 指出 bug 和改进点，不给整段代码；英文表达润色建议由孩子决定采纳与否 |
| Done right 完成标准 | 游戏能读出 3 道题，答对会说 Correct! | 分数能正确加减，至少 1 位家人玩通 | 随机出题不重复、有结束页，能向家人讲清每块代码作用 |
| Time 耗时 | 45 min | 60–75 min | 75–90 min |

## Step by step 分步教程

**Kids Day 18｜Build a Talking Quiz Game 孩子出题、电脑开口：做一个双语知识问答小游戏**

A quiz game is the perfect first coding project: the child writes every question, and the computer only reads, checks and keeps score. 问答游戏是很好的第一个编程项目：题目全部由孩子出，电脑只负责朗读、判断和记分。今天我们还会认识两个藏在积木里的 AI——会说话的"文字朗读"和会翻译的"Translate"，并学会：AI 说的话，也要检查。

**What you need 准备**：电脑或平板；慧编程 mBlock（国内免费）或 Scratch 3（免费，scratch.mit.edu 或离线版）；纸笔；家长的 AI 助手账号（豆包 / DeepSeek / ChatGPT 任选，13 岁以下由家长操作）。

### Step 1｜Write Your Questions 先在纸上出题（10–20 min）

- **Why 为什么**：A game is only as fun as its questions. 游戏好不好玩，取决于题目。先离开屏幕，在纸上想，创意才是孩子自己的。
- **How 怎么做**：Pick a topic you love (Winter Animals, Space, Dinosaurs). Write each question on a card: Question / Answer / Hint. 选一个喜欢的主题，每张卡写"问题—答案—提示"。4–8 岁孩子口述、家长记录，用 A/B 二选一。
- **Done right 完成标准**：3–10 cards, each with one clear answer. 每道题只有一个正确答案，没有"可能对"的题。

### Step 2｜Check Facts with AI 请 AI 帮忙核对（10 min）

- **Why 为什么**：Quiz masters must be right! 出题人自己要先答对。AI 能快速核对，但 AI 也会出错，所以要"两个来源"。
- **How 怎么做**：家长打开 AI 助手，把题目和答案原样贴进去，用下面这句提示词：Please check if these quiz answers are true. Do not write new questions. Explain any mistake in simple words. 然后挑 1–2 个答案，用百科书或纸质绘本再查一次。
- **Done right 完成标准**：Every answer is checked twice (AI + book). 每个答案都经过 AI + 书本两次确认；AI 改过的地方，孩子知道为什么。

**Parent tip 家长提示**：只把题目发给 AI，不发孩子姓名、照片、学校。若 AI 顺手"多写了 10 道新题"，请忽略，告诉孩子："题目是你的作品，AI 只是检查员。"

### Step 3｜Build the Game Blocks 拼出游戏积木（20–30 min）

- **Why 为什么**：Four blocks make a whole game. 四种积木就能做出完整游戏：ask（提问）、if（判断）、score（记分）、speak（朗读）。
- **How 怎么做**：
  1. Add the Text to Speech extension（左下角"添加扩展"）。慧编程和 Scratch 都有 set voice / set language / speak 积木。
  2. Make a variable called score，开头 set score to 0。
  3. For each question: speak + ask and wait → if answer = polar bear then say Correct! and change score by 1, else say Try again!
  4. At the end: say join "Your score is " score.
  5. 9–12 岁可加 Translate 扩展，把英文题翻译成中文作提示；提醒孩子：机器翻译可能不准，和家长一起看一眼。
- **Done right 完成标准**：Click the green flag → the sprite reads Question 1 aloud and waits for an answer. 点绿旗，角色能读出第 1 题并等待回答。

### Step 4｜Test, Fix, Play! 试玩、找 bug、改好它（10–20 min）

- **Why 为什么**：Every coder finds bugs. 每个程序员都会遇到 bug，找 bug 就是学习。
- **How 怎么做**：Ask a family member to play. 请家人试玩，记下哪里不对（常见：答案大小写、多打了空格、分数没清零）。卡住时，把"现象"告诉 AI：My Scratch quiz says Try again even when the answer is right. Explain why in kid-friendly words. Do not give me the full code. 读懂原因后，孩子自己改。
- **Done right 完成标准**：A family member plays to the end and sees the score. 家人能从头玩到尾并看到分数。

**Parent tip 家长提示**：比起"做得快"，更值得表扬的是"自己找到并修好了一个 bug"。保存作品时用作品名，不用孩子真名；分享到 Scratch 社区前由家长决定。

## Word Bank 今日词库

| Word | 中文 | Example |
| --- | --- | --- |
| question | 问题 | Question 1: Which animal is white? |
| answer | 答案 | The answer is polar bear. |
| correct | 正确的 | Correct! Well done! |
| score | 分数 | Your score is 5. |
| hint | 提示 | Hint: It lives in the Arctic. |
| bug | 程序错误 | I found a bug and fixed it! |

### Think about it 想一想

Which part of the game is my idea, and which part did AI help with? 我的游戏里，哪些部分是我的创意（题目、角色、音效、规则）？哪些部分是 AI 帮的忙（核对事实、朗读、翻译、解释 bug）？如果 AI 说错了，我是怎么发现的？

## Toolkit 附录

### Prompt cards 分年龄提示词卡

Little Creators 4–8（家长输入）：

```
My child (age 6) made 3 quiz questions about winter animals.
Please check if each answer is true. Answer "Yes" or "No" and give one short reason a 6-year-old can understand.
Do not write new questions.
1. Which animal is white and lives in the Arctic? Answer: polar bear
2. ...
```

Junior Authors 9–12（孩子口述或打字，家长账号）：

```
I am making a quiz game in Scratch. Here are my 6 questions and answers.
1) Check each fact. If one is wrong, tell me why in simple English.
2) Do not change my questions. Do not write code for me.
[paste questions]
```

```
My Scratch quiz says "Try again!" even when I type the right answer.
My block is: if answer = "Polar bear " then ...
Explain the possible reason in kid-friendly words. Give me a hint, not the full code.
```

Teen Designers 13–18（孩子独立，家长把关账号）：

```
Act as a code reviewer. I wrote a quiz game (Scratch / HTML+JavaScript) that picks 10 questions in random order without repeats.
Here is my code: [paste]
List up to 3 bugs or risks and explain each one. Do not rewrite the whole program; show at most 3 lines per fix so I can write the rest myself.
```

### Sentence frames 句型框

- Question ___: Which ___ is ___?
- Question ___: How many ___ does a ___ have?
- Correct! The answer is ___.
- Try again! Hint: It ___.
- Your score is ___ out of ___.
- I found a bug: ___. I fixed it by ___.

### Worksheet 学习单

| # | Question 英文题目 | Answer 答案 | Hint 提示 | Checked by AI ✔ | Checked in a book ✔ |
| --- | --- | --- | --- | --- | --- |
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |
| 4 |  |  |  |  |  |
| 5 |  |  |  |  |  |

反思栏：My ideas 我的创意 ___；AI helped with AI 帮了 ___；A bug I fixed 我修好的 bug ___。

### Parent safety checklist 家长安全清单

- [ ] 13 岁以下全程使用家长账号、家长操作；ChatGPT 18 岁以下需家长许可，Claude 仅限 18+ 使用
- [ ] Scratch 账号：16 岁以下注册需家长邮箱确认；或直接用离线版 / 不登录在本地保存
- [ ] 用户名、作品名、角色里没有孩子真名、正脸照、学校、住址
- [ ] 发给 AI 的只有题目和代码，没有个人信息
- [ ] AI 只用来核对事实、解释 bug，没有开放式闲聊
- [ ] 至少 1 个答案用书本或百科交叉检查
- [ ] 翻译扩展给出的中文提示，家长看过
- [ ] 公开分享前家长确认（默认不分享）

### FAQ 常见问题

| Question | Answer |
| --- | --- |
| 国内打不开 Scratch 网站怎么办？ | 用慧编程 mBlock（Makeblock，免费），它也有 set voice / set language / speak 文字朗读积木；或安装 Scratch 离线版。朗读和翻译功能需联网，可用性以实际使用为准。 |
| 电脑朗读中文发音怪？ | 先用 set language 切换语言再 speak；英文题用英文声音。支持的语言列表以软件内为准。 |
| 答对了却显示 Try again？ | 常见原因是答案里多了空格或答案写法不同；在题目里提示用小写单词回答，或用选择题 A/B。 |
| AI 和书上说法不一样？ | 以权威书本 / 百科为准，或换一道答案没有争议的题；这正好是一次 AI 素养教育。 |
| AI 要付费吗？ | 豆包、DeepSeek、ChatGPT 都有免费用法，额度和价格以官方为准；本项目只需少量对话。 |
| 4 岁孩子不会打字怎么玩？ | 做 A/B 选择题，用点击角色代替打字；家长录入，孩子负责出题和试玩。 |

### Sources

- [Scratch Translation Extension（Scratch Foundation）](https://scratchfoundation.org/learn/learning-library/translation-extension)
- [Scratch Text to Speech Extension（Scratch Foundation）](https://scratchfoundation.org/learn/learning-library/text-to-speech-extension)
- [Scratch Help: Under 16 account rules](https://mitscratch.freshdesk.com/en/support/solutions/articles/4000228296-under-16)
- [Scratch FAQ](https://scratch.mit.edu/faq)
- [Scratch Translator worksheet (City of Stonnington Library)](https://www.stonnington.vic.gov.au/files/sharedassets/library/create-explore-play/scratch-translator-ver-3.pdf)
- [慧编程 App Store 页面](https://apps.apple.com/cn/app/%E6%85%A7%E7%BC%96%E7%A8%8B-%E5%B0%91%E5%84%BF%E7%BC%96%E7%A8%8B-%E6%9C%BA%E5%99%A8%E4%BA%BA%E7%BC%96%E7%A8%8B/id1367117202)
- [mBlock Text to Speech help (Makeblock Education)](https://education.makeblock.com/?p=94315)
- [豆包工具说明（KidsAITools）](https://www.kidsaitools.com/zh/tools/doubao)
- [DeepSeek Terms of Use](https://cdn.deepseek.com/policies/en-US/deepseek-terms-of-use.html)
- [OpenAI Terms of Use](https://openai.com/policies/row-terms-of-use/)
- [Age assurance on Claude](https://support.claude.com/en/articles/15171100-age-assurance-on-claude)
