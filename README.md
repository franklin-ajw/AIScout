# AIScout

> 一个 Agent Skill：自动发现、评估、汇总 GitHub 上最值得关注的 AI 开源项目。
>
> An Agent Skill that automatically discovers, evaluates, and ranks valuable AI-related open-source projects on GitHub.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)

## 这是什么

AIScout 是一个**面向 AI Agent 的能力包（Skill）**，也能作为独立 Python 脚本运行。它做三件事：

1. **搜索**：用精心维护的中英文分轮关键词，扫遍 GitHub 上的 AI 相关仓库，抓回元数据和 README
2. **评分**：按 5 个维度（AI 相关性 / 实用性 / 新颖性 / 活跃度 / 影响力）给每个项目打分，满分 100
3. **成报**：生成结构化 Markdown 报告，帮你判断"到底哪个项目值得点进去看"

默认聚焦四个方向：**本地 LLM / AI 编码助手 / AI 工作流自动化 / 手机端 AI Agent**（对标 Ollama / Claude Code / MCP 生态 / 手机 Agent 等前沿场景）。你也可以一行配置改成任意主题。

## 快速开始

### 方式一：作为 Agent Skill 安装（推荐）

把整个仓库放到你的 Agent Skill 目录下，Agent（CodeBuddy / Claude 等）就能自动识别和调用：

```bash
# CodeBuddy
git clone https://github.com/franklinai/AIScout.git ~/.codebuddy/skills/ai-scout

# Claude Code
git clone https://github.com/franklinai/AIScout.git ~/.claude/skills/ai-scout
```

然后对 Agent 说类似这样的话即可触发：

- "帮我扫一下最近的 AI 编码项目"
- "查找 GitHub 上值得关注的本地 LLM 工具"
- "发现一些手机端 AI Agent 项目并排名"

Agent 会读取仓库根的 `SKILL.md`，自动走"搜索 → 评分 → 报告"三步。

### 方式二：手动跑脚本（不需要 Agent）

```bash
git clone https://github.com/franklinai/AIScout.git
cd AIScout

# 强烈建议提供 GitHub Token（不提供每小时只能跑 60 次 API）
export GITHUB_TOKEN=ghp_xxxxxxxxxxxx

# 第一步：批量搜索（跑 ENABLED_CATEGORIES 里所有类别并合并去重）
python3 scripts/search_github.py --batch --token $GITHUB_TOKEN

# 第二步：评分排名并导出细项
python3 scripts/score_projects.py \
    --input output/search_merged.json \
    --output output/scored_results.json \
    --top 20 \
    --with-breakdown
```

产物会写到 `output/` 目录下，报告可以照着 [`examples/sample_report.md`](./examples/sample_report.md) 的格式手写或让 Agent 生成。

## 工作流程

```
┌───────────────────┐     ┌───────────────────┐     ┌──────────────────┐
│  search_github.py │ ──▶ │ score_projects.py │ ──▶ │  Markdown 报告    │
│                   │     │                   │     │  (由 Agent 或你  │
│  GitHub API       │     │  5 维度加权       │     │   手写生成)       │
│  抓元数据 + README │     │  中英文关键词匹配 │     │                  │
└───────────────────┘     └───────────────────┘     └──────────────────┘
       │                          │                         │
       ▼                          ▼                         ▼
search_<cat>.json          scored_results.json       examples/
search_merged.json         (含每项评分细项)            sample_report.md
```

## 评分维度

| 维度 | 权重 | 评估什么 |
|---|---|---|
| **AI 相关性** | **30** | name/description/README 里的 AI 关键词、框架（PyTorch/Transformers/LangChain/Ollama/vLLM/MCP…）、GitHub topics |
| **实用性** | **20** | 在线 Demo、可安装包（pypi/npm/brew/apk）、Quickstart/Install 章节、代码/命令行示例 |
| **新颖性** | **20** | 仓库创建新近度 + 前沿信号（MCP / A2A / agentic / computer-use / reasoning model 等 2024+ 词汇）|
| **活跃度** | **15** | 最近 push 时间、Issue/PR 活跃度、近月提交频率 |
| **影响力** | **15** | Star / Fork / Watcher，叠加"每月 star 增速"区分老树与新贵 |

