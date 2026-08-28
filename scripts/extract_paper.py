#!/usr/bin/env python3
"""extract_paper.py — 论文 PDF 全文抽取（method-paper-reader）。

从论文 PDF 抽取带页码标记的全文，供精读使用。原生文本 PDF 直接抽取（秒出）；
检测为纯图片扫描版（每页平均字符数低于阈值）或指定 --force-ocr 时，
自动回退 OCR（pdf2image + pytesseract + 系统 tesseract）。

本脚本由 qual-paper-reader/scripts/extract_paper.py 复制，逻辑完全一致，
仅文档字符串标识为 method-paper-reader 技能。

用法:
    python3 extract_paper.py <论文.pdf> [--out 输出.md] [--meta 元信息.json]
                             [--ocr-lang eng] [--force-ocr] [--max-pages N]
                             [--dpi 300] [--offset N]

参数:
    --ocr-lang   OCR 语言包:英文论文 eng(默认),中文论文 chi_sim,
                 中英混排可 chi_sim+eng。
    --offset N   印刷页码 = PDF 页码 + N。期刊论文 PDF 第 1 页常对应期刊
                 的某个起始页(如 Political Analysis 第 1 页),此时 N=0;
                 默认 0(直接用 PDF 页码)。页码标记同时保留两种页码。

输出:
    <stem>_paper.md         全文,每页前有页码标记注释(如 <!-- p. 187 | PDF 13 -->)
    <stem>_paper_meta.json  pages / ocr_used / avg_chars_per_page / warnings

依赖:
    PyMuPDF(必需,原生文本抽取与扫描判定);扫描版另需 pdf2image、
    pytesseract 与系统 tesseract(含对应语言包)。缺失时脚本给出安装提示。
"""

import argparse
import json
import sys
from pathlib import Path

SCAN_THRESHOLD = 50  # 每页平均字符数低于此值判定为扫描版


def extract_native(path: Path, limit: int, meta: dict):
    """PyMuPDF 抽取原生文本,返回每页文本列表。"""
    try:
        import fitz  # PyMuPDF
    except ImportError:
        sys.exit(
            "PyMuPDF 未安装。请先安装:pip install PyMuPDF\n"
            "（安装前建议与用户确认安装位置:隔离环境还是全局。）"
        )
    doc = fitz.open(str(path))
    meta["pages"] = doc.page_count
    pages = [doc[i].get_text("text") for i in range(limit)]
    doc.close()
    return pages


def ocr_pages(path: Path, limit: int, args, meta: dict):
    """OCR 回退:pdf2image 逐页渲染 + pytesseract 识别。"""
    try:
        from pdf2image import convert_from_path
        import pytesseract
    except ImportError as e:
        sys.exit(
            f"OCR 依赖缺失（{e}）。扫描版 PDF 需要额外安装:\n"
            "  pip install pdf2image pytesseract\n"
            "  系统依赖 tesseract(OCR 引擎)与 poppler:\n"
            "  macOS: brew install tesseract poppler\n"
            "  中文论文另需 chi_sim 语言包(brew install tesseract 全量或手动安装)"
        )
    meta["ocr_lang"] = args.ocr_lang
    print(f"[OCR] {path.name}: 前 {limit} 页, {args.dpi} DPI, lang={args.ocr_lang}", flush=True)
    images = convert_from_path(str(path), dpi=args.dpi, first_page=1, last_page=limit)
    texts = []
    for i, img in enumerate(images, start=1):
        print(f"[OCR] 第 {i}/{len(images)} 页 ...", flush=True)
        texts.append(pytesseract.image_to_string(img, lang=args.ocr_lang))
    return texts


def render_markdown(pages, offset: int) -> str:
    """按页拼接全文,每页前插入页码标记注释。"""
    out = []
    for i, text in enumerate(pages, start=1):
        printed = i + offset
        if offset:
            out.append(f"<!-- p. {printed} | PDF {i} -->")
        else:
            out.append(f"<!-- p. {i} -->")
        out.append(text.rstrip())
        out.append("")
    return "\n".join(out).strip() + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="论文 PDF 全文抽取(原生文本 + OCR 回退)")
    parser.add_argument("input", help="论文 PDF 路径")
    parser.add_argument("--out", default="", help="输出 MD 路径,默认 <stem>_paper.md")
    parser.add_argument("--meta", default="", help="元信息 JSON 路径,默认 <stem>_paper_meta.json")
    parser.add_argument("--ocr-lang", default="eng",
                        help="OCR 语言包:eng(默认)/chi_sim/chi_sim+eng")
    parser.add_argument("--force-ocr", action="store_true", help="强制走 OCR(跳过原生文本)")
    parser.add_argument("--max-pages", type=int, default=0, help="只抽取前 N 页(测试用)")
    parser.add_argument("--dpi", type=int, default=300, help="OCR 渲染 DPI(默认 300)")
    parser.add_argument("--offset", type=int, default=0,
                        help="印刷页码偏移:印刷页码 = PDF 页码 + N(默认 0)")
    args = parser.parse_args(argv)

    path = Path(args.input).expanduser().resolve()
    if not path.exists():
        sys.exit(f"文件不存在: {path}")
    if path.suffix.lower() != ".pdf":
        sys.exit(f"不支持的格式 {path.suffix}:本脚本只处理 PDF;epub 请先行转换")

    meta = {"source": str(path), "pages": None, "ocr_used": False,
            "avg_chars_per_page": 0, "offset": args.offset, "warnings": []}

    # 第一遍:原生抽取(同时获得页数信息用于扫描判定)
    native = extract_native(path, args.max_pages, meta)
    total_pages = meta["pages"]
    limit = min(total_pages, args.max_pages) if args.max_pages else total_pages
    if limit < total_pages:
        meta["warnings"].append(f"仅抽取前 {limit}/{total_pages} 页")

    avg = (sum(len(t) for t in native) / limit) if limit else 0
    meta["avg_chars_per_page"] = round(avg, 1)

    need_ocr = args.force_ocr or (limit > 0 and avg < SCAN_THRESHOLD)
    if need_ocr:
        pages = ocr_pages(path, limit, args, meta)
        meta["ocr_used"] = True
        meta["warnings"].append("OCR 文本可能存在识别错字,引文与页码请以原件为准")
        meta["avg_chars_per_page"] = round(
            (sum(len(t) for t in pages) / limit) if limit else 0, 1)
    else:
        pages = native

    md = render_markdown(pages, args.offset)
    stem = path.stem
    out_md = Path(args.out) if args.out else Path(f"{stem}_paper.md")
    out_meta = Path(args.meta) if args.meta else Path(f"{stem}_paper_meta.json")
    out_md.write_text(md, encoding="utf-8")
    out_meta.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\n完成: {out_md}")
    print(f"元信息: {out_meta}")
    print(f"页数 {total_pages},平均 {meta['avg_chars_per_page']} 字符/页,OCR={meta['ocr_used']}")
    if meta["ocr_used"]:
        print("提示:本次使用了 OCR,文本可能存在识别错字,引文与页码以原件为准。")
    if meta["warnings"]:
        print("警告:", "; ".join(meta["warnings"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
