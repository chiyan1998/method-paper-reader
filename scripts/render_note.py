#!/usr/bin/env python3
"""render_note.py — 将结构化 JSON 校验并渲染为 Obsidian Markdown。

用法:
    python3 render_note.py <input.json> --template <模板路径> --schema <Schema路径> --out <输出.md>

仅使用 Python 3 标准库。模板语法(渲染契约见 assets/templates/):
    {{field}}              单值替换(点路径如 abstract.en)
    {{#list}}...{{/list}}  数组循环 / 对象或标量的存在性块
    {{#figures@结果}}...{{/figures@结果}}  过滤循环:仅迭代 section 字段等于过滤值的元素
    {{#?list}}...{{/list}}   存在性块:数组非空则渲染一次(不迭代),用于可选小节的标题外壳
    {{^list}}...{{/list}}    反向存在性块:数组为空或缺失时渲染一次(用于"无 X 步骤"提示)
    {{.}}                  循环体内数组元素本身(标量数组)
    {{index}}              循环体内 1 基序号
    {{! ... !}}            注释块,渲染时丢弃

行为约定:
    - 先用内置迷你校验器按 JSON Schema 校验,有错误则全部列出并以退出码 1 结束,不产出 MD;
    - 校验器支持本 skill Schema 用到的子集:type(含联合)、required、properties、items、
      enum、const、pattern、minItems、minimum、maximum、format: date;
    - 渲染为幂等:同一 JSON 重复渲染覆盖同一 MD;要改内容请改 JSON 后重新渲染;
      「我的阅读感受」占位区例外:若输出已存在且该区含用户手写内容,
      重新渲染时自动原样保留,不会被覆盖;
    - 渲染后做清理:行尾/单元格末尾多余的顿号与 ASCII 逗号、紧跟 CJK 字符的空括号"()"
      (不误伤 residuals() 等代码标识符)、flow 数组尾逗号、列表项与表格行之间的多余空行、
      3 个以上连续空行;同一图表被重复嵌入时自动去重(保留首次出现);
      **清理对保护区免疫**:```代码围栏(含 mermaid)、$$…$$ 块公式、行内 $…$ 在清理前
      先抽出为占位符、清理后回填,公式与图表源不会被行尾逗号等规则误伤;
    - **块引用感知的多行值注入**:变量替换的值含换行且替换点位于块引用行(`> …`)内时,
      自动给续行补齐同样的 `> ` 前缀——多行公式进 `> $$` 块、多行列表进 callout 均不断裂;
    - 校验通过后再做一致性 lint:证明附录 TOC↔blocks 锚点一致性(死锚点报错阻断)、
      keywords 结构、methods 纯度、全字段「」配对、*_mermaid 字段不得含 ``` 围栏(报错)、
      复现报告图表登记缺图源(告警);lint 报错同样以退出码 1 结束。
"""

import argparse
import json
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- 迷你 Schema 校验器

_TYPE_CHECKS = {
    "string": lambda v: isinstance(v, str),
    "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
    "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
    "boolean": lambda v: isinstance(v, bool),
    "object": lambda v: isinstance(v, dict),
    "array": lambda v: isinstance(v, list),
    "null": lambda v: v is None,
}

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def validate(instance, schema, path="$", errors=None):
    """按 JSON Schema 子集校验,把全部错误追加到 errors 并返回。"""
    if errors is None:
        errors = []
    if not isinstance(schema, dict):
        return errors

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: 应为常量 {schema['const']!r},实际 {instance!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: 取值 {instance!r} 不在枚举 {schema['enum']} 内")

    declared = schema.get("type")
    if declared is not None:
        types = declared if isinstance(declared, list) else [declared]
        if not any(_TYPE_CHECKS[t](instance) for t in types):
            errors.append(f"{path}: 类型应为 {declared},实际为 {type(instance).__name__}")
            return errors  # 类型不符则不再深入,避免级联误报

    if isinstance(instance, dict):
        for req in schema.get("required", []):
            if req not in instance:
                errors.append(f"{path}: 缺少必填字段 {req!r}")
        for key, subschema in schema.get("properties", {}).items():
            if key in instance:
                validate(instance[key], subschema, f"{path}.{key}", errors)

    if isinstance(instance, list):
        min_items = schema.get("minItems")
        if min_items is not None and len(instance) < min_items:
            errors.append(f"{path}: 数组长度 {len(instance)} 小于 minItems={min_items}")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for i, item in enumerate(instance):
                validate(item, item_schema, f"{path}[{i}]", errors)

    if isinstance(instance, str):
        pattern = schema.get("pattern")
        if pattern and not re.search(pattern, instance):
            errors.append(f"{path}: 值 {instance!r} 不匹配模式 {pattern}")
        if schema.get("format") == "date" and not _DATE_RE.match(instance):
            errors.append(f"{path}: 值 {instance!r} 不是 YYYY-MM-DD 日期")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: {instance} 小于 minimum={schema['minimum']}")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: {instance} 大于 maximum={schema['maximum']}")

    return errors


