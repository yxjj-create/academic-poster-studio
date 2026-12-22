"""Composite 2-6 preview images into a crisp, labeled side-by-side lookbook grid.

Usage example:
  python make_lookbook_grid.py --out board.png --cols 3 --title "Color Balance Options" \
    --item "B1 | Bright Ocean|Lighter header, pure white cards|path/to/b1.png" \
    --item "B2 | Reduced Header|Light author bridge|path/to/b2.png" \
    --item "B3 | Even Ice Fill|Soft ice-mist cards|path/to/b3.png"
"""
from __future__ import annotations
import argparse
import io
import math
from pathlib import Path
from PIL import Image
import pymupdf as fitz

FONT_BOLD_CANDIDATES = [
    # Windows
    'C:/Windows/Fonts/msyhbd.ttc',
    'C:/Windows/Fonts/segoeuib.ttf',
    'C:/Windows/Fonts/arialbd.ttf',
    # macOS
    '/System/Library/Fonts/PingFang.ttc',
    '/System/Library/Fonts/Supplemental/Arial Bold.ttf',
    # Linux
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
    '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',
]
FONT_REG_CANDIDATES = [
    # Windows
    'C:/Windows/Fonts/msyh.ttc',
    'C:/Windows/Fonts/segoeui.ttf',
    'C:/Windows/Fonts/arial.ttf',
    # macOS
    '/System/Library/Fonts/PingFang.ttc',
    '/System/Library/Fonts/Supplemental/Arial.ttf',
    # Linux
    '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
]


def pick_font(candidates: list[str]) -> str | None:
    for p in candidates:
        if Path(p).exists():
            return p
    return None


def draw_text(page: fitz.Page, pos: tuple[float, float], text: str, font_path: str | None,
              fname: str, size: float, color: tuple[float, float, float]) -> None:
    if font_path:
        page.insert_text(pos, text, fontname=fname, fontfile=font_path, fontsize=size, color=color)
    else:
        page.insert_text(pos, text, fontname='helv', fontsize=size, color=color)


def main() -> int:
    ap = argparse.ArgumentParser(description='Stitch labeled option previews into a lookbook grid.')
    ap.add_argument('--out', required=True, help='Output PNG path')
    ap.add_argument('--item', action='append', required=True,
                    help='Format: "Title|Subtitle|image_path" (repeat 2-6 times)')
    ap.add_argument('--cols', type=int, default=0, help='Grid columns (0 = auto)')
    ap.add_argument('--cell-width', type=int, default=560, help='Max width per preview image (px)')
    ap.add_argument('--title', default='', help='Optional top board banner title')
    args = ap.parse_args()

    items = []
    for raw in args.item:
        parts = raw.split('|', 2)
        if len(parts) != 3:
            raise ValueError(f'Invalid --item format (expected Title|Subtitle|path): {raw}')
        ttl, sub, img_p = parts[0].strip(), parts[1].strip(), Path(parts[2].strip())
        im = Image.open(img_p).convert('RGB')
        scale = args.cell_width / im.width
        im_rs = im.resize((args.cell_width, int(im.height * scale)), Image.Resampling.LANCZOS)
        items.append((ttl, sub, im_rs))

    n = len(items)
    cols = args.cols if args.cols > 0 else (n if n <= 3 else 2)
    rows = math.ceil(n / cols)

    pad = 28
    gap_x = 26
    gap_y = 26
    label_h = 56
    board_header_h = 46 if args.title else 0

    cell_w = max(im.width for _, _, im in items)
    cell_h = max(im.height for _, _, im in items)

    W = pad * 2 + cols * cell_w + (cols - 1) * gap_x
    H = pad * 2 + board_header_h + rows * (cell_h + label_h) + (rows - 1) * gap_y

    f_bold = pick_font(FONT_BOLD_CANDIDATES)
    f_reg = pick_font(FONT_REG_CANDIDATES)

    doc = fitz.open()
    page = doc.new_page(width=W, height=H)
    page.draw_rect(fitz.Rect(0, 0, W, H), color=None, fill=(0.955, 0.972, 0.988))

    if args.title:
        draw_text(page, (pad, pad + 24), args.title, f_bold, 'FB', 22, (0.055, 0.195, 0.32))

    for idx, (ttl, sub, im) in enumerate(items):
        r = idx // cols
        c = idx % cols
        x = pad + c * (cell_w + gap_x)
        y = pad + board_header_h + r * (cell_h + label_h + gap_y)

        draw_text(page, (x, y + 20), ttl, f_bold, f'FB{idx}', 18, (0.06, 0.21, 0.34))
        if sub:
            draw_text(page, (x, y + 40), sub, f_reg, f'FR{idx}', 13, (0.27, 0.39, 0.48))

        iy = y + label_h
        page.draw_rect(fitz.Rect(x - 1, iy - 1, x + im.width + 1, iy + im.height + 1),
                       color=(0.74, 0.83, 0.90), fill=(1, 1, 1), width=1.1)
        buf = io.BytesIO()
        im.save(buf, format='PNG')
        page.insert_image(fitz.Rect(x, iy, x + im.width, iy + im.height), stream=buf.getvalue())

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    page.get_pixmap(matrix=fitz.Matrix(1.0, 1.0)).save(str(out_path))
    print(f'Saved lookbook grid ({W}x{H}): {out_path}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
