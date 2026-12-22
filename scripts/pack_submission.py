"""Safe submission packager and optional old-version archiver (dry-run by default).

Usage:
  # Package final variant with official course filename + print instructions:
  python pack_submission.py --src-dir output/Final_B1 \
    --out-dir submission_bundle --submit-name Group_XX_A0_Poster.pdf \
    --paper "180-240g matte/satin photo paper (or PP matte lamination)"

  # Preview archiving older version folders (safe dry-run, moves nothing):
  python pack_submission.py --archive-root output \
    --keep Final_B1 --keep Final_B3
"""
from __future__ import annotations
import argparse
import shutil
from pathlib import Path


def package_bundle(src_dir: Path, out_dir: Path, submit_name: str, paper: str) -> None:
    pdfs = sorted(src_dir.glob('*.pdf'))
    pdfs = [p for p in pdfs if p.name.lower() != 'body.pdf']
    if not pdfs:
        raise FileNotFoundError(f'No poster PDF found in {src_dir}')
    src_pdf = pdfs[0]

    out_dir.mkdir(parents=True, exist_ok=True)
    dst_pdf = out_dir / submit_name
    shutil.copy2(src_pdf, dst_pdf)
    copied = [dst_pdf.name]

    for extra_name, target_name in [
        ('Overview.png', 'Overview.png'),
        ('Preview.png', 'Preview.png'),
    ]:
        p = src_dir / extra_name
        if p.exists():
            shutil.copy2(p, out_dir / target_name)
            copied.append(target_name)

    for p in sorted(src_dir.glob('*300dpi*.png')):
        dst_name = Path(submit_name).stem + '_300dpi_Print.png'
        shutil.copy2(p, out_dir / dst_name)
        copied.append(dst_name)
        break

    note_path = out_dir / 'print_shop_instructions.txt'
    note_path.write_text(
        f'PRINT SHOP INSTRUCTIONS\n'
        f'=======================\n'
        f'Primary file (vector, fonts embedded): {submit_name}\n'
        f'Backup file (300 DPI lossless PNG):    {Path(submit_name).stem}_300dpi_Print.png\n'
        f'Size & orientation: A0 Portrait (841 mm x 1189 mm), 100% actual size (DO NOT scale/fit)\n'
        f'Recommended paper:  {paper}\n'
        f'Software tip:       Print PDF directly from Adobe Acrobat (avoid Word/WPS/CorelDRAW re-import).\n'
        f'Avoid:              Glossy paper/lamination (causes ceiling glare), thin 80-120g bond paper.\n',
        encoding='utf-8'
    )
    copied.append(note_path.name)
    print(f'Packaged {len(copied)} files into {out_dir}:')
    for c in copied:
        print(f'  - {c}')


def archive_old_versions(root_dir: Path, keep_names: set[str], archive_name: str, apply_move: bool) -> None:
    archive_dir = root_dir / archive_name
    candidates = []
    for item in sorted(root_dir.iterdir()):
        if not item.is_dir():
            continue
        if item.name == archive_name or item.name in keep_names:
            continue
        candidates.append(item)

    mode = 'APPLY' if apply_move else 'DRY-RUN'
    print(f'[{mode}] Would move {len(candidates)} subfolder(s) under {root_dir} -> {archive_dir}')
    for c in candidates:
        print(f'  - {c.name}')
        if apply_move:
            archive_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(c), str(archive_dir / c.name))
    if not apply_move and candidates:
        print('Re-run with --apply to perform the move.')


def main() -> int:
    ap = argparse.ArgumentParser(description='Package final poster submission & optionally archive old versions.')
    ap.add_argument('--src-dir', help='Source final version folder')
    ap.add_argument('--out-dir', help='Destination submission bundle folder')
    ap.add_argument('--submit-name', default='Group_XX_A0_Poster.pdf', help='Required Turnitin/course PDF filename')
    ap.add_argument('--paper', default='180-240g matte/satin photo paper (or PP paper + matte lamination)')

    ap.add_argument('--archive-root', help='Root directory containing sibling old version folders')
    ap.add_argument('--keep', action='append', default=[], help='Folder name to keep (repeatable)')
    ap.add_argument('--archive-name', default='archive', help='Subfolder name to move old folders into')
    ap.add_argument('--apply', action='store_true', help='Actually move folders (otherwise safe dry-run)')
    args = ap.parse_args()

    if args.src_dir and args.out_dir:
        package_bundle(Path(args.src_dir), Path(args.out_dir), args.submit_name, args.paper)
    if args.archive_root:
        archive_old_versions(Path(args.archive_root), set(args.keep), args.archive_name, apply_move=args.apply)
    if not (args.src_dir and args.out_dir) and not args.archive_root:
        ap.error('Specify --src-dir & --out-dir, or --archive-root.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
