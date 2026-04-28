#!/usr/bin/env python3
"""
AI Scout - 项目评分脚本

读取搜索结果 JSON 文件，按 SCORING_CONFIG 中声明的维度对每个仓库评分，
输出评分排名。

==============================================================================
如何调整评分规则 —— 只需修改 SCORING_CONFIG
==============================================================================

所有阈值、关键词表、权重都集中在文件顶部的 SCORING_CONFIG 中。
评分函数 (_score_numeric / _score_keyword_bucket 等) 只是通用解释器，
不需要改动函数体就能重新调参。

当前权重分配（总分 100）：
  AI 相关性 30 + 实用性 20 + 新颖性 20 + 活跃度 15 + 影响力 15

用法：
    python3 score_projects.py --input output/search_results.json --top 10
    python3 score_projects.py --input output/search_results.json --output output/scored.json
"""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path


# ============================================================================
#                           ★ 评分配置（唯一改动点）★
# ============================================================================
#
# 每个维度一个 dict，结构：
#   {
#       "max":  <int>,              # 该维度满分（= 权重）
#       "components": [             # 子项列表，所有子项得分相加
#           {
#               "name":   "xxx",    # 子项名（写报告用）
#               "type":   "numeric" | "keyword_bucket" | "ratio_bucket"
#                        | "text_length" | "count_bucket" | "age_bucket",
#               "field":  "...",    # 从哪个 repo 字段取值
#               "max":    <int>,    # 该子项满分
#               ...                 # 具体 type 的其它参数
#           },
#           ...
#       ],
#   }
#
# 支持的子项 type：
#
#   numeric          :  数值阈值分段。参数：thresholds=[(门槛, 得分), ...]
#                       规则：从高到低匹配第一个满足 value >= 门槛 的项。
#
#   keyword_bucket   :  在文本里数命中了多少关键词/正则，再按命中数分段。
#                       参数：
#                         sources  = ["readme"|"description"|"name"|"topics"|"language"]
#                         keywords = [...]（字符串或正则，自动识别）
#                         buckets  = [(命中数门槛, 得分), ...]（从高到低）
#
#   ratio_bucket     :  计算 field_a / field_b 的比值，按区间给分。
#                       参数：
#                         numerator   = "open_issues"
#                         denominator = "stars"
#                         ranges      = [((lo, hi), 得分), ...]
#                         (lo, hi) 为开区间；用 None 表示无穷
#
#   text_length      :  按文本字符长度分段。参数：field, thresholds
#
#   count_bucket     :  数字段里子串/模式出现的次数（如 "```" 数代码块数）。
#                       参数：field, pattern（子串或正则，is_regex 控制）, buckets
#
#   age_bucket       :  按 repo 某个日期字段到现在的天数分段。
#                       参数：field=pushed_at/created_at/updated_at, thresholds
#
#   license_check    :  许可证是否为 OSI 标准。参数：osi_list, osi_score, other_score
#
#   ratio_per_month  :  field / 仓库创建月龄，按速率分段。
#                       参数：field=stars, thresholds=[(速率门槛, 分), ...]
#
# ---------------------------------------------------------------------------