# ---------------------------------------------------------------- 模板引擎

_TAG_RE = re.compile(r"\{\{([^{}]*?)\}\}")
_MISSING = object()


def _strip_comments(template):
    """移除 {{! ... !}} 注释块(可跨行,内部可含其他占位符示例)。"""
    out, pos = [], 0
    while True:
        start = template.find("{{!", pos)
        if start == -1:
            out.append(template[pos:])
            return "".join(out)
        end = template.find("!}}", start)
        if end == -1:
            raise ValueError("存在未闭合的注释块 {{! ... !}}")
        out.append(template[pos:start])
        pos = end + 3


def _resolve(name, stack):
    """自顶向下在上下文栈中解析名字;点路径逐层下探。未找到返回 _MISSING。"""
    if name == ".":
        for ctx in reversed(stack):
            if not isinstance(ctx, dict):
                return ctx
        return _MISSING
    parts = name.split(".")
    for ctx in reversed(stack):
        if not isinstance(ctx, dict) or parts[0] not in ctx:
            continue
        value = ctx
        for part in parts:
            if not isinstance(value, dict) or part not in value:
                value = _MISSING
                break
            value = value[part]
        if value is not _MISSING:
            return value
    return _MISSING


def _is_falsy(value):
    return value is _MISSING or value is None or value == "" or value == [] or value is False


_BQ_PREFIX_RE = re.compile(r"(?:>[ \t]?)+")


def _blockquote_prefix(rendered_so_far):
    """取当前未结束行的块引用前缀(如 "> " 或 "> > ");不在块引用内返回空串。"""
    line = rendered_so_far[rendered_so_far.rfind("\n") + 1:]
    m = _BQ_PREFIX_RE.match(line)
    # 前缀必须占满到插入点才算处于块引用行(排除 "> 正文里出现 {{tag}}" 之外的行首场景)
    return m.group(0) if m else ""


def _render(template, stack):
    out, pos = [], 0
    while True:
        m = _TAG_RE.search(template, pos)
        if not m:
            out.append(template[pos:])
            return "".join(out)
        tag = m.group(1).strip()
        out.append(template[pos:m.start()])

        if tag.startswith("#"):
            name = tag[1:].strip()
            match_name = name[1:].strip() if name.startswith("?") else name
            inner, pos = _extract_section(template, m.end(), match_name)
            out.append(_render_section(name, inner, stack))
        elif tag.startswith("^"):
            name = tag[1:].strip()
            # 闭标签约定与 # 块一致:带 @filter 时闭合标签也要带(如 {{/figures@结果}})
            inner, pos = _extract_section(template, m.end(), name)
            out.append(_render_inverted(name, inner, stack))
        elif tag.startswith("/"):
            raise ValueError(f"存在没有配对的闭合标签 {{{{{tag}}}}}")
        else:
            value = _resolve(tag, stack)
            text = "" if _is_falsy(value) else str(value)
            if "\n" in text:
                prefix = _blockquote_prefix("".join(out))
                if prefix:
                    text = text.rstrip("\n").replace("\n", "\n" + prefix)
            out.append(text)
            pos = m.end()


def _extract_section(template, start, name):
    """从 start 处寻找与 {{#name}} 配对的 {{/name}},返回(内部文本, 闭合标签后的位置)。"""
    depth, scan = 1, start
    while True:
        m = _TAG_RE.search(template, scan)
        if not m:
            raise ValueError(f"节 {{{{# {name}}}}} 缺少闭合标签 {{{{/ {name}}}}}")
        tag = m.group(1).strip()
        if tag in ("#" + name, "^" + name):
            depth += 1
        elif tag == "/" + name:
            depth -= 1
            if depth == 0:
                return template[start:m.start()], m.end()
        scan = m.end()


