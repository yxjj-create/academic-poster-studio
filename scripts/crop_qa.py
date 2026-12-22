"""Automated visual QA magnifier sheet for academic poster PDFs.

Slices key dense regions using normalized page ratios (0..1) and stitches them
into a single high-resolution labeled sheet so overlapping badges, tight
equations, clipped borders, and uneven spacing pop out immediately.

Usage:
  python crop_qa.py path/to/poster.pdf --out qa_magnifier.png
  python crop_qa.py path/to/poster.pdf --out qa.png --zone "BarZoom:0.06,0.82,0.48,0.95"
"""
from __future__ import annotations
import argparse
import io
import math
from pathlib import Path
from PIL import Image
import pymupdf as fitz

# Default normalized zones (x0, y0, x1, y1) for 2-column A0 portrait posters
DEFAULT_ZONES = [
    ('Header (full width)',  (0.02, 0.008, 0.98, 0.146)),
    ('Left Upper: 01+02',    (0.02, 0.12,  0.50, 0.49)),
    ('Left Mid: 03 Methods', (0.02, 0.49,  0.50, 0.78)),
    ('Left Low: 04 Bars',    (0.02, 0.77,  0.50, 0.995)),
    ('Right Up: 04 Scatter', (0.50, 0.12,  0.98, 0.34)),
    ('Right Mid: 05+06',     (0.50, 0.33,  0.98, 0.85)),
    ('Right Low: Footer',    (0.50, 0.845, 0.98, 0.995)),
]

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


def pick_font() -> str | None:
    for p in FONT_BOLD_CANDIDATES:
        if Path(p).exists():
            return p
    return None


def draw_label(page: fitz.Page, pos: tuple[float, float], text: str, font_path: str | None,
               fname: str, size: float, color: tuple[float, float, float]) -> None:
    if font_path:
        page.insert_text(pos, text, fontname=fname, fontfile=font_path, fontsize=size, color=color)
    else:
        page.insert_text(pos, text, fontname='helv', fontsize=size, color=color)


def parse_zone(raw: str) -> tuple[str, tuple[float, float, float, float]]:
    if ':' not in raw:
        raise ValueError(f'Invalid --zone format (expected Name:x0,y0,x1,y1): {raw}')
    name, coords_s = raw.split(':', 1)
    vals = [float(v.strip()) for v in coords_s.split(',')]
    if len(vals) != 4:
        raise ValueError(f'Zone must have 4 normalized floats: {raw}')
    return name.strip(), (vals[0], vals[1], vals[2], vals[3])


def main() -> int:
    ap = argparse.ArgumentParser(description='Generate high-res labeled QA magnifier sheet from poster PDF.')
    ap.add_argument('pdf', help='Input poster PDF path')
    ap.add_argument('--out', required=True, help='Output PNG path')
    ap.add_argument('--zone', action='append', default=[], help='Custom zone "Label:x0,y0,x1,y1" (replaces defaults if given)')
    ap.add_argument('--target-width', type=int, default=760, help='Width of each rendered tile (px)')
    ap.add_argument('--cols', type=int, default=2, help='Number of columns in the QA sheet')
    args = ap.parse_args()

    doc = fitz.open(args.pdf)
    page = doc[0]
    pw, ph = page.rect.width, page.rect.height

    zones = [parse_zone(z) for z in args.zone] if args.zone else DEFAULT_ZONES

    tiles = []
    for label, (x0, y0, x1, y1) in zones:
        clip = fitz.Rect(x0 * pw, y0 * ph, x1 * pw, y1 * ph)
        zoom = args.target_width / max(clip.width, 1.0)
        pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=clip)
        im = Image.frombytes('RGB', [pix.width, pix.height], pix.samples)
        tiles.append((label, im))

    pad = 22
    gap = 20
    lbl_h = 28
    top_banner_h = 40

    first_full = (not args.zone and len(tiles) > 1 and tiles[0][1].width >= args.target_width * 0.9)
    grid_tiles = tiles[1:] if first_full else tiles

    cols = max(1, args.cols)
    rows = math.ceil(len(grid_tiles) / cols)
    col_w = args.target_width

    W = pad * 2 + cols * col_w + (cols - 1) * gap
    row_heights = []
    for r in range(rows):
        chunk = grid_tiles[r * cols:(r + 1) * cols]
        row_heights.append(max(im.height for _, im in chunk) + lbl_h)

    header_block_h = 0
    hdr_im = None
    if first_full:
        raw_h = tiles[0][1]
        span_w = W - pad * 2
        hdr_im = raw_h.resize((span_w, int(raw_h.height * span_w / raw_h.width)), Image.Resampling.LANCZOS)
        header_block_h = hdr_im.height + lbl_h + gap

    H = pad * 2 + top_banner_h + header_block_h + sum(row_heights) + max(0, rows - 1) * gap

    f_bold = pick_font()
    out_doc = fitz.open()
    out_page = out_doc.new_page(width=W, height=H)
    out_page.draw_rect(fitz.Rect(0, 0, W, H), color=None, fill=(0.94, 0.96, 0.98))

    draw_label(out_page, (pad, pad + 20),
               f'QA Magnifier Sheet: {Path(args.pdf).name}  ({pw*25.4/72:.0f} x {ph*25.4/72:.0f} mm)',
               f_bold, 'FB', 18, (0.06, 0.21, 0.34))

    cur_y = pad + top_banner_h
    if first_full and hdr_im is not None:
        draw_label(out_page, (pad, cur_y + 18), tiles[0][0], f_bold, 'FH', 14, (0.12, 0.31, 0.48))
        buf = io.BytesIO()
        hdr_im.save(buf, format='PNG')
        hy = cur_y + lbl_h
        out_page.draw_rect(fitz.Rect(pad - 1, hy - 1, pad + hdr_im.width + 1, hy + hdr_im.height + 1),
                           color=(0.72, 0.81, 0.89), width=1.0)
        out_page.insert_image(fitz.Rect(pad, hy, pad + hdr_im.width, hy + hdr_im.height), stream=buf.getvalue())
        cur_y = hy + hdr_im.height + gap

    for r in range(rows):
        chunk = grid_tiles[r * cols:(r + 1) * cols]
        for c, (label, im) in enumerate(chunk):
            x = pad + c * (col_w + gap)
            draw_label(out_page, (x, cur_y + 18), label, f_bold, f'F{r}_{c}', 14, (0.12, 0.31, 0.48))
            iy = cur_y + lbl_h
            buf = io.BytesIO()
            im.save(buf, format='PNG')
            out_page.draw_rect(fitz.Rect(x - 1, iy - 1, x + im.width + 1, iy + im.height + 1),
                               color=(0.72, 0.81, 0.89), width=1.0)
            out_page.insert_image(fitz.Rect(x, iy, x + im.width, iy + im.height), stream=buf.getvalue())
        cur_y += row_heights[r] + gap

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_page.get_pixmap(matrix=fitz.Matrix(1.0, 1.0)).save(str(out_path))
    print(f'Saved QA magnifier ({W}x{H}): {out_path}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