SCORING_CONFIG = {

    # ========================================================================
    # AI 相关性 —— 30 分（权重最大：我们是 AI Scout，这是核心筛子）
    # ========================================================================
    "ai_relevance": {
        "max": 30,
        "components": [

            # ① 核心 AI 词在 name/description 中的命中（12 分）
            #    名字/简介里直接出现 = 项目主打 AI；比藏在 README 里更有说服力
            {
                "name": "ai_keywords_in_title",
                "type": "keyword_bucket",
                "sources": ["name", "description"],
                "keywords": [
                    # 大模型与训练
                    "llm", "large language model", "gpt", "llama", "mistral",
                    "qwen", "deepseek", "gemini", "claude",
                    "transformer", "diffusion", "embedding", "fine-tune",
                    "fine-tuning", "rlhf", "quantization", "inference",
                    # Agent 赛道（新增：原版没有）
                    "agent", "agents", "ai agent", "autonomous agent",
                    "multi-agent", "agentic", "copilot", "assistant",
                    # RAG / 检索
                    "rag", "retrieval-augmented", "vector database",
                    # 通用 AI
                    "neural network", "deep learning", "machine learning",
                    "nlp", "multimodal",
                    # === 中文关键词（新增）===
                    # 大模型
                    "大模型", "大语言模型", "语言模型", "预训练",
                    "通义千问", "文心一言", "月之暗面", "豆包",
                    # Agent / 智能体
                    "智能体", "智能代理", "自主代理", "多智能体",
                    "助手", "副驾", "副驾驶",
                    # 生成与推理
                    "生成式", "扩散模型", "推理", "微调", "量化",
                    "思维链", "工具调用", "函数调用",
                    # 通用 AI
                    "人工智能", "机器学习", "深度学习", "神经网络",
                    "自然语言", "多模态", "向量数据库", "知识库",
                    "检索增强",
                ],
                "buckets": [(3, 12), (2, 9), (1, 6)],
            },

            # ② 核心 AI 词在 README 中的命中（8 分）
            {
                "name": "ai_keywords_in_readme",
                "type": "keyword_bucket",
                "sources": ["readme"],
                "keywords": [
                    "llm", "large language model", "ai agent", "rag",
                    "retrieval-augmented", "diffusion", "transformer",
                    "gpt", "llama", "mistral", "embedding",
                    "fine-tuning", "multimodal", "neural network",
                    "deep learning", "machine learning", "nlp",
                    "quantization", "inference",
                    # Agent（新增）
                    "autonomous agent", "agentic", "tool use", "tool calling",
                    "function calling", "reasoning",
                    # === 中文关键词（新增）===
                    "大模型", "大语言模型", "语言模型",
                    "智能体", "智能代理", "自主代理", "多智能体",
                    "人工智能", "机器学习", "深度学习", "神经网络",
                    "自然语言处理", "多模态",
                    "检索增强", "向量数据库", "知识库",
                    "微调", "量化", "推理", "预训练",
                    "思维链", "工具调用", "函数调用",
                    "生成式", "扩散模型",
                ],
                "buckets": [(5, 8), (3, 6), (1, 3)],
            },

            # ③ AI 技术栈命中（6 分）
            {
                "name": "ai_frameworks",
                "type": "keyword_bucket",
                "sources": ["readme", "topics"],
                "keywords": [
                    "pytorch", "tensorflow", "jax", "transformers",
                    "huggingface", "langchain", "llamaindex", "vllm",
                    "ollama", "openai", "anthropic", "chromadb", "pinecone",
                    "faiss", "diffusers", "deepspeed", "autogen", "crewai",
                    "langgraph", "pydantic-ai",
                ],
                "buckets": [(3, 6), (2, 4), (1, 2)],
            },

            # ④ GitHub topic 标签命中（4 分）
            {
                "name": "ai_topics",
                "type": "keyword_bucket",
                "sources": ["topics"],
                "keywords": [
                    "machine-learning", "deep-learning",
                    "artificial-intelligence", "nlp",
                    "natural-language-processing", "computer-vision",
                    "llm", "large-language-models", "transformers",
                    "pytorch", "tensorflow", "gpt", "chatgpt",
                    "langchain", "rag", "ai", "ml", "neural-network",
                    "generative-ai", "agent", "ai-agent", "llm-agent",
                ],
                "buckets": [(3, 4), (2, 3), (1, 2)],
            },
        ],
    },

    # ========================================================================
    # 实用性 —— 20 分（从 5 分上调，涵盖"能用"的全景）
    # ========================================================================
    "practicality": {
        "max": 20,
        "components": [

            # ① 在线 Demo / 体验入口（5 分）
            {
                "name": "live_demo",
                "type": "keyword_bucket",
                "sources": ["readme"],
                "keywords": [
                    r"huggingface\.co/spaces", r"gradio\.",
                    r"streamlit\.", r"demo[:\s]", "live demo",
                    "playground", "try it", "colab",
                    r"vercel\.app", r"netlify\.app",
                ],
                "buckets": [(2, 5), (1, 3)],
            },

            # ② 清晰的依赖声明（3 分）
            {
                "name": "dependencies",
                "type": "keyword_bucket",
                "sources": ["readme"],
                "keywords": [
                    "requirements.txt", "pyproject.toml", "setup.py",
                    "package.json", "cargo.toml", "go.mod", "pom.xml",
                    "build.gradle",
                ],
                "buckets": [(1, 3)],
            },

            # ③ 快速开始指引（3 分）
            {
                "name": "quickstart",
                "type": "keyword_bucket",
                "sources": ["readme"],
                "keywords": [
                    r"##?\s*quick\s*start",
                    r"##?\s*getting\s*started",
                    r"##?\s*usage",
                    r"##?\s*installation",
                    r"in\s+\d+\s+(minutes?|steps?|lines?)",
                ],
                "buckets": [(2, 3), (1, 2)],
            },

            # ④ 生产部署特征（5 分）—— Docker / K8s / Serverless / REST API
            {
                "name": "production_features",
                "type": "keyword_bucket",
                "sources": ["readme"],
                "keywords": [
                    "docker", "dockerfile", "docker-compose",
                    "kubernetes", "helm chart", "k8s",
                    "rest api", "openapi", "swagger",
                    "grpc", "serverless", "aws lambda",
                    "cloud run", "fly.io",
                ],
                "buckets": [(3, 5), (2, 3), (1, 2)],
            },

            # ⑤ 文档成熟度（4 分）—— 文档齐备本身就是"好用"的信号
            #    把原"文档质量"维度浓缩成这一项保留
            {
                "name": "docs_maturity",
                "type": "keyword_bucket",
                "sources": ["readme"],
                "keywords": [
                    # 安装段落
                    r"##?\s*(install|installation|setup)",
                    "pip install", "npm install", "brew install", "docker pull",
                    # 代码示例（```）——当成一个正则计数
                    r"```[a-z]*\n",
                    # 架构章节 + 图片
                    r"##?\s*(architecture|design|overview|how it works)",
                    r"!\[.*\]\(.*\.(png|jpg|svg|gif)",
                    # 徽章 / CI
                    r"!\[.*\]\(https?://img\.shields\.io",
                    r"!\[.*\]\(https?://github\.com/.*(actions|workflows)",
                ],
                "buckets": [(4, 4), (3, 3), (2, 2), (1, 1)],
            },
        ],
    },

    # ========================================================================
    # 新颖性 —— 20 分（从 5 分上调：我们 Scout 就是要抓新的）
    # ========================================================================
    "novelty": {
        "max": 20,
        "components": [

            # ① 仓库创建新近度（8 分）—— 年龄是最硬的"新"指标
            {
                "name": "created_recency",
                "type": "age_bucket",
                "field": "created_at",
                # 天数阈值 → 得分（越新越高）
                "thresholds": [
                    (30,  8),   # 1 个月内
                    (90,  6),   # 3 个月内
                    (180, 4),   # 半年内
                    (365, 2),   # 1 年内
                ],
            },

            # ② Star 增长速率（6 分）—— star/月 比 star 绝对值更公平
            {
                "name": "star_velocity",
                "type": "ratio_per_month",
                "field": "stars",
                "age_field": "created_at",
                # star/月 → 得分
                "thresholds": [
                    (500, 6),   # >500 star/月：爆款级
                    (200, 5),
                    (100, 4),
                    (50,  3),
                    (20,  2),
                    (5,   1),
                ],
            },

            # ③ 前沿技术关键词（4 分）
            {
                "name": "cutting_edge",
                "type": "keyword_bucket",
                "sources": ["readme"],
                "keywords": [
                    "gpt-4", "gpt-4o", "claude 3", "gemini",
                    "llama3", "llama 3", "qwen2", "qwen 2",
                    "deepseek-v2", "deepseek-v3", "deepseek-r1",
                    "mistral", "mixtral",
                    "mamba", "rwkv", "state space", "moe",
                    "mixture of experts", "speculative decoding",
                    "flash attention", "rlhf", "dpo", "grpo",
                    "mcp", "model context protocol", "a2a",
                    "agentic", "multi-agent", "tool use",
                    "computer use", "reasoning model",
                    # === 中文前沿词（新增）===
                    "智能体", "多智能体", "大模型", "多模态大模型",
                    "思维链", "推理模型", "工具调用", "模型上下文协议",
                ],
                "buckets": [(3, 4), (2, 3), (1, 2)],
            },

            # ④ 学术背景 / 论文支撑（2 分）
            {
                "name": "research_backed",
                "type": "keyword_bucket",
                "sources": ["readme"],
                "keywords": [
                    r"arxiv\.org", "paper", "publication",
                    r"```bibtex", r"@article\{", r"@inproceedings\{",
                ],
                "buckets": [(2, 2), (1, 1)],
            },
        ],
    },

    # ========================================================================
    # 活跃度 —— 15 分（从 20 降到 15）
    # ========================================================================
    "activity": {
        "max": 15,
        "components": [

            # ① 最近 push（7 分）
            {
                "name": "recent_push",
                "type": "age_bucket",
                "field": "pushed_at",
                "thresholds": [
                    (7,   7),   # 本周有提交
                    (30,  5),
                    (90,  3),
                    (180, 1),
                ],
            },

            # ② Issue/Star 比例（5 分）—— 社区健康度
            {
                "name": "issue_star_ratio",
                "type": "ratio_bucket",
                "numerator": "open_issues",
                "denominator": "stars",
                "ranges": [
                    ((0.01, 0.1),  5),  # 健康区间
                    ((0.0,  0.01), 3),  # Issue 偏少
                    ((0.1,  0.3),  2),  # Issue 偏多
                    ((0.3,  None), 1),  # Issue 过载
                ],
            },

            # ③ 仓库体量（3 分）—— 用 size 近似代码投入
            {
                "name": "repo_size",
                "type": "numeric",
                "field": "size",
                "thresholds": [
                    (50000, 3),
                    (10000, 2),
                    (1000,  1),
                ],
            },
        ],
    },

    # ========================================================================
    # 影响力 —— 15 分（从 25 降到 15，降低 star 霸权）
    # ========================================================================
    "influence": {
        "max": 15,
        "components": [

            # ① Star 数（8 分）
            {
                "name": "stars",
                "type": "numeric",
                "field": "stars",
                "thresholds": [
                    (10000, 8),
                    (5000,  7),
                    (1000,  5),
                    (500,   4),
                    (100,   2),
                    (50,    1),
                ],
            },

            # ② Fork 数（5 分）
            {
                "name": "forks",
                "type": "numeric",
                "field": "forks",
                "thresholds": [
                    (2000, 5),
                    (500,  4),
                    (100,  3),
                    (50,   2),
                    (10,   1),
                ],
            },

            # ③ Watcher 数（2 分）
            {
                "name": "watchers",
                "type": "numeric",
                "field": "watchers",
                "thresholds": [
                    (500, 2),
                    (50,  1),
                ],
            },
        ],
    },
}