def _render_section(name, inner, stack):
    """渲染 {{#name}}...{{/name}} 节。

    name 支持两种修饰语法:
    - figures@results 过滤循环:仅迭代数组中 section 字段等于过滤值的元素
      (用于把图表按章节归位);
    - ?name 存在性块:name 为数组时不迭代,非空即把 inner 原样渲染一次
      (用于可选数组小节的标题外壳,避免标题随元素数重复)。
    """
    existence_only = name.startswith("?")
    if existence_only:
        name = name[1:].strip()
    filter_value = None
    if "@" in name:
        name, filter_value = name.split("@", 1)
        name, filter_value = name.strip(), filter_value.strip()
    value = _resolve(name, stack)
    if _is_falsy(value):
        return ""
    if existence_only:
        return _render(inner, stack)
    if isinstance(value, list):
        parts = []
        shown = 0
        for item in value:
            if filter_value is not None:
                if not (isinstance(item, dict) and str(item.get("section")) == filter_value):
                    continue
            shown += 1
            parts.append(_render(inner, stack + [item, {"index": shown}]))
        return "".join(parts)
    # 对象或标量:压栈后渲染一次(存在性块)
    return _render(inner, stack + [value])


def _render_inverted(name, inner, stack):
    """渲染 {{^name}}...{{/name}} 反向存在性块。

    name 解析为数组时:为空(或经 @filter 过滤后为空)则把 inner 原样渲染一次,
    否则返回空串。解析为缺失/空值同样渲染一次;为非空对象或标量则返回空串。
    """
    filter_value = None
    if "@" in name:
        name, filter_value = name.split("@", 1)
        name, filter_value = name.strip(), filter_value.strip()
    value = _resolve(name, stack)
    if _is_falsy(value):
        return _render(inner, stack)
    if isinstance(value, list):
        if filter_value is not None:
            value = [i for i in value if isinstance(i, dict) and str(i.get("section")) == filter_value]
        if not value:
            return _render(inner, stack)
        return ""
    # 非空对象或标量:不渲染
    return ""


# ---------------------------------------------------------------- 渲染后清理

_PLACEHOLDER_TMPL = "\x00P{}\x00"

# 代码围栏(```…```,含 mermaid);非贪婪、按行边界收口
_FENCE_RE = re.compile(r"```[^\n]*\n[\s\S]*?\n?```")
# $$…$$ 块公式(可跨行)
_DISPLAY_MATH_RE = re.compile(r"\$\$[\s\S]*?\$\$")
# 行内 $…$:不跨行、不以空白开头、闭合 $ 后不紧跟数字(排除 "$200 涨到 $300" 这类货币误配)
_INLINE_MATH_RE = re.compile(r"\$(?!\s)(?:(?!\$)[^\n$])+?\$(?![0-9])")


def _protect(text):
    """清理前把代码围栏/块公式/行内公式抽出为占位符,返回 (新文本, 片段列表)。

    顺序:先围栏(其内容不再被公式规则触碰)、再 $$、最后行内 $。
    """
    segments = []

    def stash(m):
        segments.append(m.group(0))
        return _PLACEHOLDER_TMPL.format(len(segments) - 1)

    text = _FENCE_RE.sub(stash, text)
    text = _DISPLAY_MATH_RE.sub(stash, text)
    text = _INLINE_MATH_RE.sub(stash, text)
    return text, segments


def _restore(text, segments):
    for i, seg in enumerate(segments):
        text = text.replace(_PLACEHOLDER_TMPL.format(i), seg)
    return text


