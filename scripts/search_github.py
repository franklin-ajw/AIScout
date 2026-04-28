#!/usr/bin/env python3
"""
AI Scout - GitHub 仓库搜索脚本

搜索 GitHub 上与 AI 相关的仓库，获取其元数据和 README 内容，
输出结构化的 JSON 结果供后续评分和分析使用。

用法：
    python3 search_github.py --category agent --min-stars 500 --max-results 20
    python3 search_github.py --query "LLM agent framework" --sort updated
    python3 search_github.py --category rag --created-after 2025-01-01 --token ghp_xxx
"""

import argparse
import json
import os
import sys
import time
import base64
from datetime import datetime, timedelta
from pathlib import Path

try:
    import urllib.request
    import urllib.error
    import urllib.parse
except ImportError:
    print("错误：需要 urllib 模块（Python 标准库自带）")
    sys.exit(1)


# ═══════════════════════════════════════════════════════════════════════════
#  🎛️  统一配置区（调整本项目行为只需改这里）
# ═══════════════════════════════════════════════════════════════════════════
#
#  一次完整任务的流程：
#     1. 对 ENABLED_CATEGORIES 中的每个类别，搜 PER_CATEGORY_LIMIT 个仓库
#     2. 合并去重后送进评分脚本
#     3. 评分脚本按 --top N 个项目写入最终报告（N 通过 score_projects.py --top 参数控制）
#
#  改完下列变量即可调整整次扫描的范围与深度，无需改下面的函数逻辑。
# ═══════════════════════════════════════════════════════════════════════════

# ---- ①  要启用哪些类别（注释掉即可禁用）----------------------------------
#
# 可选值：CATEGORY_KEYWORDS 字典里的所有 key
# 默认聚焦"把大模型带到本地"的方向（对标 openclaw / Hermes Agent）
ENABLED_CATEGORIES = [
    "local-ai",      # 🏠 本地 LLM 桌面 / CLI 客户端
    "ai-coding",     # 💻 AI 编码助手 / IDE Agent
    "ai-workflow",   # 🔗 MCP / computer-use / 本地自动化
    "mobile-ai",     # 📱 手机端 AI Agent / 无障碍自动化（含安卓/iOS）
    # "llm",         # LLM 框架 / SDK
    # "agent",       # 通用 Agent 框架
    # "rag",         # RAG / 向量数据库
    # "multimodal",  # 多模态 / 视觉语言 / 扩散
    # "training",    # 训练框架 / RLHF
    # "inference",   # 推理引擎 / LLM Gateway
]

# ---- ②  每个类别拉多少个仓库 --------------------------------------------
#
# GitHub 搜索 API 单页最多 100 条；调越大耗时越长（主要卡在 README 下载）
PER_CATEGORY_LIMIT = 20

# ---- ③  Star 阈值 --------------------------------------------------------
#
# 最低 star 数；可按"类别"或"类别/语言组"粒度区分（没单独配置的就用 default）
#
# 支持两种 key 形式：
#   - "ai-workflow"        → 整个类别的阈值
#   - "mobile-ai/claw"     → 仅该类别下 claw 语言组生效（粒度更细）
#
# 查找顺序：先精确 "cat/lang" → 再类别 "cat" → 最后 "default"
MIN_STARS = {
    "default": 500,
    "ai-workflow": 300,       # MCP 等新方向项目 star 普遍偏低，阈值要放宽
    "mobile-ai": 100,         # 移动端 AI Agent 生态较小，阈值放宽（中文细分项目 star 普遍 <300）
    "mobile-ai/claw": 20,     # "claw 生态"还在萌芽期（MobileClaw star 仅个位数），进一步下探
}

# ---- ④  新鲜度过滤（可选）-----------------------------------------------
#
# 只包含在此日期之后创建的仓库，None 表示不限制
# 例："2024-01-01"  → 只看 2024 年之后新生的项目
CREATED_AFTER = "2024-01-01"

# ---- ⑤  README 抓取设置 -------------------------------------------------