# 评级分段：总分 → 中文评级
RATING_THRESHOLDS = [
    (80, "优秀"),
    (60, "良好"),
    (40, "一般"),
    (20, "较差"),
    (0,  "差"),
]


# ============================================================================
#                        通用评分解释器（一般不用改）
# ============================================================================


def days_since(date_str):
    """从 ISO 时间串到现在的天数；解析失败返回 9999。"""
    if not date_str:
        return 9999
    try:
        dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        now = datetime.now(timezone.utc)
        return (now - dt).days
    except (ValueError, TypeError):
        return 9999


def _get_text(repo, source):
    """按 source 名从 repo 里取可搜索文本，统一小写。"""
    if source == "readme":
        return (repo.get("readme_content") or "").lower()
    if source == "description":
        return (repo.get("description") or "").lower()
    if source == "name":
        return (repo.get("name", "") + " " + repo.get("full_name", "")).lower()
    if source == "topics":
        return " ".join(t.lower() for t in repo.get("topics", []))
    if source == "language":
        return (repo.get("language") or "").lower()
    return ""


def _keyword_hit(text, kw):
    """判断一个关键词/正则是否命中文本。
    规则：含 [\\.*+?()\\s] 等正则元字符视为正则，否则做子串匹配。
    """
    if any(c in kw for c in r".*+?()[]{}|\\") or kw.startswith("##"):
        try:
            return re.search(kw, text) is not None
        except re.error:
            return kw.lower() in text
    return kw.lower() in text


