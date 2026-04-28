---
name: ai-scout
description: 当用户想要发现、搜索、评估或挖掘 GitHub 上有价值的 AI 相关开源项目时，应使用此技能。它通过 AI 相关关键词搜索 GitHub 仓库，分析其 README.md 文件，并根据可配置的规则（活跃度、影响力、文档质量、AI 相关性、新颖性）对项目进行评分。触发短语包括"查找 AI 项目"、"搜索 GitHub"、"发现 AI 工具"、"评估 AI 项目"、"查找热门 AI 项目"，或任何查找和排名 AI 开源项目的请求。
---

# AI Scout

## 概述

AI Scout 是一个用于发现和评估 GitHub 上有价值的 AI 相关开源项目的技能。它自动化了搜索仓库、分析 README 文档、并基于多维度评分体系生成排名推荐报告的整个流程。

## 工作流程

该技能按以下顺序执行：

### 步骤一：搜索 GitHub 仓库

执行 `scripts/search_github.py` 搜索 GitHub 上的 AI 相关仓库。

脚本主要有两种调用方式：

1. **批量模式（推荐默认）**：`--batch`
   把脚本顶部 `ENABLED_CATEGORIES` 声明的所有类别依次跑一遍，合并去重后写入
   `output/search_merged.json`，同时保留每个类别的原始结果 `output/search_<category>.json`。
   这是"一次完整扫描"的标准入口。

2. **单类别模式**：通过 `--category` 或 `--query` 跑一次性查询，输出到 `output/search_results.json`。

关键参数：
- `--batch`：运行 `ENABLED_CATEGORIES` 里所有启用类别，自动合并去重（生成 `search_merged.json`）
- `--category`：仅跑单个类别，可选值见 `CATEGORY_KEYWORDS`（当前脚本默认启用：`local-ai` / `ai-coding` / `ai-workflow` / `mobile-ai`）
- `--query`：自定义搜索查询（绕过类别配置）
- `--min-stars`：最低 star 数过滤（脚本内按类别粒度配置，可用 CLI 覆盖）
- `--max-results`：单次返回上限（默认跟随 `PER_CATEGORY_LIMIT`）
- `--sort`：排序方式，选项：`stars` / `updated` / `forks`（默认 `stars`）
- `--created-after`：仅包含在此日期之后创建的仓库（YYYY-MM-DD 格式）
- `--token`：GitHub 个人访问令牌（强烈推荐，避免 60 次/小时限流）

脚本顶部**集中配置区**可快速调节扫描行为（不用改函数逻辑）：
- `ENABLED_CATEGORIES`：启用哪些类别
- `PER_CATEGORY_LIMIT`：每类抓多少个仓库
- `MIN_STARS`：按类别或"类别/语言组"粒度配置 star 阈值
- `CREATED_AFTER`：新鲜度过滤（只看此日期后新建的仓库）
- `CATEGORY_KEYWORDS`：每个类别用什么词搜（支持中英分轮 `{"en":[...], "zh":[...]}` 格式，避免英文词把中文项目挤出搜索结果）

使用示例：
```bash
# 标准入口：跑 ENABLED_CATEGORIES 里所有类别并合并
python3 scripts/search_github.py --batch --token $GITHUB_TOKEN

# 临时只跑一个类别
python3 scripts/search_github.py --category mobile-ai --min-stars 100 --token $GITHUB_TOKEN
```

脚本输出：
- 批量模式：`output/search_<category>.json`（每类原始结果）+ `output/search_merged.json`（合并去重后用于评分）
- 单类模式：`output/search_results.json`

### 步骤二：评分与排名

执行 `scripts/score_projects.py` 对搜索到的项目进行评估和排名。

评分系统从 **5 个维度**评估项目，满分 100（权威定义见 `scripts/score_projects.py` 顶部的 `SCORING_CONFIG`，所有权重、关键词表、阈值都在那里，有中文注释）：

| 维度 | 权重 | 评估什么 |
|------|------|----------|
| **AI 相关性** | **30** | 项目是否是真正的 AI 项目：name/description/README 里的 AI 关键词命中，AI 框架/运行时（PyTorch/Transformers/LangChain/Ollama/vLLM/MCP…）识别，GitHub topics 对齐 |
| **实用性** | **20** | 能不能让读者立刻用起来：在线 Demo 入口、可安装包（pypi/npm/brew/apk）、Quickstart/Install 章节、代码示例/命令行示例的存在与密度 |
| **新颖性** | **20** | 仓库创建新近度 + 前沿技术信号（MCP / A2A / agentic / computer-use / reasoning model 等"2024 年后才热"的词） |
| **活跃度** | **15** | 最近 push 时间、Issue/PR 活跃度、近月提交频率 |
| **影响力** | **15** | Star / Fork / Watcher，叠加"每月 star 增速"以区分"老树"与"新贵" |

