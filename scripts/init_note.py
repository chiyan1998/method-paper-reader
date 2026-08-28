#!/usr/bin/env python3
"""init_note.py — 生成方法论论文精读笔记的 JSON 骨架。

元数据来源(三选一,或全部省略只给 citekey):
    --doi 10.xxxx/yyyy        通过 CrossRef API 联网获取(需要网络)
    --bibtex "@article{...}"  解析 BibTeX 条目字符串
    --bibtex-file lib.bib     解析 .bib 文件中的第一条或与 --citekey 匹配的条目

用法示例:
    python3 init_note.py --doi 10.1017/S0043887100002598
    python3 init_note.py --bibtex-file library.bib --citekey bellin2000
    python3 init_note.py --citekey bellin2000 --title "..." --year 2000 --out Data/bellin2000_note.json

输出符合 schemas/reading-note.schema.json 的骨架:必填字段全部存在但多为空值,
等待 Agent 精读时填写。骨架通常不能立刻通过校验(如 minItems),这是预期行为。
仅使用 Python 3 标准库。
"""

import argparse
import json
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

CROSSREF_API = "https://api.crossref.org/works/{doi}"


def make_citekey(family, year):
    """authoryear 小写(APSR / Better BibTeX 风格),仅保留 ASCII 字母。"""
    stem = re.sub(r"[^a-z]", "", (family or "").lower())
    if not stem:
        stem = "unknown"
    return f"{stem}{year}" if year else stem


def skeleton(citekey):
    today = date.today().isoformat()
    return {
        "schema_version": "1.0",
        "citekey": citekey,
        "title": "",
        "title_zh": "",
        "authors": [],
        "year": 0,
        "venue": "",
        "doi": "",
        "url": "",
        "zotero_key": "",
        "methods": [],
        "contribution_focus": [],
        "tags": [],
        "status": "未读",
        "rating": None,
        "abstract": {"zh": "", "en": ""},
        "keywords": [],
        "field": "",
        "motivation": "",
        "research_question": "",
        "literature_review": "",
        "method_explanation": {
            "method_name": "",
            "mechanism_logical": "",
            "key_innovation": "",
            "core_assumptions": "",
            "worked_example_or_proof_sketch": "",
            "pipeline_steps": "",
            "benchmark_protocol": "",
            "practical_guidelines": "",
        },
        "research_design": {
            "interface": "",
            "procedure": "",
            "design_rationale": "",
        },
        "results": {"blocks": []},
        "conclusion": "",
        "proof_appendix": {"toc": [], "blocks": []},
        "related_works": [],
        "figures": [],
        "replication_link": None,
        "created": today,
        "updated": today,
    }


def fetch_crossref(doi):
    url = CROSSREF_API.format(doi=urllib.request.quote(doi))
    req = urllib.request.Request(url, headers={"User-Agent": "method-paper-reader/0.1"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        msg = json.loads(resp.read().decode("utf-8"))["message"]
    authors = [
        f"{a.get('family', '')}, {a.get('given', '')}".strip(", ")
        for a in msg.get("author", [])
    ]
    year = None
    for key in ("published-print", "published-online", "issued"):
        parts = msg.get(key, {}).get("date-parts")
        if parts and parts[0]:
            year = parts[0][0]
            break
    venue = (msg.get("container-title") or [""])[0]
    family = msg.get("author", [{}])[0].get("family", "")
    return {
        "title": (msg.get("title") or [""])[0],
        "authors": authors,
        "year": year or 0,
        "venue": venue,
        "doi": msg.get("DOI", doi),
        "url": msg.get("URL", ""),
        "_family": family,
    }


def parse_bibtex(text, want_key=None):
    """极简 BibTeX 解析:取第一条或 key 匹配的条目,提取常见字段。"""
    entries = re.split(r"\n\s*(?=@)", text)
    for entry in entries:
        m = re.match(r"@\w+\s*\{\s*([^,]+),", entry)
        if not m:
            continue
        key = m.group(1).strip()
        if want_key and key != want_key:
            continue
        fields = dict(re.findall(r'(\w+)\s*=\s*[{"](.+?)[}"]\s*,?\s*(?=\n\s*\w+\s*=|\n\})', entry, re.S))
        raw_authors = re.split(r"\s+and\s+", fields.get("author", ""))
        authors, family = [], ""
        for a in raw_authors:
            a = a.strip().strip("{}")
            if not a:
                continue
            if "," in a:
                fam, given = [x.strip() for x in a.split(",", 1)]
            else:
                parts = a.split()
                fam, given = parts[-1], " ".join(parts[:-1])
            if not family:
                family = fam
            authors.append(f"{fam}, {given}".strip(", "))
        year_m = re.search(r"\d{4}", fields.get("year", ""))
        return key, {
            "title": re.sub(r"[{}]", "", fields.get("title", "")).strip(),
            "authors": authors,
            "year": int(year_m.group()) if year_m else 0,
            "venue": fields.get("journal", fields.get("booktitle", "")),
            "doi": fields.get("doi", ""),
            "url": fields.get("url", ""),
            "_family": family,
        }
    return (want_key, None) if want_key else (None, None)


def main(argv=None):
    parser = argparse.ArgumentParser(description="生成方法论论文精读笔记 JSON 骨架")
    parser.add_argument("--doi", help="论文 DOI(联网查询 CrossRef)")
    parser.add_argument("--bibtex", help="BibTeX 条目字符串")
    parser.add_argument("--bibtex-file", help=".bib 文件路径")
    parser.add_argument("--citekey", help="指定 citekey;缺省按 authoryear 生成")
    parser.add_argument("--title", help="手动指定标题(无元数据来源时使用)")
    parser.add_argument("--year", type=int, help="手动指定年份")
    parser.add_argument("--out", help="输出路径,默认 Data/<citekey>_note.json")
    args = parser.parse_args(argv)

    meta = {}
    if args.doi:
        try:
            meta = fetch_crossref(args.doi)
        except Exception as e:
            print(f"错误:CrossRef 查询失败: {e}", file=sys.stderr)
            return 2
    elif args.bibtex or args.bibtex_file:
        text = args.bibtex or Path(args.bibtex_file).read_text(encoding="utf-8")
        key, meta = parse_bibtex(text, want_key=args.citekey)
        if meta is None:
            print(f"错误:未能在 BibTeX 中找到条目 {args.citekey or '(第一条)'}", file=sys.stderr)
            return 2
        args.citekey = args.citekey or key

    family = meta.pop("_family", "")
    citekey = args.citekey or make_citekey(family, meta.get("year") or args.year)

    note = skeleton(citekey)
    for k, v in meta.items():
        if k in note and v not in ("", None, []):
            note[k] = v
    if args.title:
        note["title"] = args.title
    if args.year:
        note["year"] = args.year

    out = Path(args.out) if args.out else Path("Data") / f"{citekey}_note.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(note, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"已生成骨架: {out}")
    print("提示: 骨架含空占位字段,需填写完整后才能通过 render_note.py 校验。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