def _pick_bucket(value, buckets):
    """buckets 形如 [(门槛, 得分), ...]，从大到小找到第一个 value>=门槛。"""
    for threshold, points in buckets:
        if value >= threshold:
            return points
    return 0


def _score_numeric(repo, cfg):
    """type=numeric：repo[field] 直接按阈值分段。"""
    value = repo.get(cfg["field"], 0) or 0
    return _pick_bucket(value, cfg["thresholds"])


def _score_keyword_bucket(repo, cfg):
    """type=keyword_bucket：数多个 source 里关键词命中总数，按分段给分。"""
    text = " ".join(_get_text(repo, s) for s in cfg["sources"])
    hits = sum(1 for kw in cfg["keywords"] if _keyword_hit(text, kw))
    return _pick_bucket(hits, cfg["buckets"])


def _score_ratio_bucket(repo, cfg):
    """type=ratio_bucket：a/b 的比值落在哪个区间。"""
    num = repo.get(cfg["numerator"], 0) or 0
    den = repo.get(cfg["denominator"], 0) or 0
    if den <= 0:
        return 0
    ratio = num / den
    for (lo, hi), points in cfg["ranges"]:
        lo_ok = ratio > lo if lo is not None else True
        hi_ok = ratio < hi if hi is not None else True
        if lo_ok and hi_ok:
            return points
    return 0


