#!/usr/bin/env python3
"""run_replication.py — 跑仿真 + illustration 复现（method-paper-reader，决策 10 + 11）。

method-paper-reader 独有脚本。对作者复现包里的 simulation 与 illustration 代码做实际运行，
生成 results.jsonl + 元信息。

**当前状态（v0.1）**：

- 提供仿真与 illustration 的"建议执行计划"——按 priority 排序、按 mode 过滤
- 自动检测 LLM API / HPC 关键词 → 标记 skipped
- 记录：环境（语言、版本、随机种子）、单条 simulation/illustration 的运行结果
- 不实际执行仿真代码（执行由上层 Agent 用 venv/conda 启动）；本脚本生成"运行清单 + 预期结果"

**CLI 用法**：

    python3 run_replication.py plan <复现包目录> --scan <scan.json> --mode {full,partial,docs-only,skip} [--out plan.json]

v0.1 不实际执行代码；record / report 未实现，执行与结果记录由上层 Agent 完成。

仅使用 Python 3 标准库。
"""

import argparse
import json
import re
import sys
from pathlib import Path

# 与 scan_replication.py 共享的关键词（决策 11）
UNREPLICABLE_PATTERNS = [
    r"\b(OpenAI|ChatGPT|GPT-4|Claude|Gemini|LLaMA|DeepSeek|Gemma|Mistral)\b",
    r"\b(API[ _-]?key|API[ _-]?call|api[ _-]?endpoint)\b",
    r"\b(langchain|litellm|openai[._-]?python|anthropic[._-]?python)\b",
    r"\b(high[ _-]?performance[ _-]?computing|HPC|cluster|slurm)\b",
    r"\b(AWS|GCP|Azure|nebius[._-]?studio)\b",
]


def detect_unreplicable_in_file(path: Path) -> list:
    """检测单个脚本文件是否含 LLM API / HPC 等不可本地复现的依赖。"""
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    found = []
    for pat in UNREPLICABLE_PATTERNS:
        if re.search(pat, content, re.IGNORECASE):
            found.append(pat)
    return found


def build_run_plan(package_root: Path, scan_result: dict, mode: str) -> dict:
    """根据 scan_replication.py 的输出，构建运行计划。"""
    plan = {
        "package_root": str(package_root),
        "mode": mode,
        "simulations": [],
        "illustrations": [],
        "warnings": [],
    }

    # 1. simulation：从 master_candidates 推断
    for script in scan_result.get("master_candidates", []):
        script_path = package_root / script
        if not script_path.exists():
            continue
        unreplicable = detect_unreplicable_in_file(script_path)
        status = "skipped" if unreplicable and mode != "full" else "queued"
        plan["simulations"].append({
            "target": script,
            "script": script,
            "status": status,
            "skip_reason": "检测到 LLM API / HPC 等不可复现依赖" if unreplicable else None,
        })

    # 2. illustration：从 scripts 里挑出非 master 的部分
    by_cat = scan_result.get("by_category", {})
    all_scripts = []
    for cat in ("r", "python", "stata", "julia", "matlab"):
        for f in by_cat.get(cat, []):
            all_scripts.append(f["path"])
    non_master = [s for s in all_scripts if s not in scan_result.get("master_candidates", [])]

    for i, script in enumerate(non_master):
        script_path = package_root / script
        if not script_path.exists():
            continue
        unreplicable = detect_unreplicable_in_file(script_path)
        # 多 illustration 时：主应用 primary, 次要 secondary
        priority = "primary" if i == 0 else "secondary"
        status = "skipped" if unreplicable and mode != "full" else "queued"
        plan["illustrations"].append({
            "name": Path(script).stem,
            "priority": priority,
            "script": script,
            "status": status,
            "skip_reason": "检测到 LLM API / HPC 等不可复现依赖" if unreplicable else None,
        })

    if mode == "docs-only":
        plan["simulations"] = []
        plan["illustrations"] = []
        plan["warnings"].append("mode = docs-only：跳过所有 simulation/illustration")
    elif mode == "skip":
        plan["simulations"] = []
        plan["illustrations"] = []
        plan["warnings"].append("mode = skip：用户主动跳过")
    elif mode == "partial":
        plan["warnings"].append(
            "mode = partial：自动跳过含 LLM API / HPC 依赖的脚本"
        )

    return plan


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="方法论论文复现运行计划生成器(决策 10 + 11)"
    )
    subparsers = parser.add_subparsers(dest="command", help="子命令")

    p_plan = subparsers.add_parser("plan", help="根据 scan 结果生成运行计划")
    p_plan.add_argument("package_root", help="复现包根目录")
    p_plan.add_argument("--scan", required=True, help="scan_replication.py 的输出 JSON 路径")
    p_plan.add_argument("--mode", default="full", choices=["full", "partial", "docs-only", "skip"])
    p_plan.add_argument("--out", help="输出 plan JSON 路径(缺省打印到 stdout)")

    args = parser.parse_args(argv)

    if args.command == "plan":
        scan_result = json.loads(Path(args.scan).read_text(encoding="utf-8"))
        plan = build_run_plan(Path(args.package_root), scan_result, args.mode)
        text = json.dumps(plan, ensure_ascii=False, indent=2) + "\n"
        if args.out:
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(text, encoding="utf-8")
            print(f"已生成: {args.out}")
        else:
            print(text, end="")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
