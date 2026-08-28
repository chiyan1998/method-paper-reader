#!/usr/bin/env python3
"""fetch_proof_subskill.py — 调用外部 proof skill 的 wrapper（决策 4 C 方案）。

method-paper-reader 独有脚本：当内嵌子流（proof_explainer.md prompt）对某个 Theorem
的自评置信度 < 0.6 时，调用此 wrapper 走外部 skill 链：formula-derivation / proof-checker
等。

**当前状态（v0.1 stub）**：

- 已定义接口契约
- 未实现真实外部调用
- 实现阶段需要：
  1. clone GitHub 借鉴资源到 `references/borrowed/`（用户已授权）：
     - brycewang-stanford/Awesome-Journal-Skills（含 ectheory-identification-strategy, ecta-theory-model）
     - tsrobinson/10EconometricTheorems
     - paulgp/applied-methods-phd
  2. 根据这些资源的 prompt 结构，提取"政治学方法论证明讲解"模板
  3. 实现真实的调用接口（命令行调用 / API 调用 / 库引用）
  4. 处理 fallback 链（formula-derivation → proof-checker → internal best-effort）

**接口契约**（决策 6.4）：

```python
def explain_proof(
    theorem: str,
    proof_text: str,
    target_audience: str = "政治学入门者",
    length_hint: int = 1500,  # 2000 字硬上限
    fallback_chain: list = ["formula-derivation", "proof-checker"]
) -> dict:
    # 返回: one block of proof_appendix.blocks(字段同 schemas/reading-note.schema.json 的 blocks items)
    ...
```

仅使用 Python 3 标准库；实际外部 skill 调用待实现。
"""

import json
import sys
from pathlib import Path


# 内嵌子流已能产出的内容（best-effort fallback）
def _internal_explain(theorem: str, proof_text: str, length_hint: int) -> dict:
    """最后一道 fallback：内嵌 LLM 调用（由上层 Agent 注入）。"""
    return {
        "label": _extract_label(theorem),
        "type": "Theorem",
        "anchor": "internal",
        "original_page": None,
        "statement": theorem,
        "original_latex": "",
        "explanation": "[internal best-effort] LLM 内嵌子流输出已尽力，建议查阅原文。",
        "key_steps": [],
        "intuition": "",
        "source_skill": "internal",
        "confidence": 0.4,
    }


def _extract_label(theorem: str) -> str:
    """从 theorem 文本中提取标签（Theorem 1 / Proposition 2 等）。"""
    for keyword in ("Theorem", "Proposition", "Lemma", "Remark", "Corollary"):
        if keyword in theorem:
            return theorem.split(keyword, 1)[1].split("\n", 1)[0].strip().rstrip(":").rstrip(".")
    return "Unknown"


def explain_proof(
    theorem: str,
    proof_text: str,
    target_audience: str = "政治学入门者",
    length_hint: int = 1500,
    fallback_chain: list = None,
) -> dict:
    """决策 4 C 方案主入口：调用外部 proof skill。

    **v0.1 stub**：未实现真实外部调用。fallback 到 internal best-effort。
    """
    if fallback_chain is None:
        fallback_chain = ["formula-derivation", "proof-checker"]

    # 1. 尝试第一个 skill（未实现 → 直接跳过）
    # 2. 尝试第二个 skill
    # ...
    # N. 最后 fallback 到 internal
    for skill_name in fallback_chain:
        try:
            # TODO: 实现真实调用
            # result = _call_external_skill(skill_name, theorem, proof_text, length_hint)
            # if result is not None:
            #     return result
            pass
        except Exception as e:
            print(f"[WARN] 外部 skill {skill_name} 调用失败: {e}", file=sys.stderr)
            continue

    # 最后 fallback
    return _internal_explain(theorem, proof_text, length_hint)


def main(argv=None):
    """CLI 入口：从 stdin 读 JSON，输出 JSON。

    用法：
        echo '{"theorem": "Theorem 1 ...", "proof_text": "..."}' | python3 fetch_proof_subskill.py
    """
    if argv is None:
        argv = sys.argv[1:]

    if len(argv) > 0 and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0

    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError as e:
        print(f"错误: stdin 不是合法 JSON: {e}", file=sys.stderr)
        return 1

    result = explain_proof(
        theorem=payload.get("theorem", ""),
        proof_text=payload.get("proof_text", ""),
        target_audience=payload.get("target_audience", "政治学入门者"),
        length_hint=payload.get("length_hint", 1500),
        fallback_chain=payload.get("fallback_chain"),
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