def _score_age_bucket(repo, cfg):
    """type=age_bucket：该日期字段到现在多少天，越小越高分。
    thresholds=[(天数, 得分)...] 从小到大匹配第一个。
    """
    days = days_since(repo.get(cfg["field"]))
    for threshold, points in cfg["thresholds"]:
        if days <= threshold:
            return points
    return 0


def _score_ratio_per_month(repo, cfg):
    """type=ratio_per_month：field / 仓库月龄，按速率分段。
    用于"star 增长速率"这类时间归一化指标。
    """
    value = repo.get(cfg["field"], 0) or 0
    age_days = days_since(repo.get(cfg.get("age_field", "created_at")))
    months = max(age_days / 30.0, 0.5)  # 最少按半个月算，避免新仓库分母过小
    rate = value / months
    return _pick_bucket(rate, cfg["thresholds"])


# 调度表：type → 解释器
_SCORER_DISPATCH = {
    "numeric":          _score_numeric,
    "keyword_bucket":   _score_keyword_bucket,
    "ratio_bucket":     _score_ratio_bucket,
    "age_bucket":       _score_age_bucket,
    "ratio_per_month":  _score_ratio_per_month,
}


def score_dimension(repo, dim_cfg):
    """按 dim_cfg 给一个维度评分，返回 (总分, {子项: 得分} 细目)。"""
    breakdown = {}
    total = 0
    for comp in dim_cfg["components"]:
        scorer = _SCORER_DISPATCH.get(comp["type"])
        if not scorer:
            breakdown[comp["name"]] = 0
            continue
        pts = scorer(repo, comp)
        # 保护：子项得分不超过它自己声明的 max（如果配置了）
        if "max" in comp:
            pts = min(pts, comp["max"])
        breakdown[comp["name"]] = pts
        total += pts
    # 整个维度也不超过维度 max
    total = min(total, dim_cfg["max"])
    return total, breakdown


def score_repository(repo):
    """对单个仓库全维度评分，返回 {维度: 分数, total: 总分}。
    同时把子项细目放到 repo-level 的 _breakdown（调用方可选择性保留）。
    """
    scores = {}
    breakdown = {}
    for dim_name, dim_cfg in SCORING_CONFIG.items():
        dim_score, dim_break = score_dimension(repo, dim_cfg)
        scores[dim_name] = dim_score
        breakdown[dim_name] = dim_break
    scores["total"] = sum(v for k, v in scores.items() if k != "total")
    return scores, breakdown


