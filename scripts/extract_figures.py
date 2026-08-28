#!/usr/bin/env python3
"""extract_figures.py — 论文 PDF 图表自动截取(两轮法)。

method-paper-reader 版本：本脚本由 qual-paper-reader/scripts/extract_figures.py
复制，逻辑完全一致，仅文档字符串标识为 method-paper-reader 技能。

依赖 PyMuPDF(本 skill 唯一的第三方依赖)。未安装时脚本会提示:
    pip install pymupdf

两种模式:

1) inventory —— 第一轮·定位
   输出每页版面信息(JSONL:页码、页面尺寸、嵌入图片及其 bbox),
   并可选把指定页面整页渲染为 PNG,供 Agent 查看后确定裁剪框。

   python3 extract_figures.py inventory paper.pdf [--pages 3,7-9] \
       [--render-dir pages/] [--dpi 150] [--out figures_inventory.jsonl]

2) crop —— 第二轮·裁剪
   按 figures.jsonl 逐条裁剪,输出 300dpi PNG。
   figures.jsonl 每行一条:
     {"label": "Figure 1", "page": 7, "bbox": [x0, y0, x1, y1], "file": "fig1.png"}
   - page 为 1 基页码;bbox 为页面坐标(点数,左上角原点),可省略表示整页;
     建议把图注/表注一并纳入裁剪范围,笔记中信息更完整;
   - file 可省略,缺省按 label 生成(fig1.png / table2.png);
   - rotate 可选(90/180/270):横排(landscape)表格页裁剪后按该角度顺时针转正。

   python3 extract_figures.py crop paper.pdf --tasks figures.jsonl \
       --outdir "Automatic Reading/Attachments/<citekey>/" [--dpi 300]
"""

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import pymupdf as fitz  # PyMuPDF 新版导入名
except ImportError:
    try:
        import fitz  # PyMuPDF 旧版导入名
    except ImportError:
        print("错误:缺少依赖 PyMuPDF。请先安装: pip install pymupdf", file=sys.stderr)
        sys.exit(3)

DEFAULT_CROP_DPI = 300
DEFAULT_VIEW_DPI = 150


def parse_pages(spec, page_count):
    """解析 '1,3-5' 形式的 1 基页码规格;spec 为空表示全部页面。"""
    if not spec:
        return list(range(1, page_count + 1))
    pages = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            lo, hi = part.split("-", 1)
            pages.update(range(int(lo), int(hi) + 1))
        elif part:
            pages.add(int(part))
    bad = [p for p in pages if p < 1 or p > page_count]
    if bad:
        raise ValueError(f"页码超出范围(共 {page_count} 页): {sorted(bad)}")
    return sorted(pages)


def slugify_label(label, fallback):
    """'Figure 1' -> 'fig1.png','Table 2' -> 'table2.png';无法识别时用 fallback。"""
    m = re.match(r"\s*(fig(?:ure)?|table|图|表)\s*\.?\s*(\w+)", label or "", re.I)
    if m:
        kind = m.group(1).lower()
        prefix = "fig" if kind.startswith("fig") or kind == "图" else "table"
        return f"{prefix}{m.group(2)}.png"
    return fallback


def cmd_inventory(args):
    doc = fitz.open(args.pdf)
    try:
        pages = parse_pages(args.pages, doc.page_count)
    except ValueError as e:
        print(f"错误:{e}", file=sys.stderr)
        return 2

    render_dir = Path(args.render_dir) if args.render_dir else None
    if render_dir:
        render_dir.mkdir(parents=True, exist_ok=True)

    lines = []
    for pno in pages:
        page = doc[pno - 1]
        record = {
            "page": pno,
            "width": round(page.rect.width, 2),
            "height": round(page.rect.height, 2),
            "rotation": page.rotation,
            "images": [
                {
                    "bbox": [round(v, 2) for v in info["bbox"]],
                    "width": info.get("width"),
                    "height": info.get("height"),
                }
                for info in page.get_image_info()
            ],
            # 文字块坐标(前 60 字符作锚点),帮助定位纯文字排版的表格与图注
            "text_blocks": [
                {"bbox": [round(v, 2) for v in b[:4]],
                 "text": re.sub(r"\s+", " ", b[4]).strip()[:60]}
                for b in page.get_text("blocks")
            ],
        }
        if render_dir:
            out_png = render_dir / f"page-{pno}.png"
            page.get_pixmap(dpi=args.dpi).save(out_png)
            record["rendered"] = str(out_png)
        lines.append(json.dumps(record, ensure_ascii=False))
    doc.close()

    text = "\n".join(lines) + "\n"
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"已生成: {out}({len(lines)} 页)")
    else:
        print(text, end="")
    return 0


