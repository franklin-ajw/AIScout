# AI Scout 扫描报告 · 2026-04-27

> 扫描目标：对标 openclaw / Hermes Agent / Andclaw / MobileClaw 方向的本地化 AI Agent 生态
> 四个类别：local-ai（本地 LLM 桌面 / CLI） · ai-coding（AI 编码助手） · ai-workflow（MCP / computer-use） · mobile-ai（手机端 Agent）

---

## ① 任务摘要

| 项 | 值 |
|---|---|
| 用户诉求 | 发现值得关注的"把大模型带到本地 / 桌面 / 手机 / 终端"的开源项目 |
| 扫描类别 | local-ai（21） / ai-coding（22） / ai-workflow（25） / mobile-ai（20） |
| 候选池规模 | **87 个唯一项目**（去重后） |
| Star 总和 | 1,151,170 ⭐ |
| 新鲜度过滤 | 2024-01-01 之后创建的仓库 |
| Star 阈值 | default 500 / ai-workflow 300 / mobile-ai 100 / mobile-ai/claw 20 |
| Top 20 平均分 | **64.1 / 100** |
| 评级分布 | 20/20 ≥ 良好（≥50 分），无一卓越 🔥（没有 ≥80 分） |
| 报告生成时间 | 2026-04-27 |

> 今次没有 🔥**卓越**级项目入围（历史上的卓越通常是 Ollama / llama.cpp 这类生态基建，本次 `created:>=2024-01-01` 把它们过滤掉了，属预期行为）。Top 3 都集中在 65 分以上，说明"AI Coding CLI + 本地 LLM 桌面"这两个方向的新秀仓库质量相当均齐。

---

## ② 推荐榜单（Top 20）

