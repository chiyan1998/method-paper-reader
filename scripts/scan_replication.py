#!/usr/bin/env python3
"""scan_replication.py — 扫描复现包目录,输出结构化清单(JSON) + 可复现性评估(method-paper-reader)。

method-paper-reader 版本：基于 quant-paper-reader/scripts/scan_replication.py
扩展，新增 assess_replicability() 函数（决策 11），用于判断复现包的
"可复现程度"模式：full / partial / docs-only / skip。

用法:
    python3 scan_replication.py <复现包目录> [--out 输出.json]
    python3 scan_replication.py assess <复现包目录> [--out 评估.json]
    python3 scan_replication.py both <复现包目录> [--out 合并.json]

输出内容:
    scan 模式:
        - 按语言/类型分类的文件清单(Stata、R、Python、数据、文档、其他),含相对路径与大小;
        - 候选主控脚本(master/main/run_all/00_ 开头等);
        - README 摘要(前 2000 字符);
        - 推测的运行顺序线索(按文件名数字前缀排序的主控/流水线脚本)。
    assess 模式（决策 11）:
        - 复用 scan 结果,新增 {mode, missing, blockers, suggest_actions};
        - mode ∈ {full, partial, docs-only, skip};
        - 识别外部依赖(LLM API / 云算 / 商业软件 / 巨型数据);
        - 检查包大小,超大包触发 partial 模式建议。
    both 模式:
        - 同时输出 scan + assess,合并为单个 JSON。

仅使用 Python 3 标准库;只读扫描,不修改复现包。
"""

import argparse
import json
import re
import sys
from pathlib import Path

CATEGORIES = {
    "stata": {".do", ".ado"},
    "r": {".r", ".rmd", ".rscript"},
    "python": {".py", ".ipynb"},
    "julia": {".jl"},
    "matlab": {".m"},
    "data": {".dta", ".csv", ".tsv", ".parquet", ".rda", ".rdata", ".rds",
             ".sav", ".xlsx", ".xls", ".feather", ".json", ".db", ".sqlite"},
    "docs": {".md", ".txt", ".pdf", ".tex", ".html", ".docx"},
}

IGNORE_DIRS = {".git", "__pycache__", ".ipynb_checkpoints", "node_modules", ".venv", "venv"}

MASTER_HINTS = ("master", "main", "run_all", "runall", "00_", "0_", "makefile")
README_NAMES = ("readme", "read_me", "读我")
README_EXCERPT_CHARS = 2000

# ---------------------------------------------------------------- 复现包可复现性评估常量(决策 11)

# 触发 partial 模式的阈值
HUGE_PACKAGE_BYTES = 500 * 1024 * 1024  # 500 MB
LARGE_PACKAGE_BYTES = 100 * 1024 * 1024  # 100 MB

# 不可本地复现的关键词(出现在 README/脚本中即触发 partial)
UNREPLICABLE_PATTERNS = [
    r"\b(OpenAI|ChatGPT|GPT-4|Claude|Gemini|LLaMA|DeepSeek|Gemma|Mistral)\b",
    r"\b(API[ _-]?key|API[ _-]?call|api[ _-]?endpoint)\b",
    r"\b(langchain|litellm|openai[._-]?python|anthropic[._-]?python|google[._-]?generativeai)\b",
    r"\b(high[ _-]?performance[ _-]?computing|HPC|cluster|slurm)\b",
    r"\b(AWS|GCP|Azure|nebius[._-]?studio)\b",
    r"\b(commercial[ _-]?software|matlab[ _-]?license|stata[ _-]?license)\b",
    r"\b(requires[ _-]?internet|requires[ _-]?cloud)\b",
]


def classify(path):
    ext = path.suffix.lower()
    for cat, exts in CATEGORIES.items():
        if ext in exts:
            return cat
    return "other"


def scan(root):
    root = Path(root).resolve()
    files = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        if any(part in IGNORE_DIRS or part.startswith(".") for part in p.relative_to(root).parts):
            continue
        files.append(p)

    by_category = {cat: [] for cat in list(CATEGORIES) + ["other"]}
    readmes = []
    total_bytes = 0
    for p in files:
        rel = str(p.relative_to(root))
        cat = classify(p)
        size = p.stat().st_size
        total_bytes += size
        by_category[cat].append({"path": rel, "bytes": size})
        if p.stem.lower() in README_NAMES:
            readmes.append(p)

    scripts = [f["path"] for cat in ("stata", "r", "python", "julia", "matlab")
               for f in by_category[cat]]
    master_candidates = [
        s for s in scripts
        if Path(s).name.lower().startswith(MASTER_HINTS) or Path(s).name.lower() in MASTER_HINTS
    ]
    numbered = sorted(
        (s for s in scripts if Path(s).name[:2].rstrip("_").isdigit()),
        key=lambda s: Path(s).name.lower(),
    )

    readme_excerpt = ""
    if readmes:
        try:
            readme_excerpt = readmes[0].read_text(encoding="utf-8", errors="replace")[:README_EXCERPT_CHARS]
        except OSError:
            pass

    # 拼接"全文档"用于不可复现性关键词扫描
    all_text = readme_excerpt
    for cat in ("r", "python", "stata", "julia", "matlab"):
        for f in by_category[cat][:10]:  # 只读前 10 个脚本,避免过大
            try:
                content = Path(root, f["path"]).read_text(encoding="utf-8", errors="replace")[:5000]
                all_text += "\n" + content
            except OSError:
                pass

    return {
        "root": str(root),
        "total_files": len(files),
        "total_bytes": total_bytes,
        "by_category": {k: v for k, v in by_category.items() if v},
        "languages_detected": [c for c in ("stata", "r", "python", "julia", "matlab")
                               if by_category[c]],
        "master_candidates": master_candidates,
        "run_order_hints": numbered,
        "readme": str(readmes[0].relative_to(root)) if readmes else None,
        "readme_excerpt": readme_excerpt,
        "all_text_for_assessment": all_text,
    }