def cmd_crop(args):
    tasks_path = Path(args.tasks)
    if not tasks_path.is_file():
        print(f"错误:任务文件不存在: {args.tasks}", file=sys.stderr)
        return 2

    tasks = []
    with tasks_path.open(encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                tasks.append(json.loads(line))
            except json.JSONDecodeError as e:
                print(f"错误:{tasks_path.name} 第 {lineno} 行不是合法 JSON: {e}", file=sys.stderr)
                return 2
    if not tasks:
        print("错误:任务文件为空", file=sys.stderr)
        return 2

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(args.pdf)

    produced, failures = [], []
    for i, task in enumerate(tasks, 1):
        label = task.get("label", f"任务{i}")
        pno = task.get("page")
        if not isinstance(pno, int) or not 1 <= pno <= doc.page_count:
            failures.append(f"{label}: 页码无效({pno!r},共 {doc.page_count} 页)")
            continue
        page = doc[pno - 1]
        bbox = task.get("bbox")
        if bbox is not None:
            if not (isinstance(bbox, list) and len(bbox) == 4):
                failures.append(f"{label}: bbox 应为 [x0, y0, x1, y1]")
                continue
            clip = fitz.Rect(bbox) & page.rect
            if clip.is_empty:
                failures.append(f"{label}: bbox 与页面无交集")
                continue
        else:
            clip = page.rect
        filename = task.get("file") or slugify_label(label, f"fig_{pno}_{i}.png")
        dpi = int(task.get("dpi", args.dpi))
        rotate = int(task.get("rotate", 0))
        if rotate not in (0, 90, 180, 270):
            failures.append(f"{label}: rotate 只支持 0/90/180/270")
            continue
        zoom = dpi / 72
        matrix = fitz.Matrix(zoom, zoom).prerotate(rotate) if rotate else None
        out_png = outdir / Path(filename).name
        page.get_pixmap(matrix=matrix, dpi=None if matrix else dpi, clip=clip).save(out_png)
        produced.append(str(out_png))
    doc.close()

    for p in produced:
        print(f"已生成: {p}")
    for f_ in failures:
        print(f"失败: {f_}", file=sys.stderr)
    return 1 if failures else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="论文 PDF 图表截取(两轮法)")
    sub = parser.add_subparsers(dest="mode", required=True)

    p_inv = sub.add_parser("inventory", help="第一轮:输出版面信息并可整页渲染")
    p_inv.add_argument("pdf")
    p_inv.add_argument("--pages", help="页码规格,如 '1,3-5';缺省全部")
    p_inv.add_argument("--render-dir", help="整页渲染 PNG 输出目录")
    p_inv.add_argument("--dpi", type=int, default=DEFAULT_VIEW_DPI,
                       help=f"整页渲染精度(默认 {DEFAULT_VIEW_DPI})")
    p_inv.add_argument("--out", help="版面信息 JSONL 输出路径(缺省 stdout)")
    p_inv.set_defaults(func=cmd_inventory)

    p_crop = sub.add_parser("crop", help="第二轮:按 figures.jsonl 裁剪")
    p_crop.add_argument("pdf")
    p_crop.add_argument("--tasks", required=True, help="figures.jsonl 路径")
    p_crop.add_argument("--outdir", required=True, help="PNG 输出目录")
    p_crop.add_argument("--dpi", type=int, default=DEFAULT_CROP_DPI,
                        help=f"裁剪精度(默认 {DEFAULT_CROP_DPI})")
    p_crop.set_defaults(func=cmd_crop)

    args = parser.parse_args(argv)
    if not Path(args.pdf).is_file():
        print(f"错误:PDF 不存在: {args.pdf}", file=sys.stderr)
        return 2
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