评分器结构：每个维度由若干 `components` 叠加，使用 5 种子项评估器（`numeric` / `keyword_bucket` / `ratio_bucket` / `text_length` / `count_bucket` / `age_bucket`），支持中英文混合匹配（中文词走子串匹配，英文词按元字符自动走正则或子串）。

最终按总分映射评级：
- 80+ 卓越 🔥 / 65-79 优秀 ✨ / 50-64 良好 ⭐ / 35-49 可关注 / <35 边缘

使用示例：
```bash
# 对批量搜索结果评分（常用）
python3 scripts/score_projects.py --input output/search_merged.json --output output/scored_results.json --top 20 --with-breakdown

# 对单类别结果评分
python3 scripts/score_projects.py --input output/search_results.json --top 10
```

`--with-breakdown` 会把每个子项的具体得分写进输出 JSON，写报告时非常有用。

### 步骤三：生成报告

评分完成后，以结构化的 Markdown 报告形式向用户展示结果。

**⚠️ 核心原则（最重要）**：这份报告的唯一目的是帮用户"决定要不要点进这个项目去看"。因此**项目的"作用 / 价值"才是报告主角**，而不是分数、星数、时间这些元数据。元数据只是辅助证据。

写每个 Top 项目时必须"回答读者的四个问题"：
1. 这个项目到底**是做什么的**？
2. 它**怎么做到**的？用了什么技术路线、什么别人没有的 trick？
3. 它**对我（用户）有什么具体用处**？能解决什么场景？
4. 它和同类有什么**差异**？什么情况下该选它、什么情况下不该选？

---

#### 报告必须包含的章节

**① 任务摘要**（简短表格）
- 用户诉求、搜索方向、搜索类别（含每类数量）、Star 阈值、新鲜度过滤
- 候选池规模、总 Star 数、平均分、高分项目数

**② 推荐榜单表格**（Top N）
- 字段：排名 / 总分 / 评级 / Star / 项目链接 / 类别 / **一句话定位（必须是"这个项目能让你做什么"的动词句，不是描述句）**
- 反例：❌ "开源 Coding Agent 平台"
- 正例：✅ "用一条命令把 Claude/DeepSeek/Ollama 统一成 Claude Code 风格的终端助手"
- ⚠️ **这张表只是"索引 / 目录"**。它不能替代 ③，必须紧接一段"深度分析"把每个项目展开写。如果报告里只有这张表没有 ③，视为**不合格产出**，必须重写。

**③ Top N 项目深度分析**（重点章节，每个项目至少 150-250 字）

⚠️ **硬性要求**：Top N 榜单里每一个项目都**必须**在此章节出现并按下面的模板写完整，不得用"篇幅过长"为由省略、合并、或改成表格。如果 N≥20 导致篇幅过大，允许把 Top 11-20 折叠为"精简卡片版"（仍必须含：一句话定位 / 在做什么 / 怎么做到 / 能用来干嘛 / 差异化 5 小节，只是每小节可压到 1-2 句），**但绝不允许只留一句话**。

每个项目**强制**按以下模板书写，小节不可省略：

```
### #N　<owner>/<repo>　<score>/100　<rating>　<类别 emoji> <类别名>

**🎯 一句话定位**：<动词句，说清楚"帮用户做什么"，不要只翻译 description>

**📖 这个项目在做什么**（2-4 句）
- 描述核心功能、目标用户、典型调用路径
- 避免直接抄 description，要"用自己的话"解释

**🔧 怎么做到的**（2-4 条要点）
- 用了哪些核心技术（具体框架、协议、模型、运行时）
- 有什么架构上的特点或别人没有的设计
- 从 README 里能看出来的"工程亮点"——命令行示例、依赖、集成方式

**💡 能用来干嘛 / 适用场景**（2-4 条 bullet）
- 具体落地场景，最好用"如果你要 X，可以用它来 Y"的句式
- 优先写对标 openclaw / Hermes Agent 方向的用途（本地化、桌面、CLI、MCP）

**🆚 差异化 / 对比同类**（1-3 句）
- 和同榜单其他项目、或行业已知方案（Cursor、Cline、Continue、Claude Code、Aider 等）的区别
- 说明"什么情况下该选它，什么情况下不该选"

**⚠️ 需要注意**（可选，1-2 句）
- 许可证不友好、活跃度存疑、Star 有刷嫌疑、文档稀薄、中文不友好等

**📊 原始数据**（折叠到一起，不占篇幅）
- 仓库地址、基础指标（⭐ Fork 语言 许可证 创建/更新时间 Topics）
- 评分细项（AI相关30 / 实用20 / 新颖20 / 活跃15 / 影响15）
- EN 原文 description（引用块）
```