# 是否抓取 README（评分用；跳过会更快但文档/AI相关维度信号会变弱）
FETCH_README = True

# README 最大截断长度（字符数），超出部分丢弃；8000 ≈ 2000 中文字
README_MAX_LENGTH = 8000

# ═══════════════════════════════════════════════════════════════════════════
#  🔑  关键词配置（每个类别用什么词去 GitHub 搜）
# ═══════════════════════════════════════════════════════════════════════════
#
# 关键词选择原则：
#   - 重点类别（local-ai / ai-coding / ai-workflow / mobile-ai）对标
#     openclaw / Hermes Agent / Andclaw：本地优先、桌面/CLI/手机 Agent
#   - 每个类别最多 3 个关键词（GitHub Search API 最多允许 5 个运算符）
#   - ⚠️ 中英分轮搜：国内项目 description/README 常为中文，纯英文词会漏掉
#     → 新格式 {"en": [...], "zh": [...]}：英文组和中文组**独立跑一次**再合并
#     → 为什么不混在一起：混查时 star 排序会被超高星英文项目占满前几页，
#       中文项目被淹没（亲测 Andclaw/CountBot 等均因此被漏）
#     → 中文词选名词短语（"本地大模型"），避免动词句（"使用本地大模型"）
#   - 通用类别（llm / agent / rag / ...）仍为纯 list（旧格式，向后兼容）
# ═══════════════════════════════════════════════════════════════════════════

CATEGORY_KEYWORDS = {
    # ---------- 本地 AI 工作流聚焦类别（中英分轮查询）----------
    "local-ai":    {
        "en": ["local LLM", "desktop AI", "offline AI"],
        "zh": ["本地大模型", "本地部署 LLM", "离线大模型"],
    },
    "ai-coding":   {
        "en": ["coding agent", "AI coding assistant", "AI pair programmer"],
        "zh": ["智能编程", "AI 编程助手", "国产 Coding"],
    },
    "ai-workflow": {
        "en": ["MCP server", "computer use agent", "desktop automation"],
        "zh": ["MCP 服务器", "智能体工作流", "自动化 Agent"],
    },
    "mobile-ai":   {
        "en": [
            "mobile agent",
            "phone agent",
            "android AI",
            "iOS AI agent",
            "accessibility automation",
            "AutoGLM mobile",
        ],
        "zh": [
            "安卓手机",
            "手机 AI 助手",
            "手机智能体",
            "手机操控",
            "无障碍自动化",
            "端侧大模型",
        ],
        # "claw 生态"专查：openclaw / Andclaw / MobileClaw / NemoClaw 等带 claw
        # 后缀的本地 Agent 命名体系正在形成，单独一轮避免被大词淹没；
        # 阈值由 MIN_STARS["mobile-ai/claw"] 单独下探到 50。
        "claw": [
            "MobileClaw",
            "AndroidClaw",
            "mobile claw",
            "openclaw",
            "Andclaw",
            "NemoClaw",
        ],
    },

    # ---------- 通用 AI 类别（保持旧格式 list）----------
    "llm":        ["LLM framework", "LLM SDK", "large language model"],
    "agent":      ["agent framework", "agentic", "multi-agent"],
    "rag":        ["RAG framework", "retrieval-augmented", "vector database"],
    "multimodal": ["multimodal framework", "vision-language", "diffusion model"],
    "training":   ["training framework", "distributed training", "RLHF"],
    "inference":  ["inference engine", "model serving", "LLM gateway"],
}


def get_keyword_groups(category):
    """把 CATEGORY_KEYWORDS 的 value 统一为 [(lang, [keywords]), ...] 格式。

    - dict 格式（{"en":[...], "zh":[...], "claw":[...], ...}）→ 分多组返回
      顺序按优先级：先 en / zh（主力轮），再其它自定义轮（如 "claw" 生态轮），
      保证在 star 排序合并去重时，主力英文结果先占位。
    - list 格式（旧，纯英文）→ 单组返回
    """
    cfg = CATEGORY_KEYWORDS.get(category)
    if cfg is None:
        return []
    if isinstance(cfg, dict):
        # 优先处理 en / zh，再处理其它自定义键（保持插入顺序）
        preferred = ["en", "zh"]
        ordered_keys = [k for k in preferred if k in cfg] + \
                       [k for k in cfg.keys() if k not in preferred]
        groups = []
        for lang in ordered_keys:
            kws = cfg.get(lang) or []
            if kws:
                groups.append((lang, kws))
        return groups
    # list 兼容
    return [("en", cfg)]