def assess_replicability(scan_result: dict) -> dict:
    """评估复现包的"可复现程度"(决策 11)。

    输出字段:
        mode:           "full" | "partial" | "docs-only" | "skip"
        missing:        缺失项列表
        blockers:       阻断全复现的因素列表
        suggest_actions: 建议动作列表(给 Agent 与用户看的)
    """
    missing = []
    blockers = []
    suggestions = []

    # 1. README/codebook 检查
    if not scan_result.get("readme"):
        missing.append("无 README 或说明文档")
        suggestions.append("尝试自行检索作者主页或开放数据仓库")

    # 2. 脚本/数据完整性
    has_code = bool(scan_result.get("languages_detected"))
    has_data = bool(scan_result.get("by_category", {}).get("data"))
    if not has_code and not has_data:
        return {
            "mode": "docs-only",
            "missing": missing + ["无代码 + 无数据"],
            "blockers": ["无任何可执行复现资源"],
            "suggest_actions": suggestions + ["仅生成复现包概览,跳过仿真/illustration"],
        }

    if has_code and not has_data:
        missing.append("无原始数据(仅代码)")
        suggestions.append("尝试在线检索原始数据(作者主页 / Harvard Dataverse / openICPSR)")

    if has_data and not has_code:
        missing.append("无运行代码(仅数据)")
        suggestions.append("复现报告将只做数据描述统计,无法复现原结果")

    # 3. 巨型包检测
    total_bytes = scan_result.get("total_bytes", 0)
    if total_bytes > HUGE_PACKAGE_BYTES:
        blockers.append(f"包过大 ({total_bytes / 1024 / 1024:.0f} MB > 500 MB),本地下载/存储不现实")
        suggestions.append("考虑只下载 README + 关键脚本(选择性下载)")
        mode = "partial"
    elif total_bytes > LARGE_PACKAGE_BYTES:
        suggestions.append(f"包较大 ({total_bytes / 1024 / 1024:.0f} MB),建议检查磁盘空间")
        mode = "partial" if not has_code else "full"
    else:
        mode = "full"

    # 4. 不可复现性关键词扫描
    all_text = scan_result.get("all_text_for_assessment", "").lower()
    found_unreplicable = []
    for pat in UNREPLICABLE_PATTERNS:
        if re.search(pat, all_text, re.IGNORECASE):
            found_unreplicable.append(pat)
    if found_unreplicable:
        blockers.append(
            f"检测到外部不可复现依赖(LLM API / 云算 / 商业软件等): {len(found_unreplicable)} 类"
        )
        suggestions.append(
            "复现报告将标 partial mode,LLM API / 云算相关部分自动 skipped"
        )
        mode = "partial"

    # 5. 决定最终 mode
    if blockers and mode == "full":
        mode = "partial"
    if not has_code and not has_data:
        mode = "docs-only"

    return {
        "mode": mode,
        "missing": missing,
        "blockers": blockers,
        "suggest_actions": suggestions,
        "size_mb": round(total_bytes / 1024 / 1024, 1),
        "has_code": has_code,
        "has_data": has_data,
        "unreplicable_patterns_found": len(found_unreplicable),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="扫描复现包目录,输出结构化清单 + 可复现性评估"
    )
    subparsers = parser.add_subparsers(dest="command", help="子命令")

    # scan 子命令
    p_scan = subparsers.add_parser("scan", help="仅扫描")
    p_scan.add_argument("directory", help="复现包根目录")
    p_scan.add_argument("--out", help="输出 JSON 路径(缺省打印到 stdout)")

    # assess 子命令
    p_assess = subparsers.add_parser("assess", help="仅评估可复现性")
    p_assess.add_argument("directory", help="复现包根目录")
    p_assess.add_argument("--out", help="输出 JSON 路径(缺省打印到 stdout)")

    # both 子命令
    p_both = subparsers.add_parser("both", help="扫描 + 评估")
    p_both.add_argument("directory", help="复现包根目录")
    p_both.add_argument("--out", help="输出 JSON 路径(缺省打印到 stdout)")

    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 1

    if not Path(args.directory).is_dir():
        print(f"错误:目录不存在: {args.directory}", file=sys.stderr)
        return 2

    if args.command == "scan":
        result = scan(args.directory)
        text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    elif args.command == "assess":
        scan_result = scan(args.directory)
        result = assess_replicability(scan_result)
        text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    else:  # both
        scan_result = scan(args.directory)
        assess_result = assess_replicability(scan_result)
        result = {"scan": scan_result, "assess": assess_result}
        text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"

    if hasattr(args, "out") and args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"已生成: {out}")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