def determine_rating(total_score):
    """根据总分确定评级标签。"""
    for threshold, label in RATING_THRESHOLDS:
        if total_score >= threshold:
            return label
    return "差"


# ============================================================================
#                                 主流程
# ============================================================================


def main():
    parser = argparse.ArgumentParser(
        description="对搜索结果中的 AI 仓库进行评分和排名"
    )
    parser.add_argument("--input", type=str, required=True,
                        help="搜索结果 JSON 文件路径")
    parser.add_argument("--output", type=str, default=None,
                        help="输出文件路径（默认：output/scored_results.json）")
    parser.add_argument("--top", type=int, default=None,
                        help="仅输出排名前 N 的结果")
    parser.add_argument("--with-breakdown", action="store_true",
                        help="输出每个维度下子项的详细得分（调试用）")

    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"❌ 输入文件未找到：{input_path}", file=sys.stderr)
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    repositories = data.get("repositories", [])
    print(f"📊 正在评分 {len(repositories)} 个仓库...\n", file=sys.stderr)

    scored_repos = []
    for repo in repositories:
        scores, breakdown = score_repository(repo)
        entry = {
            "full_name": repo["full_name"],
            "url": repo["url"],
            "description": repo.get("description", ""),
            "stars": repo.get("stars", 0),
            "forks": repo.get("forks", 0),
            "language": repo.get("language", ""),
            "license": repo.get("license", "None"),
            "topics": repo.get("topics", []),
            "created_at": repo.get("created_at", ""),
            "updated_at": repo.get("updated_at", ""),
            "scores": scores,
            "rating": determine_rating(scores["total"]),
        }
        if args.with_breakdown:
            entry["breakdown"] = breakdown
        scored_repos.append(entry)

    scored_repos.sort(key=lambda r: r["scores"]["total"], reverse=True)

    if args.top:
        scored_repos = scored_repos[: args.top]

    output_data = {
        "metadata": {
            **data.get("metadata", {}),
            "scored_at": datetime.now(timezone.utc).isoformat(),
            "total_scored": len(scored_repos),
            "weights": {k: v["max"] for k, v in SCORING_CONFIG.items()},
        },
        "rankings": scored_repos,
    }

    output_path = args.output
    if not output_path:
        output_dir = Path(__file__).parent.parent / "output"
        output_dir.mkdir(exist_ok=True)
        output_path = str(output_dir / "scored_results.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

    print(f"📄 评分结果已保存到：{output_path}\n", file=sys.stderr)

    # 排名摘要
    print("=" * 78)
    print("  AI Scout — 项目排名  "
          f"(权重：AI相关性{SCORING_CONFIG['ai_relevance']['max']}"
          f" + 实用性{SCORING_CONFIG['practicality']['max']}"
          f" + 新颖性{SCORING_CONFIG['novelty']['max']}"
          f" + 活跃度{SCORING_CONFIG['activity']['max']}"
          f" + 影响力{SCORING_CONFIG['influence']['max']})")
    print("=" * 78)

    for i, repo in enumerate(scored_repos, 1):
        s = repo["scores"]
        print(f"\n#{i:>2}  [{s['total']:>3}/100]  ⭐ {repo['stars']:>6}  "
              f"{repo['full_name']}")
        print(f"     {(repo['description'] or '')[:80]}")
        print(
            f"     AI相关:{s.get('ai_relevance',0):>3}/30  "
            f"实用性:{s.get('practicality',0):>3}/20  "
            f"新颖性:{s.get('novelty',0):>3}/20  "
            f"活跃度:{s.get('activity',0):>3}/15  "
            f"影响力:{s.get('influence',0):>3}/15"
        )
        print(f"     评级：{repo['rating']}  |  {repo['url']}")

    print("\n" + "=" * 78)


if __name__ == "__main__":
    main()