def min_stars_for(category, lang=None):
    """按"类别/语言组"取 Star 阈值。

    查找顺序：
      1. f"{category}/{lang}" 精确匹配（最细粒度，如 "mobile-ai/claw"）
      2. category 整类匹配（如 "mobile-ai"）
      3. "default" 兜底
    """
    if lang:
        key = f"{category}/{lang}"
        if key in MIN_STARS:
            return MIN_STARS[key]
    return MIN_STARS.get(category, MIN_STARS.get("default", 100))


def make_github_request(url, token=None):
    """向 GitHub API 发送请求，支持可选的身份认证。"""
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "AI-Scout-Skill/1.0",
    }
    if token:
        headers["Authorization"] = f"token {token}"

    req = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            remaining = response.headers.get("X-RateLimit-Remaining", "unknown")
            reset_time = response.headers.get("X-RateLimit-Reset", "unknown")

            if remaining != "unknown" and int(remaining) < 5:
                reset_dt = datetime.fromtimestamp(int(reset_time))
                print(
                    f"⚠️  GitHub API 速率限制即将用尽，重置时间：{reset_dt.strftime('%H:%M:%S')}",
                    file=sys.stderr,
                )

            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 403:
            print(
                "❌ GitHub API 速率限制已超出，请通过 --token 提供令牌以提高上限。",
                file=sys.stderr,
            )
        elif e.code == 422:
            print(f"❌ GitHub API 验证错误：{e.read().decode()}", file=sys.stderr)
        else:
            print(f"❌ GitHub API 错误 {e.code}：{e.reason}", file=sys.stderr)
        return None
    except urllib.error.URLError as e:
        print(f"❌ 网络错误：{e.reason}", file=sys.stderr)
        return None


def build_search_query(category, custom_query=None, min_stars=100, created_after=None,
                       keywords=None):
    """构建 GitHub 搜索查询字符串。

    注意事项：
    - GitHub Search API 不需要用括号分组，OR 会自然工作
    - 带连字符的精确短语（如 "self-hosted"）匹配率极低，应避免
    - 最多允许 5 个 AND/OR/NOT 运算符，超过会返回 422
    - 引号内的空格在 URL 中也必须用 + 编码，否则返回 0

    参数：
    - keywords: 若显式传入，直接使用（用于中英分轮查询）；否则按 category 从
      CATEGORY_KEYWORDS 里取"英文组"作为默认（保持旧行为兼容单次调用）。
    """
    if custom_query:
        query_parts = [custom_query]
    elif category == "all":
        # 默认聚焦"把大模型带到本地"的方向（对标 openclaw / Hermes Agent）
        query_parts = ['"local LLM" OR "AI coding assistant" OR "agent framework"']
    else:
        if keywords is None:
            # 未显式传 keywords：从 category 取第一组（通常是英文）
            groups = get_keyword_groups(category)
            if not groups:
                print(f"❌ 未知类别：{category}", file=sys.stderr)
                sys.exit(1)
            keywords = groups[0][1]
        if not keywords:
            print(f"❌ 类别 {category} 的关键词为空", file=sys.stderr)
            sys.exit(1)
        # 取前 3 个关键词用 OR 连接，不加括号
        top_keywords = keywords[:3]
        query_parts = [" OR ".join(f'"{kw}"' for kw in top_keywords)]

    # 添加过滤条件
    if min_stars > 0:
        query_parts.append(f"stars:>={min_stars}")

    if created_after:
        query_parts.append(f"created:>={created_after}")

    # 不再添加 NOT 排除词：
    # - OR 已占用 2 个运算符，再加 NOT 容易触发 5 运算符上限
    # - 低质量项目（awesome-list / tutorial / course 等）在评分阶段
    #   通过"实用性/AI 相关性"等维度的关键词命中自然被压低排名

    return " ".join(query_parts)