**④ 跨项目横向观察**（2-4 段）
- 这批项目揭示了什么技术趋势？（例：MCP 从玩具变成基建、本地 LLM 从 CLI 走向桌面 GUI）
- 有哪些**值得警惕的重复造轮子**？
- 有哪些**方向上的空白**——即用户可能想找但这次没搜到的？

**⑤ 给用户的行动建议**（3-5 条）
- 如果用户有明确目标（如"对标 openclaw 选 2 个标杆研究"），给出建议的入手顺序
- 哪些项目值得克隆代码读、哪些只需扫 README、哪些可以直接跳过

---

#### 写作质量硬指标

- ❌ 禁止把 description 翻译一下就当"一句话定位"——那是 GitHub 自己的话，用户一看就能看到
- ❌ 禁止在"做什么"一段里堆砌 README 里的功能列表原文
- ✅ 必须从 `readme_content` 字段里**提炼**出项目的特色设计与落地场景
- ✅ 每个项目至少要有一句"对比同类"的判断，体现筛选价值
- ✅ 中文为主，英文术语保留（LLM / MCP / Agent 等不翻译）
- ✅ 所有"深描述"基于评分 JSON 中该项目的 `readme_content`，不可凭空编造

## GitHub API 速率限制处理

- 无令牌：60 次请求/小时（有限，适合小规模搜索）
- 使用个人访问令牌：5,000 次请求/小时（推荐用于较大规模搜索）
- 如果遇到限流，通知用户并建议提供 GitHub 令牌

## AI 类别关键词参考

各类别的详细关键词列表见 `scripts/search_github.py` 顶部的 `CATEGORY_KEYWORDS` 字典（唯一事实来源，含中英文分轮配置）。

**当前默认启用的 4 个类别（对标 openclaw / Hermes Agent / Andclaw / MobileClaw 方向）：**

- **local-ai**：本地 LLM 运行、桌面 AI 客户端、Ollama / LM Studio / llama.cpp 生态、离线推理
- **ai-coding**：AI 编码助手、终端 Agent、IDE 插件、代码生成（对标 Aider / Claude Code / Cursor / Cline）
- **ai-workflow**：computer-use Agent、浏览器自动化、MCP 服务器、本地办公自动化
- **mobile-ai**：手机端 AI Agent、安卓/iOS 智能体、无障碍自动化、手机操控大模型（含"claw 生态"专查轮）

**可额外打开的通用类别（默认注释掉）：**

- **llm**：大语言模型框架、SDK、GPT、LLaMA、Mistral、微调、提示词工程
- **agent**：通用 AI Agent 框架、多智能体、工具调用、函数调用、规划
- **rag**：检索增强生成、向量数据库、嵌入、知识库
- **multimodal**：视觉语言模型、图像生成、文生图、语音
- **training**：模型训练框架、RLHF、DPO、分布式训练
- **inference**：推理引擎、模型服务、LLM Gateway、量化、部署

**关键词设计约定**（重要）：
- 每个类别的关键词建议采用 `{"en": [...], "zh": [...]}` 分轮格式，英文和中文**独立跑一次查询再合并**，避免英文词把中文项目挤出 star 排序前几页
- 可新增自定义轮（如 `mobile-ai` 下的 `"claw"` 轮），配合 `MIN_STARS["<cat>/<lang>"]` 对小众生态下探 star 阈值

## 资源说明

### scripts/
- `search_github.py` — 通过 GitHub API 搜索 AI 仓库并获取 README 内容；顶部 `🎛️ 统一配置区` 集中了类别开关、每类数量、star 阈值、新鲜度、README 抓取设置等所有可调参数
- `score_projects.py` — 基于多维度评估规则对项目进行评分和排名；顶部 `SCORING_CONFIG` 声明了 5 个维度的权重、子项、关键词表与阈值，评分函数本身只是通用解释器

> 说明：本 skill 采用"代码即配置"——所有关键词/权重/阈值都在上述两个脚本顶部，以 Python 字面量形式维护，并带有详细中文注释。调参只改那里即可，不需要另外的配置文件或文档。