| # | 分 | 评级 | ⭐ | 项目 | 类别 | 一句话定位（"能让你做什么"） |
|---|---|---|---|---|---|---|
| 1 | **77** | ⭐ 良好 | 24.6k | [Gitlawb/openclaude](https://github.com/Gitlawb/openclaude) | ai-coding | 用一条命令把 OpenAI / Gemini / DeepSeek / Ollama / Codex 等 200+ 模型统一成"Claude Code 风格"的终端编码助手 |
| 2 | 67 | ⭐ 良好 | 35.8k | [safishamsi/graphify](https://github.com/safishamsi/graphify) | ai-coding | 在 Claude Code / Cursor / Codex 里打一条 `/graphify` 把任意代码、PDF、视频截图织成"可查询知识图谱" |
| 3 | 66 | ⭐ 良好 | 1.8k | [alichherawalla/off-grid-mobile-ai](https://github.com/alichherawalla/off-grid-mobile-ai) | local-ai | 手机/Mac 上完全离线跑聊天、语音、文生图——**真正"零数据外泄"的移动 AI 瑞士军刀** |
| 4 | 66 | ⭐ 良好 | 1.4k | [sauravpanda/BrowserAI](https://github.com/sauravpanda/BrowserAI) | local-ai | 把 Llama / DeepSeek / Kokoro 塞进浏览器跑 WebGPU 推理——不需要服务器、不需要安装 |
| 5 | 65 | ⭐ 良好 | 3.4k | [pguso/ai-agents-from-scratch](https://github.com/pguso/ai-agents-from-scratch) | local-ai | 不用任何框架从零手搓 AI Agent，彻底看清 function calling / memory / ReAct 背后是什么 |
| 6 | 65 | ⭐ 良好 | 12.9k | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | ai-coding | 一次装好 235+ 个 Claude Code / Codex / Cursor 通用能力插件（工程、运维、产品、合规…） |
| 7 | 65 | ⭐ 良好 | 25.1k | [zai-org/Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM) | mobile-ai | 智谱开源的「模型+框架一体化」手机 Agent，配套消费级 APP「智谱 AI 输入法」就能用嘴指挥手机 |
| 8 | 64 | ⭐ 良好 | 66.2k | [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | ai-coding | 丢一份 DESIGN.md 到项目根目录，让 AI 编码 Agent 生成"像素级对齐真实品牌"的 UI |
| 9 | 64 | ⭐ 良好 | 41.0k | [badlogic/pi-mono](https://github.com/badlogic/pi-mono) | ai-coding | "Pi 宇宙"全家桶——Coding CLI + 统一 LLM API + TUI/Web UI 库 + Slack Bot + vLLM 部署 |
| 10 | 64 | ⭐ 良好 | 8.3k | [0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai) | ai-workflow | 让 Claude / GPT / Copilot 通过 MCP 自主调用 150+ 安全工具做渗透测试、CVE 挖掘 |
| 11 | 63 | ⭐ 良好 | 25.6k | [BloopAI/vibe-kanban](https://github.com/BloopAI/vibe-kanban) | ai-coding | 用看板管理 Coding Agent 的"任务队列"——让 Claude Code / Codex 并发跑在 10+ 种 agent 工作区 |
| 12 | 63 | ⭐ 良好 | 21.6k | [multica-ai/multica](https://github.com/multica-ai/multica) | ai-coding | 把 Coding Agent 当"团队成员"分配 Issue 跟进任务，自带工作区、技能复用和实时进度 |
| 13 | 63 | ⭐ 良好 | 14.5k | [trycua/cua](https://github.com/trycua/cua) | ai-workflow | 给任何"computer-use Agent"的**跨平台沙箱基建**（Linux/macOS/Windows/Android），云+本地一套 API |
| 14 | 63 | ⭐ 良好 | 8.0k | [kreuzberg-dev/kreuzberg](https://github.com/kreuzberg-dev/kreuzberg) | ai-workflow | Rust 内核的「文档智能抽取」框架——PDF/Office/图片 97+ 格式，11 种语言 SDK + CLI + MCP |
| 15 | 63 | ⭐ 良好 | 8.2k | [droidrun/mobilerun](https://github.com/droidrun/mobilerun) | mobile-ai | **LLM-agnostic** 的手机自动化 SDK，一行 `pip install mobilerun` 用自然语言指挥 Android/iOS |
| 16 | 62 | ⭐ 良好 | 4.0k | [Hoper-J/AI-Guide-and-Demos-zh_CN](https://github.com/Hoper-J/AI-Guide-and-Demos-zh_CN) | local-ai | 中文 AI/LLM 入门手册——从 API 调用到本地大模型部署/微调，带 Kaggle/Colab 作业 |
| 17 | 61 | ⭐ 良好 | 2.2k | [heshengtao/comfyui_LLM_party](https://github.com/heshengtao/comfyui_LLM_party) | local-ai | 把 LLM / MCP / GraphRAG / TTS / VLM 全部做成 ComfyUI 节点，拖拉拽搭 Agent 工作流 |
| 18 | 61 | ⭐ 良好 | 18.6k | [Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode) | ai-coding | 融合 VS Code 插件 + CLI 的「all-in-one agentic 工程平台」，内置 500+ 模型按官方原价计费 |
| 19 | 60 | ⭐ 良好 | 889 | [openkursar/hello-halo](https://github.com/openkursar/hello-halo) | local-ai | "**装在桌面上 7×24 小时跑**"的 Claude Code——Digital Human 定时任务 + 微信控制台 |
| 20 | 60 | ⭐ 良好 | 9.8k | [mcp-use/mcp-use](https://github.com/mcp-use/mcp-use) | ai-workflow | TS/Py 全栈 MCP 框架——`npx create-mcp-use-app` 一条命令起 MCP Server + Apps |

> ⚠️ 这只是索引。每一条下面都有完整展开，别跳过 ③。

---

## ③ Top 项目深度分析

### #1　Gitlawb/openclaude　77/100　⭐ 良好　💻 ai-coding

**🎯 一句话定位**：把 Claude Code 的终端交互语汇（prompts / tools / agents / MCP / slash commands / streaming）**解耦成一个跨模型的开源 CLI**，让你用同一套键盘肌肉记忆指挥 OpenAI / Gemini / DeepSeek / Ollama / Codex 乃至 200+ OpenAI-compatible API。

**📖 这个项目在做什么**
OpenClaude 不是又一个 "AI 聊天机器人"。它在终端里仿照 Claude Code 的交互协议（斜杠命令、tool 调用、流式输出），但把"只能用 Anthropic 模型"这条绑定解开了。你在一个 CLI 里用 `/provider` 切换 Provider Profile，同一段 prompt / 同一套 agent 定义，下一秒可以跑在本地 Ollama，下一秒切回 Gemini。附带一个 VS Code 扩展做图形入口。

**🔧 怎么做到的**
- 把 Provider 抽象为一等公民：OpenAI-compatible / Gemini / GitHub Models / Codex OAuth / Ollama / Atomic Chat 各有独立 adapter
- 终端优先的 UI：TypeScript 写的 CLI，`/provider` 斜杠命令管理凭证池，配置进应用本体而不是散 env
- MCP 原生接入：可以把 Claude / Codex 生态的 MCP server 直接拖进来共享工具栈
- 双发行：VS Code 扩展 + CLI 二进制

**💡 能用来干嘛 / 适用场景**
- 你吃 Claude Code 的交互范式但预算只够上 DeepSeek / Gemini 的团队
- 想在 **本地 Ollama + 云端 GPT-5** 两套模型间灵活切换，但不想维护两套终端工具
- 要给团队发一套"统一 Coding Agent CLI"，但每个人实际用的后端不一样
- 对标 openclaw 方向的**标杆参考实现**——代码结构相对干净，易于二次定制

**🆚 差异化 / 对比同类**
- vs **Aider / Cline / Cursor**：后者要么绑定特定 IDE，要么绑定少数几家模型。OpenClaude 一口气吃 200+ 提供商
- vs 同榜 **#18 kilocode**：kilocode 侧重 "500+ 模型自营计费"（类似 OpenRouter 统一账单），OpenClaude 侧重 "交互协议对齐 Claude Code"，你自己去各家付账单
- vs 同榜 **#9 pi-mono**：pi-mono 是"多 package 工具箱"（agent core / TUI / pods），OpenClaude 是"单 CLI 体验"，简单直接

**⚠️ 需要注意**
- 非标准许可证（NOASSERTION），商用前需确认
- 创建时间极近（2026-04-01），虽然 Star 已 24k，但"每月 star 增速"属于异常值，要警惕刷榜嫌疑

**📊 原始数据**
⭐ 24,589 · 🍴 8,053 · TypeScript · NOASSERTION · 创建 2026-04-01 / 推送 2026-04-27
评分：AI 26/30 · 实用 6/20 · 新颖 18/20 · 活跃 12/15 · 影响 15/15
> *"Open Claude Is Open-source coding-agent CLI for OpenAI, Gemini, DeepSeek, Ollama, Codex, GitHub Models, and 200+ models via OpenAI-compatible APIs."*

---

### #2　safishamsi/graphify　67/100　⭐ 良好　💻 ai-coding

**🎯 一句话定位**：在 Claude Code / Cursor / Codex 里打一条 `/graphify .`，把你电脑里一堆**代码 + PDF + 截图 + 白板照 + 视频**织成一张可交互、可查询、带溯源的知识图谱——**"Karpathy 的 /raw 文件夹"的自动化答案**。

**📖 这个项目在做什么**
graphify 本身**不是独立应用**，而是一个"AI coding agent skill"——你把它装进 Claude Code / Codex / OpenCode / Cursor / Gemini CLI 等 13+ Agent 宿主里，在自然对话中触发。它读取你给的任意文件夹（代码、论文、会议纪要、手写笔记照片、甚至视频），用 tree-sitter 解析 25 种语言的 AST，视频用 Whisper 转写，最后生成一张交互式 graph.html + 一份 GRAPH_REPORT.md（列出"god node / 意外关联 / 建议提问"）。号称比直接喂 LLM 读原始文件**省 71.5 倍 token**。

**🔧 怎么做到的**
- 多模态统一嵌入：代码走 tree-sitter AST（Python/JS/Go/Rust/Java/C++ 等 25 语言），非代码走 OCR + Whisper 转写后再抽取
- 社区聚类 + 中心度：图谱的"god node"识别靠图算法（很可能 Louvain + PageRank），发现"没人告诉你但代码其实严重依赖它"的文件
- **诚实性设计**：报告里明确区分 "found vs guessed"——这是给 Agent 用的知识源，幻觉成本高
- Skill 形态：不安装守护进程、不起服务端，纯粹寄生在现有 Coding Agent 里

**💡 能用来干嘛 / 适用场景**
- 入坑一个陌生大代码库前，先 `/graphify .` 用 2 分钟拿到"god file / 架构地图"
- 做架构决策考古：看哪些文件被历史反复引用、哪个模块是事实上的中心
- 研究者的"原始资料文件夹"（paper / tweet / screenshot / 手写板）自动整理
- 对你的知识库做**持久化 RAG**——比每次临时扫一遍 `/raw` 省 token

**🆚 差异化 / 对比同类**
- vs **LlamaIndex / LangChain 的 KnowledgeGraphIndex**：那是"写代码自己搭"，graphify 是"一行斜杠命令就有"
- vs **aider / Cline 的 repo-map**：aider 只建 symbol map 且仅限代码，graphify 吃多模态非代码素材
- 不该选它的场景：你要**实时**、**高频**更新的图谱（目前是离线生成）

**📊 原始数据**
⭐ 35,804 · 🍴 大量（多语言 README）· 创建近期 · 近 7 天有推送
评分：AI 22/30 · 实用 10/20 · 新颖 15/20 · 活跃 12/15 · 影响 8/15
> *"AI coding assistant skill (Claude Code, Codex, OpenCode, Cursor, Gemini CLI, GitHub Copilot CLI, OpenClaw, Factory Droid, Trae, Google Antigravity). Turn any folder of code, docs, papers, images, or videos into a queryable knowledge graph"*

---

### #3　alichherawalla/off-grid-mobile-ai　66/100　⭐ 良好　🏠 local-ai

**🎯 一句话定位**：把**一整个 AI 套件**（聊天 / 视觉 / 语音 / 文生图）压进一个手机或 Mac 应用，**完全离线**、**零数据外泄**——不是"又一个本地 LLM 聊天壳"，而是"端侧 AI 瑞士军刀"。

**📖 这个项目在做什么**
大部分"local LLM"应用只做一件事：本地跑个 chatbot。Off Grid 的立场是"既然都下了一份本地模型，就把它的多模态能力都盘活"——你在手机/Mac 上能聊天、做图像理解、TTS 朗读、文生图、甚至做工具调用，**全程飞行模式**也能用。面向对隐私敏感的人（律师、医疗、金融从业、记者）。

**🔧 怎么做到的**
- 多模态模型栈：一台设备里共存 text-to-text / vision-language / text-to-image 多个小模型，按需加载
- 极端隐私定位：号称 "zero data leaves your device"，不做任何云端 fallback
- 工具调用：不仅是生成文本，还支持本地 function calling（可以操控手机本地资源）
- 跨平台：iOS / Android / macOS 同构

**💡 能用来干嘛 / 适用场景**
- 律师/医生/记者等**合规敏感行业**：需要跟 AI 交互但内容绝对不能出设备
- 飞机、野外、内网环境下要用 AI 的场景
- 想做**隐私优先产品 MVP** 的团队直接拿来做壳
- 对标 MobileClaw / openclaw 方向的"消费级"落点参考

**🆚 差异化 / 对比同类**
- vs **LM Studio / Jan**：那俩是桌面为主、纯文本聊天，Off Grid 主打"移动端 + 多模态"
- vs 同榜 **#7 Open-AutoGLM**：Open-AutoGLM 是"控制手机"的 Agent，Off Grid 是"手机上的 AI 助手本身"——方向完全不同
- 不该选它的场景：你要最新最强的云端模型效果（本地小模型终究上限有限）

**⚠️ 需要注意**
- Star 1.8k，但类别是"隐私向消费品"，Star 偏低是正常的（目标用户不活跃于 GitHub）
- 可持续性存疑，个人项目，要关注维护频率

**📊 原始数据**
⭐ 1,769 · 创建于 2025 年 · 近 90 天活跃
评分：AI 22/30 · 实用 9/20 · 新颖 13/20 · 活跃 13/15 · 影响 9/15
> *"The Swiss Army Knife of Offline AI. Chat, Speak, and Generate Images - Privacy First, Zero Internet. … No data ever leaves your phone. Supports text-to-text, vision, text-to-image"*

---

### #4　sauravpanda/BrowserAI　66/100　⭐ 良好　🏠 local-ai

**🎯 一句话定位**：**不装 App、不装 runtime**，打开浏览器就能跑 Llama / DeepSeek / Kokoro——利用 WebGPU 把推理全部塞在客户端，**零服务器成本**。

**📖 这个项目在做什么**
传统"本地 LLM"方案要你下载 Ollama、装模型、开服务；BrowserAI 直接跳过这一切：你的网页就是推理引擎。模型文件首次下载缓存在浏览器 IndexedDB，之后完全离线工作。项目还顺带建了一个无代码 Agent 构造器（browseragent.dev），提供 chat / voice chat / TTS 三个公开演示站。

**🔧 怎么做到的**
- **WebGPU 加速**：绕过服务器，利用本地 GPU 做推理，性能号称接近 native
- 多引擎抽象：同一 SDK 下抽象 transformers.js / MLC / WebLLM 等不同运行时
- IndexedDB 模型缓存：首次下载一次，之后纯前端
- 预优化模型池：现成支持 Llama、DeepSeek-distill、Kokoro（TTS）等

**💡 能用来干嘛 / 适用场景**
- 做**"点击链接即用"的 AI demo**：产品经理发链接给老板，不用让他装 Ollama
- 嵌入到 SaaS 产品里作为**隐私向的备用路径**（敏感数据不出浏览器）
- 浏览器插件 / Chrome 扩展里内嵌 AI 能力
- 教育/教学现场：让学生当堂跑起来而不是花半小时装环境

**🆚 差异化 / 对比同类**
- vs **WebLLM（MLC）**：WebLLM 更底层，BrowserAI 包了一层高层 SDK + 现成示例
- vs 同榜 **#3 Off Grid**：Off Grid 是原生 App，BrowserAI 是浏览器零安装——用户触达成本极低
- 不该选它的场景：你需要 70B 以上超大模型（浏览器显存限制约束在几 B 参数量级）

**📊 原始数据**
⭐ 1,404 · Live Demo（chat.browserai.dev / voice-demo.browserai.dev / tts-demo.browserai.dev）
评分：AI 20/30 · 实用 14/20 · 新颖 12/20 · 活跃 11/15 · 影响 9/15
> *"Run local LLMs like llama, deepseek-distill, kokoro and more inside your browser"*

---

### #5　pguso/ai-agents-from-scratch　65/100　⭐ 良好　🏠 local-ai

**🎯 一句话定位**：不用任何框架、只用**本地 LLM + node-llama-cpp**，从第一性原理手写 AI Agent——**打开所有黑盒**，让你看清 function calling / memory / ReAct 到底是什么。

**📖 这个项目在做什么**
这是一份**教学导向的代码库**，不是生产框架。作者的立场很明确：先手搓一遍你再用 LangChain / LlamaIndex——否则你用的是"魔法"而不是"工程"。例子全部用本地 LLM（node-llama-cpp 驱动），从最裸的 LLM 调用讲到 function calling、memory、再到 ReAct 模式。同时有配套官网 agentsfromscratch.com 做概念可视化。

**🔧 怎么做到的**
- Local-first 教学路径：全程本地模型，不用注册任何 API Key（降低学习门槛）
- 逐级递进的例子：从单次 prompt → 工具调用 → 多轮 → ReAct → 多 Agent
- 配套概念网站：代码在 GitHub，心智模型在 agentsfromscratch.com（"看代码前先看地图"）
- 双语言版本：TypeScript 主版 + Python 分仓（pguso/agents-from-scratch）

**💡 能用来干嘛 / 适用场景**
- **工程师面试准备**：Agent 架构题目会被问到，看这个不踩坑
- 带团队做"框架前置培训"：避免新人直接拿 LangChain 当黑盒用
- 课程讲师拿来做 Agent 专题教材
- 想做**定制化 Agent runtime** 的开发者——这是"抄作业"的最佳来源

**🆚 差异化 / 对比同类**
- vs **LangChain / LlamaIndex 官方文档**：那些是"怎么用"，本项目是"怎么造"
- vs 同榜 **#16 AI-Guide-and-Demos-zh_CN**：#16 是中文向、**API 优先**的综合入门；本项目是**纯本地、Agent 架构专题**的深度剖析
- 不该选它的场景：你要马上上线的生产 Agent（教学代码优化方向不同）

**📊 原始数据**
⭐ 3,445 · Node.js / TypeScript · 配套官网 agentsfromscratch.com
评分：AI 22/30 · 实用 12/20 · 新颖 10/20 · 活跃 12/15 · 影响 9/15
> *"Demystify AI agents by building them yourself. Local LLMs, no black boxes, real understanding of function calling, memory, and ReAct patterns."*

---

### #6　alirezarezvani/claude-skills　65/100　⭐ 良好　💻 ai-coding

**🎯 一句话定位**：一个 git clone 拿到 **235+ 个现成 Claude Code / Codex / Cursor 通用能力插件**（engineering、DevOps、market、compliance、C-level 建议…），覆盖 12 种 AI Coding Agent 宿主。

**📖 这个项目在做什么**
Agent 生态里"skill（插件）"的数量决定了下限。这个仓库把开源世界里各种有用的 Claude Code skill 收归一处，并做了跨宿主兼容：同一套 skill 可以塞进 Claude Code、OpenAI Codex、Gemini CLI、OpenClaw、Hermes Agent、Cursor、Aider、Windsurf、Kilo Code、OpenCode、Augment、Antigravity 共 12 家 Agent 中运行。领域上覆盖研发、运维、市场、产品、合规、甚至 C-level 决策咨询。

**🔧 怎么做到的**
- 用 markdown + front-matter 把 skill 规范化（对应 Anthropic 的 Skill 规范）
- 跨宿主抽象：每个 skill 声明目标 agent 列表，靠"描述 + 触发词"而非硬绑 SDK
- 分领域索引：engineering / devops / product / compliance / C-level 等 tag 化
- 持续扩张：从 232+ 涨到 235+（README 在滚动更新数字）

**💡 能用来干嘛 / 适用场景**
- 给团队 Claude Code 初始化时**一键批量导入成熟 skill**
- 学习"别人怎么设计 skill"的最大单一参考资料
- 做企业版 AI Coding 平台时当作 skill 市场的冷启动数据
- 对标 openclaw / Hermes 的生态建设路径

**🆚 差异化 / 对比同类**
- vs Anthropic 官方 skills 仓库：本项目更广（跨 12 家 Agent），不限 Anthropic 自家
- vs 同榜 **#20 mcp-use**：mcp-use 是 MCP **框架**，本项目是 skill **内容合集**——一个是"车"，一个是"油"
- 不该选它的场景：质量参差（235+ 里会有很多半成品），生产环境要自己挑

**📊 原始数据**
⭐ 12,856 · 近期活跃 · 多语言翻译
评分：AI 22/30 · 实用 9/20 · 新颖 12/20 · 活跃 11/15 · 影响 11/15
> *"232+ Claude Code skills & agent plugins for Claude Code, Codex, Gemini CLI, Cursor, and 8 more coding agents — engineering, marketing, product, compliance, C-level advisory."*

---

### #7　zai-org/Open-AutoGLM　65/100　⭐ 良好　📱 mobile-ai

**🎯 一句话定位**：智谱开源的「手机端 AI Agent」完整栈——**模型权重（AutoGLM-Phone-9B）+ 感知-规划-执行框架 + ADB 远程调试**一并释放，配套消费级 APP「智谱 AI 输入法（AutoTyper）」让非开发者也能"用嘴操控手机"。

**📖 这个项目在做什么**
Open-AutoGLM 不是单纯的 SDK，它是一个"闭环"：底层是智谱调过的视觉语言模型（看懂屏幕截图）；中层是智能规划器（拆解"打开小红书搜美食"这种指令）；上层通过 ADB 下发点击/输入指令到真实手机。它还有一个消费级出口——autoglm.zhipuai.cn/autotyper/ 是个装在手机上的输入法 APP，普通用户说一句话它就替你操作手机。开发者可通过 Claude Code + GLM Coding Plan 的 "懒人安装提示词"直接部署。

**🔧 怎么做到的**
- **模型+框架一体化**：不让你自己接 LLM，直接给你调过的 Phone-9B VLM
- ADB 通道：通过 Android Debug Bridge 下发输入/点击（支持 WiFi 远程 ADB）
- 人工接管机制：登录、验证码等敏感操作自动转人工
- 与 Midscene.js 集成：提供 JS/YAML 流程语法做跨工具自动化
- 一条提示词 → Claude Code 自动拉起部署

**💡 能用来干嘛 / 适用场景**
- 想要**端到端研究手机 Agent**（看完整感知+规划+执行三段式）——模型权重开源非常罕见
- 个人用户用智谱输入法 APP 直接"语音指挥手机"，不碰代码
- 做 AI 无障碍产品（视障、老人）的团队：有现成的屏幕理解模型
- 对标"AppAgent / MobileAgent"论文 → 真正能下载跑起来的开源实现

**🆚 差异化 / 对比同类**
- vs 同榜 **#15 droidrun/mobilerun**：两者**路线相反**——Open-AutoGLM 是"模型+框架打包"（用我的模型才好用），mobilerun 是"LLM-agnostic SDK"（自己选模型）。要"开箱即用"选前者，要"不被一家绑定"选后者
- vs 阿里 **Mobile-Agent / X-PLUG**：X-PLUG 代码实现强但没开模型权重；Open-AutoGLM 把权重也开了
- 不该选它的场景：你不想把用户语音发送到智谱云端；或你需要 iOS 支持（主打 Android）

**⚠️ 需要注意**
- 研究/学习使用许可证，商用需单独沟通
- 最近 push 在 2026-03-06（50 天没更新），比 mobilerun 活跃度低

**📊 原始数据**
⭐ 25,085 · Python · 创建 2025 · 最新推送 2026-03-06
评分：AI 22/30 · 实用 9/20 · 新颖 12/20 · 活跃 7/15 · 影响 15/15
> *"An Open Phone Agent Model & Framework. Unlocking the AI Phone for Everyone"*

---

### #8　VoltAgent/awesome-design-md　64/100　⭐ 良好　💻 ai-coding

**🎯 一句话定位**：把设计系统变成一份 `DESIGN.md` 纯文本文件——丢进项目根目录，AI 编码 Agent 看完就能**生成"像素级匹配真实品牌"的 UI**。

**📖 这个项目在做什么**
Google Stitch 新定义了一种文件类型 `DESIGN.md`（对应已有的 `AGENTS.md`）：一份给设计 Agent 看的纯 markdown 设计系统说明，没有 Figma exports、没有 JSON schemas、不需要任何工具。awesome-design-md 做的事很简单——从真实网站（Claude / Cohere / Linear / Vercel 等）逆向提取这份文件，放出一份"开箱即用合集"。你复制一份到自己项目，告诉 AI "照 Claude 的风格写一个注册页"，它就能生成出来。

**🔧 怎么做到的**
- 纯 markdown 约定：颜色、间距、字体、组件规范用自然语言描述
- 配套网站 getdesign.md 提供搜索和请求新品牌服务
- 分类合集：AI & LLM 平台 / SaaS / e-commerce / 咨询公司等
- "付费请求私有 DESIGN.md"：商业模式已现雏形

**💡 能用来干嘛 / 适用场景**
- 你让 Cursor/Claude Code 写的前端总是"丑得像 Bootstrap 3"：丢一份 DESIGN.md 立刻看上去像 Linear
- 做 lookalike：要做"Cohere 风格的 AI 助手"，抄一份 DESIGN.md 复刻
- 内部设计系统也写一份，让全公司的 Agent 生成的 UI 风格自动统一

**🆚 差异化 / 对比同类**
- vs **Tailwind UI / shadcn/ui**：那是组件库；DESIGN.md 是"风格指引文档"，层次更高
- vs **AGENTS.md**：AGENTS.md 讲"怎么构建项目"，DESIGN.md 讲"项目该长什么样"——一对互补文件

**📊 原始数据**
⭐ 66,238（榜单最高）· 多语言文档 · 近期活跃
评分：AI 16/30 · 实用 13/20 · 新颖 14/20 · 活跃 11/15 · 影响 15/15
> *"A collection of DESIGN.md files inspired by popular brand design systems. Drop one into your project and let coding agents generate a matching UI."*

---

### #9　badlogic/pi-mono　64/100　⭐ 良好　💻 ai-coding

**🎯 一句话定位**：一个作者（badlogic 就是 libGDX 作者 Mario Zechner）一个 monorepo，把 **Coding Agent CLI / 统一 LLM API / TUI / Web UI / Slack Bot / vLLM 管理**整套"agent 工具箱"做完给你。

**📖 这个项目在做什么**
一份七合一的工具集，每个 package 都能独立用：`pi-ai` 是跨提供商 LLM API 适配器；`pi-agent-core` 是带工具调用和状态管理的 Agent runtime；`pi-coding-agent` 是交互式 Coding CLI；`pi-mom` 是把 Slack 消息转给 Coding Agent 的 bot；`pi-tui` / `pi-web-ui` 是 UI 组件库；`pi-pods` 是 vLLM GPU pod 管理 CLI。作者还明确"欢迎你把用 pi 做的 OSS session 上传到 HuggingFace 用作 coding agent 训练数据"，带了强研究属性。

**🔧 怎么做到的**
- Monorepo 架构，npm workspace，每个 package 独立发布
- **Session 数据公开化**：作者自己的工作会话全部上传 HuggingFace badlogicgames/pi-mono
- 差分渲染 TUI：自研的终端 UI 库
- vLLM 生态钩子：`pi-pods` 专门管理 GPU 部署

**💡 能用来干嘛 / 适用场景**
- 你想做自己的 Coding Agent 但不想从零造轮子：`pi-agent-core` 直接用
- 要给团队 IM 工具接 Coding Agent：`pi-mom` 是现成 Slack 模板
- 要研究 Coding Agent 的真实行为数据：HuggingFace 上有大量真实 session
- 要部署自己的 vLLM 集群：`pi-pods` 是 mono 里独立可用的工具

**🆚 差异化 / 对比同类**
- vs **LangChain / LlamaIndex**：那些是"框架"；pi-mono 更像 **"一位工程师的工具百宝箱"**，代码可读性和工程取舍更"个人化"
- vs 同榜 **#1 openclaude**：openclaude 是单一 CLI 产品，pi-mono 是 monorepo 工具集——用 pi-mono 的人更多是想"拆零件二次组合"
- 不该选它的场景：你要一个 polished 消费品（这是工程师自用向的）

**📊 原始数据**
⭐ 40,970 · TypeScript · MIT · 配套 HuggingFace 数据集
评分：AI 16/30 · 实用 13/20 · 新颖 11/20 · 活跃 10/15 · 影响 14/15
> *"AI agent toolkit: coding agent CLI, unified LLM API, TUI & web UI libraries, Slack bot, vLLM pods"*

---

### #10　0x4m4/hexstrike-ai　64/100　⭐ 良好　🔗 ai-workflow

**🎯 一句话定位**：让 Claude / GPT / Copilot 通过 **MCP 协议自主调用 150+ 安全工具**——自动跑渗透测试、CVE 挖掘、CTF、bug bounty，**把 LLM 和真实 offensive security 工具栈无缝桥接**。

**📖 这个项目在做什么**
HexStrike AI 是一个 MCP Server，背后挂了 150+ 现成安全工具（网络扫描 25+、Web 应用测试 40+、云安全 20+、二进制分析 25+、CTF 20+、OSINT 20+）。上层是 12+ 个"自主安全 AI Agent"（BugBounty Agent、CTF Solver Agent、CVE Intelligence Agent、Exploit Generator Agent 等）。你在 Claude Code / Cursor 里直接用自然语言"帮我测一下这个子域名"，它决定调什么工具、用什么参数、结果怎么归纳——全自动。

**🔧 怎么做到的**
- **FastMCP 协议**：标准 MCP 接口，Claude / GPT / Copilot 都能接
- 智能决策引擎：工具选择 + 参数优化 + 攻击链发现
- 12+ 专用 Agent 分工：不是一个全能 Agent，而是领域专家分工协作
- 现代化可视化：实时仪表盘 / 进度可视化 / 漏洞卡片
- 进程/缓存/错误恢复：不是脚本拼凑，工程成熟度高

**💡 能用来干嘛 / 适用场景**
- **蓝队/红队**：把"按 runbook 跑 nmap + ffuf + sqlmap"这种重复劳动自动化
- **Bug Bounty 猎人**：目标多、工具多，自然语言任务派发
- **CTF 训练**：自动化 recon + exploit 生成做教学演练
- **CVE 研究**：自动化跨工具信息关联

**🆚 差异化 / 对比同类**
- vs **Pentester GPT 类对话机器人**：那些只给建议，HexStrike 真的下发工具并落地结果
- vs 同榜 **#13 trycua/cua**：cua 是"通用 computer-use 沙箱"（什么工具都能跑），HexStrike 是"安全垂直领域深度集成"

**⚠️ 需要注意**
- 许可证敏感（涉及 offensive security），部署前确认使用合规
- 作为攻击工具链，生产部署要严格隔离网络

**📊 原始数据**
⭐ 8,304 · Python · 多 Agent 架构 · 12+ 自主 Agent
评分：AI 23/30 · 实用 7/20 · 新颖 11/20 · 活跃 12/15 · 影响 11/15
> *"HexStrike AI MCP Agents is an advanced MCP server that lets AI agents (Claude, GPT, Copilot, etc.) autonomously run 150+ cybersecurity tools for automated pentesting, vulnerability discovery, bug bounty automation, and security research."*

---

## Top 11-20 精简卡片版

> Top 10 之外的项目仍然都在 60 分以上，是"良好"及格线上的候选。篇幅原因每条压到 5 个要点。

---

### #11　BloopAI/vibe-kanban　63/100　⭐ 25.6k　💻 ai-coding

- **🎯 定位**：用看板把多个 Coding Agent 的任务并行化——**"给 Claude Code 配一个 Trello"**
- **📖 做什么**：`npx vibe-kanban` 起一个看板，Issue 拖进 In Progress 就自动给 Agent 建分支 + 工作区 + dev server，支持 inline diff review，一键开 PR
- **🔧 怎么做**：Rust + TypeScript，支持 10+ Agent（Claude Code / Codex / Gemini CLI / GitHub Copilot / Amp / Cursor / OpenCode / Droid / CCR / Qwen Code），内置带 devtools 的浏览器预览
- **💡 场景**：团队想让 Agent "一人并行跑 5 个功能分支"；managed agents 的"轻量方案"
- **🆚 差异化**：相比 #12 multica（agents-as-teammates），vibe-kanban 更偏"个人/小团队看板"，不强调"agents as colleagues"那套叙事

---

### #12　multica-ai/multica　63/100　⭐ 21.6k　💻 ai-coding

- **🎯 定位**：把 Coding Agent 当"下一批员工"分配 issue、做 review、复用技能——**"10 个员工里的下一个不会是人"**
- **📖 做什么**：自托管的 managed agents 平台，Agent 有 profile、看板上有头像、会主动汇报 blocker
- **🔧 怎么做**：WebSocket 实时流、多 workspace 隔离、skill 沉淀机制，Homebrew 一键装
- **💡 场景**：企业内部 Agent 平台；想给 Agent 做 "HR 系统"（分配、绩效、工作日志）
- **🆚 差异化**：vs vibe-kanban 的"看板"定位更重——强调"Agent 是同事"的心智

---

### #13　trycua/cua　63/100　⭐ 14.5k　🔗 ai-workflow

- **🎯 定位**：**computer-use Agent 的跨平台沙箱基建**——Linux/macOS/Windows/Android 一套 SDK，云+本地都能跑
- **📖 做什么**：`pip install cua`，用 `Sandbox.ephemeral(Image.linux())` 起个一次性沙箱，屏幕截图、鼠标键盘、多点触控都是一等公民
- **🔧 怎么做**：本地走 QEMU，云端 cua.ai 托管；附带 CuaBot（为任意 Coding Agent 提供计算沙箱）+ Cua-Bench（OSWorld / ScreenSpot / Windows Arena 基准 + RL 训练环境）
- **💡 场景**：你要做"自己的 Anthropic Computer Use"；研究 computer-use Agent 的训练/评估；给 Coding Agent 一个隔离的执行环境
- **🆚 差异化**：vs OSWorld 自己搭环境——cua 是封装好的 SDK；vs Anthropic Computer Use 是 API——cua 是开源基建

---

### #14　kreuzberg-dev/kreuzberg　63/100　⭐ 8.0k　🔗 ai-workflow

- **🎯 定位**：**Rust 内核的多语言文档智能抽取框架**——PDF / Office / 图片 / 97+ 格式，抽成 token-efficient 的结构化内容给 LLM 吃
- **📖 做什么**：库、CLI、REST API、MCP Server 四种形态；支持 Python / Ruby / Java / Go / PHP / Elixir / C# / R / C / TypeScript 11 种语言绑定
- **🔧 怎么做**：Rust 核 + PDFium + SIMD 并行；VLM OCR（GPT-4o / Claude / Gemini / Ollama / LM Studio / vLLM）；自研 TOON wire format（比 JSON 省 30-50% token）
- **💡 场景**：RAG 管线的"文档抽取"这一环；企业合同批量结构化；给本地模型喂长文档
- **🆚 差异化**：vs unstructured.io 纯 Python；vs llama_parse 绑定特定云——kreuzberg 是 Rust 内核 + 多语言绑定 + 可 self-host

---

### #15　droidrun/mobilerun　63/100　⭐ 8.2k　📱 mobile-ai

- **🎯 定位**：**LLM-agnostic** 的手机自动化 SDK——`pip install mobilerun`，带上你自己的 OpenAI / Anthropic / Gemini / Ollama / DeepSeek Key 即可
- **📖 做什么**：CLI + Python API，`mobilerun run "open settings and turn on dark mode"` 就能跑；Android 和 iOS 都支持；Arize Phoenix trace 可视化
- **🔧 怎么做**：设备端装 portal → 配置 LLM provider → 模型看截图决定下一步动作；benchmark 91.4% 是卖点之一
- **💡 场景**：手机 QA 自动化（测试账号批量跑）；不想被智谱云绑定的团队；想做本地/私有化模型驱动的手机 Agent
- **🆚 差异化**：vs **#7 Open-AutoGLM**——Open-AutoGLM 是"模型+框架一体化"，mobilerun 是"SDK，模型自带"；你要开箱即用选前者，你要 model freedom 选后者

---

### #16　Hoper-J/AI-Guide-and-Demos-zh_CN　62/100　⭐ 4.0k　🏠 local-ai

- **🎯 定位**：**纯中文 AI/LLM 入门手册**——从 API 调用到本地部署到微调，每个 demo 带 Kaggle/Colab 在线版本
- **📖 做什么**：一份"李宏毅生成式 AI 课 + 实战代码"的综合资料库，包括 API / LLM / Stable Diffusion / 微调 / 论文笔记 / CodePlayground
- **🔧 怎么做**：用 OpenAI SDK 统一抽象（不绑定特定平台）；Kaggle/Colab 链接让没显卡的人也能跑；Docker 基础镜像配齐环境
- **💡 场景**：中文学生/工程师 LLM 入门的第一份参考；给团队新人做培训材料
- **🆚 差异化**：vs 官方英文 tutorial——本地化做得到位，**完全不需要翻墙**；vs #5 agents-from-scratch 是"Agent 架构专题"，本项目是"LLM 全景入门"

---

### #17　heshengtao/comfyui_LLM_party　61/100　⭐ 2.2k　🏠 local-ai

- **🎯 定位**：**把 ComfyUI 的拖拽式工作流变成 LLM Agent 搭建面板**——LLM / MCP / TTS / GraphRAG / GPT-SoVITS / ChatTTS 全部做成节点
- **📖 做什么**：ComfyUI 插件，支持 o1 / ollama / gemini / grok / qwen / GLM / deepseek / kimi / doubao 等几乎所有 LLM；本地 llama-3.3 / Janus-Pro 也支持；可接 QQ / 飞书 / Discord
- **🔧 怎么做**：OpenAI / aisuite 兼容接口统一抽象；自带 GraphRAG 节点做本地知识库；工作流可与 ComfyUI 的图像生成工作流拼接
- **💡 场景**：无代码搭本地 Agent（特别适合流媒体创作者）；做"LLM + 图像生成"的混合管线；国产模型（GLM / 豆包 / Kimi）工作流实验
- **🆚 差异化**：vs 纯 LLM 工作流工具（Dify / Flowise）——它吃了 ComfyUI 的图像生成底子，天然多模态

---

### #18　Kilo-Org/kilocode　61/100　⭐ 18.6k　💻 ai-coding

- **🎯 定位**：融合 **VS Code 插件 + CLI** 的 all-in-one agentic 工程平台——**"官方原价"**接 500+ 模型（含 Gemini 3.1 Pro / Claude 4.6 / GPT-5.4）
- **📖 做什么**：`npm i -g @kilocode/cli` 起 `kilo`；或装 VS Code 扩展；自然语言生成代码、跑终端、自动化浏览器、内联补全、多 Agent 协作
- **🔧 怎么做**：聚合 500+ 模型的账单管理（类似 OpenRouter），但号称"与 provider 原价一致"；多平台二进制发布（Windows/macOS/Linux，含 musl Alpine 版）
- **💡 场景**：不想管理 10 个 API Key；想在 VS Code 和终端间无缝切换；小团队统一 AI 支出
- **🆚 差异化**：vs **#1 openclaude** 更侧重"账单统一"；vs Cursor/Windsurf 这类 IDE——kilocode 同时出 CLI，脱离 IDE 也能用

---

### #19　openkursar/hello-halo　60/100　⭐ 889　🏠 local-ai

- **🎯 定位**：**"7×24 常驻桌面"**的 Claude Code 图形化壳——Digital Human 定时任务 + 微信双向控制台 + AI 浏览器
- **📖 做什么**：把 Claude Code 的能力（Agent / MCP / Skills）装进桌面 GUI；创建"数字员工"按计划跑（每日推送 / 每小时巡检 / 定期竞品分析）；微信/企微是"控制台"，不只推送通知还能发指令
- **🔧 怎么做**：基于 Claude Code 引擎；Browser Skill 用**预编写脚本**替代"AI 每次重新摸索怎么点按钮"，大幅提升稳定性；Digital Human Store 是"cron + Agent"应用商店
- **💡 场景**：给非开发者的家属/同事用；"AI 值班员"场景（舆情监控、依赖告警）；希望 AI 不用盯屏也能跑
- **🆚 差异化**：Star 仅 889 是榜单最低，但"数字员工 + 微信控制台"的**产品形态很独特**——这是少数把"Agent 拟人化 + 消息流控制"做到产品级的项目

---

### #20　mcp-use/mcp-use　60/100　⭐ 9.8k　🔗 ai-workflow

- **🎯 定位**：**TypeScript + Python 全栈 MCP 框架**——`npx create-mcp-use-app` 一条命令，起 MCP Server、MCP App、甚至可视化 Widget
- **📖 做什么**：build MCP Server（tool 定义）/ MCP App（可在 Claude、ChatGPT 里显示的交互 widget）/ 在线 Inspector 调试 / Manufact MCP Cloud 一键部署
- **🔧 怎么做**：`mcp-use` SDK 双语言实现（TS 和 Python 对等 API）；MCP App 让 MCP 能返回 UI 不只是文字；Cloud 端 MCP Server 带 observability / metrics / logs / branch-deployments
- **💡 场景**：你要写个自己的 MCP Server 并分发；要做跨 Claude / ChatGPT 的 interactive widget；要有生产级 MCP 观测
- **🆚 差异化**：vs Anthropic 官方 MCP SDK——mcp-use 把 MCP App（widget）这层也给了，且全栈一致

---

## ④ 跨项目横向观察

**趋势一：MCP 已经从"玩具协议"变成"Agent 基建"**
Top 20 里有 5 个项目（#10 hexstrike / #13 cua / #14 kreuzberg / #17 comfyui_LLM_party / #20 mcp-use）核心卖点之一就是 MCP。更值得注意的是——**不同垂直领域**都在自己做 MCP Server（安全、文档、本地 ComfyUI、手机控制），说明协议成为新的"共用总线"。2024 年上半年还没人关注这个词，现在已经是产品 pitch 的核心术语。

**趋势二："openclaw / Hermes Agent 风潮"正在形成明确的命名体系**
Top 榜里 "open[X]claude / openclaw / openclaw" 的命名反复出现（#1 openclaude / #2 graphify README 点名 OpenClaw / #6 claude-skills 兼容 OpenClaw 和 Hermes Agent）。这不是巧合——一批"不想被 Anthropic 生态绑死"的项目在自发形成"open* 家族"，就像当年的"open* LLM"（OpenLLM、OpenChatKit）一样。这是个**正在发芽的社区身份认同**。

**趋势三：本地化路线出现两条分化——"省事派 vs 选择自由派"**
- 省事派（#7 Open-AutoGLM / #3 Off Grid）：直接给你模型 + 框架，下载即用
- 选择自由派（#15 mobilerun / #1 openclaude）：SDK 归 SDK，模型你自己选
这个分化在 mobile-ai 和 ai-coding 两个类别上都重复出现，说明是跨领域的用户分层现象。两条路线都有忠诚用户，**"更好"没有单一答案**。

**趋势四：Coding Agent 开始把"工程化"做厚**
从"chat with code"升级到"managed agents"：Vibe Kanban（#11）和 Multica（#12）把 Agent 当成团队成员管理；Kilo（#18）统一账单；pi-mono（#9）做 session 训练数据开源。**"让 Agent 干活"已不是瓶颈，"让 Agent 在团队里存在"才是新战场**。

**潜在空白**
- **iOS 专属 Agent 生态严重缺席**：mobile-ai 榜里除了 Open-AutoGLM 和 mobilerun，其他几乎全是 Android 优先
- **本地化 RAG 基建没入榜**：kreuzberg（#14）是唯一接近的，但专注于"抽取"；"本地向量库 + embeddings + 检索链"缺席
- **中文开源 coding agent CLI 缺席**：除了 #17 comfyui_LLM_party 外，中文团队的 Coding Agent CLI 几乎没见身影（智谱 AutoGLM 是 mobile 向）

---

## ⑤ 给用户的行动建议

按"目标 → 入手顺序"给三条路径：

**路径 A：对标 openclaw / Hermes Agent 做标杆研究**
1. 先克隆 **#1 openclaude** 读 provider 抽象代码（这是"跨模型统一 CLI"的最干净参考实现）
2. 再看 **#9 pi-mono** 的 package 拆分——它给了"Coding Agent 的正交组件"该怎么分
3. 用 **#11 vibe-kanban** 体验"给 agent 派任务"的 UI 交互，决定你是否要这条路线

**路径 B：做一个本地/离线优先的 AI 产品**
1. 先装 **#3 Off Grid**（消费品学习对象）和 **#4 BrowserAI**（浏览器路径）亲手体验
2. 再看 **#5 agents-from-scratch** 搞清楚 Agent 架构原理（**不要跳过这一步**）
3. 最后决定是用 **#17 comfyui_LLM_party**（节点式）还是自己从 #5 的原理出发写

**路径 C：做手机 Agent 方向**
1. **#7 Open-AutoGLM** 和 **#15 mobilerun 都必须读**——它们代表两种路线，你必须都懂
2. 体验智谱 AI 输入法（autoglm.zhipuai.cn/autotyper/）感受消费级产品
3. 如果决定走 LLM-agnostic，用 mobilerun 做 PoC；如果决定走"模型一体化"，用 Open-AutoGLM 做 PoC；**千万不要合并，这是路线取舍**

**只扫 README 就够的项目**（价值高但不一定要深读代码）
- #2 graphify（心智模型价值大于代码实现）
- #8 awesome-design-md（直接当资源库用）
- #6 claude-skills（拿来当 skill 市场模板）

**可以直接跳过的类别**（对标你的目标）
- 如果你做 openclaw 方向，#16 AI-Guide-and-Demos-zh_CN 可跳过（入门向，已熟人群不需要）
- 如果你做桌面 Agent，#10 hexstrike-ai 可跳过（太垂直于安全领域）

---

**📄 数据位置**
- 候选池：`output/search_merged.json`（87 项）
- 评分明细：`output/scored_results.json`（含每个子项打分）
- 分类别原始结果：`output/search_local-ai.json` / `output/search_ai-coding.json` / `output/search_ai-workflow.json` / `output/search_mobile-ai.json`

*扫描日期：2026-04-27 · 报告由 AI Scout skill 生成 · GitHub API 速率 5000/h（已认证）*