def fetch_readme(owner, repo, token=None):
    """获取仓库的 README 内容。"""
    url = f"https://api.github.com/repos/{owner}/{repo}/readme"
    data = make_github_request(url, token)

    if data and "content" in data:
        try:
            content = base64.b64decode(data["content"]).decode("utf-8", errors="replace")
            # 截断过长的 README 以节省上下文空间（长度由 CONFIG.README_MAX_LENGTH 控制）
            if len(content) > README_MAX_LENGTH:
                content = (
                    content[:README_MAX_LENGTH]
                    + f"\n\n... [README 已在 {README_MAX_LENGTH} 字符处截断] ..."
                )
            return content
        except Exception:
            return None
    return None


def search_repositories(query, sort="stars", max_results=30, token=None):
    """搜索 GitHub 仓库并返回结果。"""
    results = []
    per_page = min(max_results, 100)  # GitHub 每页最多 100 条
    pages_needed = (max_results + per_page - 1) // per_page

    for page in range(1, pages_needed + 1):
        # GitHub 搜索 API 要求用 + 替换所有空格（包括引号内的短语空格）
        # 注意：如果引号内的空格保留为空格或被编码为 %20，GitHub 会返回 0 结果
        plus_query = query.replace(' ', '+')
        # 对剩余特殊字符进行 URL 编码，但保留 + 和引号
        encoded_query = urllib.parse.quote(plus_query, safe='+"')
        url = (
            f"https://api.github.com/search/repositories"
            f"?q={encoded_query}&sort={sort}&order=desc&per_page={per_page}&page={page}"
        )

        print(f"🔍 正在搜索第 {page} 页...", file=sys.stderr)
        data = make_github_request(url, token)

        if not data or "items" not in data:
            break

        total_count = data.get("total_count", 0)
        print(f"   共找到 {total_count} 个匹配的仓库", file=sys.stderr)

        for item in data["items"]:
            if len(results) >= max_results:
                break

            results.append(
                {
                    "full_name": item["full_name"],
                    "name": item["name"],
                    "owner": item["owner"]["login"],
                    "url": item["html_url"],
                    "description": item.get("description", ""),
                    "stars": item.get("stargazers_count", 0),
                    "forks": item.get("forks_count", 0),
                    "watchers": item.get("watchers_count", 0),
                    "open_issues": item.get("open_issues_count", 0),
                    "language": item.get("language", ""),
                    "topics": item.get("topics", []),
                    "license": (
                        item.get("license", {}).get("spdx_id", "None")
                        if item.get("license")
                        else "None"
                    ),
                    "created_at": item.get("created_at", ""),
                    "updated_at": item.get("updated_at", ""),
                    "pushed_at": item.get("pushed_at", ""),
                    "size": item.get("size", 0),
                    "default_branch": item.get("default_branch", "main"),
                }
            )

        if len(results) >= max_results:
            break

        # 请求间隔，避免触发速率限制
        if page < pages_needed:
            time.sleep(1)

    return results


def enrich_with_readme(results, token=None):
    """为每个仓库获取 README 内容。"""
    enriched = []
    total = len(results)

    for i, repo in enumerate(results):
        print(
            f"📖 正在获取 README（{i+1}/{total}）：{repo['full_name']}",
            file=sys.stderr,
        )
        readme = fetch_readme(repo["owner"], repo["name"], token)
        repo["readme_content"] = readme or ""
        enriched.append(repo)

        # 请求间隔
        if i < total - 1:
            time.sleep(0.5)

    return enriched