def _cleanup(text):
    text, segments = _protect(text)
    # 行尾/表格单元格末尾的多余顿号
    text = re.sub(r"、[ \t]*(?=\||\n|$)", "", text)
    # 循环拼接遗留的行尾 ASCII 逗号+空格(如 "a, b, " → "a, b")
    text = re.sub(r",[ \t]*(?=\n|$)", "", text)
    # 缺失英文术语留下的空括号:仅清理紧跟 CJK 字符的,不误伤 residuals() 等代码/标识符
    text = re.sub(r"(?<=[一-鿿])\(\)(?=[、,。\s|)]|$)", "", text)
    text = re.sub(r",[ \t]*(\])", r"\1", text)        # flow 数组尾逗号 ", ]"
    # 循环体尾换行造成的列表项/表格行之间的空行
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r"(\n- [^\n]+)\n\n(?=- )", r"\1\n", text)
        text = re.sub(r"(\n\d+\. [^\n]+)\n\n(?=\d+\. )", r"\1\n", text)
        text = re.sub(r"(\n\|[^\n]+)\n\n(?=\|)", r"\1\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)            # 压缩连续空行
    return _restore(text, segments).strip() + "\n"


# ---------------------------------------------------------------- 图表去重

_EMBED_RE = re.compile(r"^!\[\[([^\]]+)\]\][ \t]*$")
_CAPTION_RE = re.compile(r"^\*[^*\n]+\*$")


def _dedupe_figures(text):
    """同一图表目标被重复嵌入时,保留首次出现,删除重复行及其后的空行与紧邻的说明行。

    JSON 的 figures[] 与 results.blocks[].figure_file 都合法,重复登记在源头难免,
    故在渲染层统一去重。
    """
    seen = set()
    lines = text.split("\n")
    out = []
    i = 0
    while i < len(lines):
        m = _EMBED_RE.match(lines[i])
        if m:
            target = m.group(1).strip()
            if target in seen:
                i += 1
                while i < len(lines) and lines[i].strip() == "":
                    i += 1
                if i < len(lines) and _CAPTION_RE.match(lines[i].strip()):
                    i += 1
                continue
            seen.add(target)
        out.append(lines[i])
        i += 1
    return "\n".join(out)


# ---------------------------------------------------------------- 一致性 lint


def lint(data):
    """Schema 之外的一致性检查,返回 (errors, warnings)。

    errors 阻断渲染(退出码 1),warnings 打印到 stderr 供人工复核。
    """
    errors, warnings = [], []

    # 1. 证明附录:TOC 锚点必须有对应 block(死锚点报错);反向仅告警
    pa = data.get("proof_appendix")
    if isinstance(pa, dict):
        toc = pa.get("toc") or []
        blocks = pa.get("blocks") or []
        block_anchors = {b.get("anchor") for b in blocks if isinstance(b, dict)}
        toc_anchors = set()
        for i, t in enumerate(toc):
            if not isinstance(t, dict):
                continue
            anchor = t.get("anchor")
            toc_anchors.add(anchor)
            if anchor not in block_anchors:
                errors.append(f"proof_appendix.toc[{i}]: 锚点 {anchor!r} 无对应 block(死锚点)")
        for i, b in enumerate(blocks):
            if isinstance(b, dict) and b.get("anchor") not in toc_anchors:
                warnings.append(f"proof_appendix.blocks[{i}]: 锚点 {b.get('anchor')!r} 未列入 TOC 索引")

    # 2. keywords 结构:应为 {zh, en} 对象,检测「混入造成的损坏
    for i, k in enumerate(data.get("keywords") or []):
        if not isinstance(k, dict):
            errors.append(f"keywords[{i}]: 应为 {{zh, en}} 对象,实际 {type(k).__name__}")
            continue
        zh = str(k.get("zh", ""))
        if "en「" in zh or zh.count("「") != zh.count("」"):
            errors.append(f"keywords[{i}]: 疑似损坏条目 {k!r}(zh/en 未正确拆分或「未配对)")

    # 3. methods 纯度:贡献类型不应混入
    for i, m in enumerate(data.get("methods") or []):
        if str(m).startswith("contribution_focus:"):
            warnings.append(f"methods[{i}]: {m!r} 属贡献类型,应写入 contribution_focus")

    # 4. 全字符串字段「」配对检查
    def walk(value, path):
        if isinstance(value, str):
            if value.count("「") != value.count("」"):
                warnings.append(f"{path}: 「」计数不匹配(「 {value.count('「')} vs 」 {value.count('」')})")
        elif isinstance(value, dict):
            for key, v in value.items():
                walk(v, f"{path}.{key}")
        elif isinstance(value, list):
            for j, v in enumerate(value):
                walk(v, f"{path}[{j}]")

    walk(data, "$")

    # 5. *_mermaid 字段不得含 ``` 围栏:模板会在外侧补围栏,值内再含围栏会截断代码块
    def walk_mermaid(value, path):
        if isinstance(value, dict):
            for key, v in value.items():
                p = f"{path}.{key}"
                if key.endswith("_mermaid") and isinstance(v, str) and "```" in v:
                    errors.append(f"{p}: mermaid 源码不得含 ``` 围栏(模板外侧已包围栏)")
                else:
                    walk_mermaid(v, p)
        elif isinstance(value, list):
            for j, v in enumerate(value):
                walk_mermaid(v, f"{path}[{j}]")

    walk_mermaid(data, "$")

    # 6. 复现报告图表登记必须标图源(本次复现产出/作者原版输出/原文截图/补充材料截图)
    if "simulation_results" in data or "illustration_results" in data:
        def walk_figures(value, path):
            if isinstance(value, dict):
                figs = value.get("figures")
                if isinstance(figs, list):
                    for j, f in enumerate(figs):
                        if isinstance(f, dict) and f.get("file") and not f.get("source"):
                            warnings.append(
                                f"{path}.figures[{j}]: 缺 source(本次复现产出/作者原版输出/原文截图/补充材料截图)"
                            )
                for key, v in value.items():
                    walk_figures(v, f"{path}.{key}")
            elif isinstance(value, list):
                for j, v in enumerate(value):
                    walk_figures(v, f"{path}[{j}]")

        walk_figures(data, "$")

    return errors, warnings


# ---------------------------------------------------------------- 用户阅读感受保留


_NOTE_HEADER_RE = re.compile(r"^> \[!note\] 我的阅读感受.*$", re.MULTILINE)


def _note_block(text):
    """提取「我的阅读感受」callout 区块(标题行起,至连续 > 行结束);无则返回 None。"""
    m = _NOTE_HEADER_RE.search(text)
    if not m:
        return None
    lines = text[m.start():].splitlines(keepends=True)
    block = [lines[0]]
    for line in lines[1:]:
        if line.lstrip().startswith(">"):
            block.append(line)
        else:
            break
    return "".join(block)


def _preserve_user_notes(new_text, out_path):
    """输出已存在且「我的阅读感受」区含用户手写内容时,用旧区块替换新占位区。

    返回 (最终文本, 是否保留了用户内容)。标题行与初始提示行不算手写内容。
    """
    try:
        old_text = Path(out_path).read_text(encoding="utf-8")
    except OSError:
        return new_text, False
    old_block = _note_block(old_text)
    new_block = _note_block(new_text)
    if old_block is None or new_block is None or old_block == new_block:
        return new_text, False
    user_lines = [
        line for line in old_block.splitlines()
        if line.strip() not in ("", ">")
        and "此区域供你" not in line
        and not _NOTE_HEADER_RE.match(line.strip())
    ]
    if not user_lines:
        return new_text, False
    return new_text.replace(new_block, old_block), True


# ---------------------------------------------------------------- 入口


def main(argv=None):
    parser = argparse.ArgumentParser(description="JSON → Obsidian MD 渲染器(带 Schema 校验)")
    parser.add_argument("input", help="结构化 JSON 文件路径")
    parser.add_argument("--template", required=True, help="模板文件路径(assets/templates/)")
    parser.add_argument("--schema", required=True, help="JSON Schema 文件路径(schemas/)")
    parser.add_argument("--out", required=True, help="输出 MD 文件路径")
    args = parser.parse_args(argv)

    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"错误:无法读取 JSON 输入: {e}", file=sys.stderr)
        return 2
    try:
        schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
        template = Path(args.template).read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError) as e:
        print(f"错误:无法读取模板或 Schema: {e}", file=sys.stderr)
        return 2

    errors = validate(data, schema)
    if errors:
        print(f"校验失败,共 {len(errors)} 处问题:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    lint_errors, lint_warnings = lint(data)
    for w in lint_warnings:
        print(f"lint 告警: {w}", file=sys.stderr)
    if lint_errors:
        print(f"lint 失败,共 {len(lint_errors)} 处问题:", file=sys.stderr)
        for e in lint_errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    try:
        rendered = _render(_strip_comments(template), [data])
    except ValueError as e:
        print(f"错误:模板渲染失败: {e}", file=sys.stderr)
        return 2

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    final_text, preserved = _preserve_user_notes(_dedupe_figures(_cleanup(rendered)), out_path)
    out_path.write_text(final_text, encoding="utf-8")
    print(f"已生成: {out_path}")
    if preserved:
        print("已保留「我的阅读感受」区中的用户手写内容。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
