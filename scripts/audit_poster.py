"""Automated QA audit for academic poster PDFs.

Checks:
- Page count & exact physical dimensions (optional --expect-a0-portrait / --expect-a0-landscape)
- Word count
- Forbidden AI punctuation counts: em-dash (—), middot (·), plus en-dash info
- Optional AI cliché scan (--scan-cliches)
- Embedded font list + flags variable fonts (e.g. VF / Variable / Bahnschrift) & unembedded fonts
- Optional engineering glyph check on local font files (--check-font)
- Clickable hyperlink count & URIs
- Optional --json output for scripting
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path
import pymupdf as fitz

A0_W_PT = 841 * 72 / 25.4   # ~2383.94
A0_H_PT = 1189 * 72 / 25.4  # ~3370.39
ENG_GLYPHS = 'ΩØ°≥×→−ρπ²³–’“”'
AI_CLICHES = [
    r'\bdelve(?:s|d|ing)?\s+into\b',
    r'\bpivotal\b',
    r'\bparamount\b',
    r'\bseamlessly\b',
    r'\bit is worth noting\b',
    r'\bwhen it comes to\b',
    r'\bin order to\b',
    r'\bleverage(?:s|d|ing)?\b',
    r'\butilize(?:s|d|ing)?\b',
    r'\bunderscore(?:s|d|ing)?\b',
    r'\btestament to\b',
    r'\bholistic\b',
    r'\bsynerg(?:y|istic)\b',
    r'\bmoreover\b',
    r'\bfurthermore\b',
    r'\badditionally\b',
]


def audit_pdf(pdf_path: Path, expect_a0: str | None = None, font_paths: list[str] | None = None,
              scan_cliches: bool = False) -> dict:
    doc = fitz.open(str(pdf_path))
    p = doc[0]
    w_pt, h_pt = float(p.rect.width), float(p.rect.height)
    w_mm, h_mm = round(w_pt * 25.4 / 72, 1), round(h_pt * 25.4 / 72, 1)
    txt = p.get_text()
    links = [lk.get('uri') for lk in p.get_links() if lk.get('uri')]

    fonts_raw = doc.get_page_fonts(0)
    fonts = []
    warnings = []
    errors = []

    for ft in fonts_raw:
        xref, ext, ftype, basefont, name, _ = ft
        is_embedded = ext not in ('n/a', '') and bool(xref)
        fonts.append({'name': basefont, 'ext': ext, 'type': ftype, 'embedded': is_embedded})
        if not is_embedded:
            warnings.append(f'Font may not be embedded: {basefont} ({ftype})')
        low = basefont.lower()
        if any(k in low for k in ('vf', 'variable', 'bahnschrift')):
            warnings.append(f'Variable/print-risky font detected: {basefont}')

    if len(doc) != 1:
        warnings.append(f'Expected 1 page for poster, got {len(doc)}')

    if expect_a0 == 'portrait':
        if abs(w_pt - A0_W_PT) > 3 or abs(h_pt - A0_H_PT) > 3:
            errors.append(f'Size mismatch for A0 portrait: got {w_mm}x{h_mm} mm (expected 841.0x1189.0 mm)')
    elif expect_a0 == 'landscape':
        if abs(w_pt - A0_H_PT) > 3 or abs(h_pt - A0_W_PT) > 3:
            errors.append(f'Size mismatch for A0 landscape: got {w_mm}x{h_mm} mm (expected 1189.0x841.0 mm)')

    em_dash = txt.count('—')
    middot = txt.count('·')
    en_dash = txt.count('–')
    if em_dash > 0:
        errors.append(f'Forbidden em-dash (—) found: {em_dash} occurrence(s)')
    if middot > 0:
        errors.append(f'Forbidden middot (·) found: {middot} occurrence(s)')

    cliche_hits = []
    if scan_cliches:
        for pat in AI_CLICHES:
            for m in re.finditer(pat, txt, flags=re.I):
                hit = m.group(0)
                if hit.lower() not in [c.lower() for c in cliche_hits]:
                    cliche_hits.append(hit)
                    warnings.append(f'Potential AI cliché phrase: "{hit}"')

    glyph_checks = {}
    if font_paths:
        for fp in font_paths:
            fobj = fitz.Font(fontfile=fp)
            missing = [c for c in ENG_GLYPHS if not fobj.has_glyph(ord(c))]
            glyph_checks[fp] = missing
            if missing:
                warnings.append(f'Font {Path(fp).name} missing glyphs: {missing}')

    return {
        'file': str(pdf_path),
        'pages': len(doc),
        'size_mm': f'{w_mm} x {h_mm}',
        'size_pt': [round(w_pt, 2), round(h_pt, 2)],
        'word_count': len(txt.split()),
        'punctuation': {'em_dash': em_dash, 'middot': middot, 'en_dash': en_dash},
        'cliche_hits': cliche_hits,
        'hyperlink_count': len(links),
        'hyperlinks': links,
        'font_count': len(fonts),
        'fonts': fonts,
        'glyph_checks': glyph_checks,
        'warnings': warnings,
        'errors': errors,
        'passed': len(errors) == 0,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description='Audit academic poster PDF for print & de-AI compliance.')
    ap.add_argument('pdf', help='Path to poster PDF')
    ap.add_argument('--expect-a0-portrait', action='store_true')
    ap.add_argument('--expect-a0-landscape', action='store_true')
    ap.add_argument('--check-font', action='append', default=[], help='Local TTF/OTF path to stress-test engineering glyphs')
    ap.add_argument('--scan-cliches', action='store_true', help='Scan extracted text for common AI cliché phrases')
    ap.add_argument('--json', action='store_true', help='Print raw JSON report')
    args = ap.parse_args()

    expect = 'portrait' if args.expect_a0_portrait else ('landscape' if args.expect_a0_landscape else None)
    report = audit_pdf(Path(args.pdf), expect_a0=expect, font_paths=args.check_font, scan_cliches=args.scan_cliches)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        status = 'PASS' if report['passed'] else 'FAIL'
        print(f'[{status}] {report["file"]}')
        print(f'  Pages: {report["pages"]} | Size: {report["size_mm"]} mm | Words: {report["word_count"]}')
        p = report['punctuation']
        print(f'  Punctuation: em-dash={p["em_dash"]} | middot={p["middot"]} | en-dash={p["en_dash"]}')
        if args.scan_cliches:
            print(f'  AI cliché scan: {len(report["cliche_hits"])} hit(s) {report["cliche_hits"]}')
        print(f'  Hyperlinks: {report["hyperlink_count"]}')
        print(f'  Fonts ({report["font_count"]}): ' + ', '.join(f'{f["name"]}({f["ext"]})' for f in report['fonts']))
        for fp, miss in report['glyph_checks'].items():
            print(f'  Glyph check {Path(fp).name}: missing={miss}')
        for w in report['warnings']:
            print(f'  WARN: {w}')
        for e in report['errors']:
            print(f'  ERROR: {e}')

    return 0 if report['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