def run_single_category(category, args, token):
    """跑单个类别：搜索 → 抓 README → 写 JSON。返回产出文件路径。

    支持中英分轮：若类别在 CATEGORY_KEYWORDS 里配成 {"en":..., "zh":...}，
    会分别跑一次 API（各取 max_results 条）再按 full_name 去重，防止中文项目
    在 star 排序中被超高星英文项目挤出前页。

    star 阈值按"类别/语言组"粒度独立查找（见 min_stars_for），允许给
    "mobile-ai/claw" 这种小众轮次配置更低阈值。
    """
    # 命令行 --min-stars 优先级最高，会覆盖所有语言组
    cli_min_stars = args.min_stars
    max_results = args.max_results if args.max_results is not None else PER_CATEGORY_LIMIT
    created_after = args.created_after if args.created_after is not None else CREATED_AFTER

    # 决定要跑几轮查询：自定义 query / all 类别 → 1 轮；否则按语言组分轮
    if args.query or category == "all":
        query_groups = [("single", None)]  # 占位，kws=None 让 build_search_query 走 custom/all 分支
    else:
        query_groups = get_keyword_groups(category)
        if not query_groups:
            print(f"❌ 类别 {category} 无可用关键词组", file=sys.stderr)
            return None

    # 分轮搜索，按 full_name 去重合并
    merged_by_name = {}
    executed_queries = []
    for lang, kws in query_groups:
        # 每轮按语言组独立取阈值（命令行 --min-stars 覆盖一切）
        min_stars = cli_min_stars if cli_min_stars is not None else min_stars_for(category, lang)
        query = build_search_query(
            category, args.query, min_stars, created_after, keywords=kws
        )
        label = f"[{category}/{lang}]"
        print(f"\n🔎 {label} 搜索查询（star≥{min_stars}）：{query}", file=sys.stderr)
        executed_queries.append({"lang": lang, "query": query, "min_stars": min_stars})

        results = search_repositories(query, args.sort, max_results, token)
        print(f"✅ {label} 本轮找到 {len(results)} 个仓库", file=sys.stderr)

        for r in results:
            fn = r.get("full_name")
            if fn and fn not in merged_by_name:
                r["_matched_lang"] = lang
                merged_by_name[fn] = r

    results = list(merged_by_name.values())
    print(f"\n🧩 [{category}] 去重后共 {len(results)} 个唯一仓库", file=sys.stderr)

    if not results:
        return None

    # README 抓取：命令行 --skip-readme 优先级高于 CONFIG.FETCH_README
    fetch_readme_flag = FETCH_README and not args.skip_readme
    if fetch_readme_flag:
        results = enrich_with_readme(results, token)
    else:
        print("⏭️  已跳过 README 获取", file=sys.stderr)

    # 标记来源类别，便于后续合并去重
    for r in results:
        r["_source_category"] = category

    output_data = {
        "metadata": {
            "queries": executed_queries,
            "category": category,
            "sort": args.sort,
            "total_results": len(results),
            "searched_at": datetime.utcnow().isoformat() + "Z",
            "created_after": created_after,
        },
        "repositories": results,
    }

    # 输出路径：命令行指定 > 默认 output/search_{category}.json
    if args.output:
        output_path = args.output
    else:
        output_dir = Path(__file__).parent.parent / "output"
        output_dir.mkdir(exist_ok=True)
        output_path = str(output_dir / f"search_{category}.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)

    print(f"📄 [{category}] 已保存：{output_path}", file=sys.stderr)
    return output_path


def run_batch(args, token):
    """批量模式：依次跑 ENABLED_CATEGORIES 中所有类别，并自动合并去重。"""
    print(f"🚀 批量模式：启用类别 = {ENABLED_CATEGORIES}", file=sys.stderr)
    print(f"   每类目标 {PER_CATEGORY_LIMIT} 个\n", file=sys.stderr)

    produced = []
    for cat in ENABLED_CATEGORIES:
        # 批量模式下忽略命令行的 --output 和 --category，每类走默认路径
        args.output = None
        p = run_single_category(cat, args, token)
        if p:
            produced.append(p)

    # 合并去重
    output_dir = Path(__file__).parent.parent / "output"
    merged, seen = [], set()
    for p in produced:
        for r in json.loads(Path(p).read_text())["repositories"]:
            full = r.get("full_name")
            if full in seen:
                continue
            seen.add(full)
            merged.append(r)

    merged_path = output_dir / "search_merged.json"
    merged_path.write_text(
        json.dumps(
            {
                "category": "+".join(ENABLED_CATEGORIES),
                "total": len(merged),
                "repositories": merged,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    print(f"\n🧩 合并去重完成：{len(merged)} 个唯一项目 → {merged_path}", file=sys.stderr)
    print(f"💡 下一步：python3 scripts/score_projects.py --input output/search_merged.json --top 20", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description="搜索 GitHub 上与 AI 相关的仓库（默认值从文件顶部 CONFIG 读取）"
    )
    parser.add_argument(
        "--batch",
        action="store_true",
        help="批量模式：按 CONFIG.ENABLED_CATEGORIES 依次跑所有启用类别并自动合并去重",
    )
    parser.add_argument(
        "--query", type=str, default=None, help="自定义搜索查询（覆盖 --category）"
    )
    parser.add_argument(
        "--category",
        type=str,
        default=None,
        choices=list(CATEGORY_KEYWORDS.keys()) + ["all"],
        help=f"AI 子类别（默认跑 CONFIG.ENABLED_CATEGORIES 的第一项：{ENABLED_CATEGORIES[0] if ENABLED_CATEGORIES else 'all'}）",
    )
    parser.add_argument(
        "--min-stars",
        type=int,
        default=None,
        help=f"最低 Star 数（默认取 CONFIG.MIN_STARS[{{category}}]）",
    )
    parser.add_argument(
        "--max-results",
        type=int,
        default=None,
        help=f"每类返回数量（默认 CONFIG.PER_CATEGORY_LIMIT = {PER_CATEGORY_LIMIT}）",
    )
    parser.add_argument(
        "--sort",
        type=str,
        default="stars",
        choices=["stars", "updated", "forks"],
        help="排序方式（默认：stars）",
    )
    parser.add_argument(
        "--created-after",
        type=str,
        default=None,
        help=f"仅含此日期之后创建的仓库（默认 CONFIG.CREATED_AFTER = {CREATED_AFTER}）",
    )
    parser.add_argument(
        "--token",
        type=str,
        default=None,
        help="GitHub PAT（也可用 GITHUB_TOKEN 环境变量）",
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="输出文件路径（单类别时有效；批量模式固定为 output/search_{category}.json + search_merged.json）",
    )
    parser.add_argument(
        "--skip-readme",
        action="store_true",
        help="跳过获取 README 内容（比 CONFIG.FETCH_README 优先级高）",
    )

    args = parser.parse_args()
    token = args.token or os.environ.get("GITHUB_TOKEN")

    if not token:
        print("⚠️  未提供 GitHub 令牌，API 速率限制为每小时 60 次请求。", file=sys.stderr)
        print("   使用 --token 或设置 GITHUB_TOKEN 环境变量可提高到每小时 5000 次。\n", file=sys.stderr)

    # 批量模式
    if args.batch:
        if not ENABLED_CATEGORIES:
            print("❌ CONFIG.ENABLED_CATEGORIES 为空，无法批量运行", file=sys.stderr)
            sys.exit(1)
        run_batch(args, token)
        return

    # 单类别模式：没指定 --category 就用 ENABLED_CATEGORIES 第一个
    category = args.category or (ENABLED_CATEGORIES[0] if ENABLED_CATEGORIES else "all")
    output_path = run_single_category(category, args, token)

    if not output_path:
        print("未找到符合条件的仓库。", file=sys.stderr)
        sys.exit(0)

    # 单类别摘要
    data = json.loads(Path(output_path).read_text())
    results = data["repositories"]
    print("\n--- 搜索摘要 ---")
    print(f"类别：{category}")
    print(f"找到数量：{len(results)}")
    print("Star 数前 5 名：")
    for repo in sorted(results, key=lambda r: r["stars"], reverse=True)[:5]:
        desc = (repo.get("description") or "")[:80]
        print(f"  ⭐ {repo['stars']:>6}  {repo['full_name']}：{desc}")


if __name__ == "__main__":
    main()