总分 → 评级：**80+ 卓越 🔥 / 65-79 优秀 ✨ / 50-64 良好 ⭐ / 35-49 可关注 / <35 边缘**

## 自定义

本项目采用**"代码即配置"**：所有关键词、权重、阈值都以 Python 字面量形式写在脚本顶部，带详细中文注释，**不需要额外的配置文件**。

- 改**搜索关键词 / 启用哪些类别 / star 阈值 / 新鲜度**：编辑 [`scripts/search_github.py`](./scripts/search_github.py) 顶部的 `🎛️ 统一配置区`
- 改**评分权重 / 每个维度的关键词表 / 子项阈值**：编辑 [`scripts/score_projects.py`](./scripts/score_projects.py) 顶部的 `SCORING_CONFIG`

典型调参场景：

```python
# 想专注看"本地大模型"一个方向？
ENABLED_CATEGORIES = ["local-ai"]

# 想把门槛提到 star ≥ 500？
MIN_STARS = {"default": 500}

# 只看最近一年新建的仓库？
CREATED_AFTER = "2025-04-27"

# 想加一个全新的类别"语音 AI"？
CATEGORY_KEYWORDS["voice-ai"] = {
    "en": ["voice agent", "speech LLM", "TTS", "STT"],
    "zh": ["语音智能体", "语音大模型"],
}
```

## 示例产出

看看实际跑出来的报告长什么样：[`examples/sample_report.md`](./examples/sample_report.md)

包含：任务摘要表、Top N 榜单表、每个项目的"一句话定位 / 在做什么 / 怎么做到 / 适用场景 / 差异化对比"深度分析、跨项目横向观察、行动建议。

## 目录结构

```
AIScout/
├── SKILL.md                 # Agent Skill 定义（工作流程 + 报告规范）
├── README.md                # 本文件
├── LICENSE                  # MIT
├── scripts/
│   ├── search_github.py     # 搜索脚本（含 CATEGORY_KEYWORDS 等所有搜索配置）
│   └── score_projects.py    # 评分脚本（含 SCORING_CONFIG 等所有评分配置）
├── examples/
│   └── sample_report.md     # 一份真实产出的报告样例
└── output/                  # 运行产物（.gitignore 中已忽略）
```

## GitHub API 速率限制

- **无 Token**：60 次请求/小时，基本跑不完一次完整扫描
- **有 Token**：5,000 次请求/小时，推荐配置

创建 Token：https://github.com/settings/tokens → 只需勾选 `public_repo` 权限即可。

## 常见问题

**Q: 为什么不做成 pip 包？**
A: 当前规模下"两个独立脚本 + 代码即配置"是最低摩擦的形态，改动 = 直接看脚本顶部的中文注释。做成包会引入 `__init__.py` / CLI 入口 / import 路径等额外复杂度，收益不大。如果以后社区有 `pip install` 诉求再说。

**Q: 中文项目为什么搜不到？**
A: 关键词配置支持 `{"en": [...], "zh": [...]}` 分轮格式，中英文**独立跑一次查询再合并**，避免英文关键词把中文项目挤出 star 排序前几页。如果你发现某个方向中文覆盖不够，直接在 `CATEGORY_KEYWORDS` 对应类别的 `zh` 轮里加词即可。

**Q: 可以换 GitLab / Gitee 吗？**
A: 现在只支持 GitHub API。结构上 `search_github.py` 是独立的搜索器，未来增加 `search_gitee.py` 并让 `score_projects.py` 消费同样格式的 JSON 是可行的，欢迎 PR。

## 贡献

欢迎以任何形式参与：

- 🐛 报告 bug 或关键词召回问题（例："某个方向本该能搜到的 X 项目没出现"）
- 💡 建议新的类别或评分维度
- 🔧 提交 PR 优化关键词表、调整权重、增强输出格式

## License

[MIT](./LICENSE) © 2026 AIScout Contributors
