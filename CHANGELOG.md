# Changelog

All notable changes to `academic-poster-studio` will be documented in this file.

## [1.0.0] - 2026-12-22

### Added
- 6-stage gated workflow (`SKILL.md`) with hard ask-and-show-before-building gates for A0 posters, display boards, and presentation decks.
- Personal baseline & editorial rules (`references/preferences.md`).
- De-AI natural voice guide and cliché watchlist (`references/de-ai-guide.md`).
- 5-round real-asset visual lookbook guide (`references/visual-rounds.md`).
- 5 print-safe discipline palettes (`references/palettes.md`).
- A0 print sizing, paper guide, print-shop script, and PPTX mode guide (`references/print-and-rubric.md`).
- Rubric cross-check matrix and optional Stage 6 oral defense Q&A pack (`references/defense-pack-and-rubric.md`).
- Helper scripts:
  - `scripts/audit_poster.py` (size, words, punctuation, `--scan-cliches`, font embedding, glyph check)
  - `scripts/crop_qa.py` (labeled high-res QA magnifier sheet)
  - `scripts/make_lookbook_grid.py` (side-by-side option comparison board)
  - `scripts/pack_submission.py` (submission bundle + print note + safe `--dry-run` archiver)
