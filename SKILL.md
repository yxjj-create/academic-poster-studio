---
name: academic-poster-studio
description: >-
  End-to-end visual and editorial workflow for academic/engineering A0 posters,
  exhibition boards, and presentation slide decks. Guides the agent from raw
  experimental data and briefs through storyline drafting, two-pass tightening,
  de-AI human-voice rewriting, mandatory real-asset visual lookbook selection
  (header, fonts, section titles, cards/boxes/photos, full-page color balance),
  and print-ready PDF/300 DPI QA. Use whenever the user asks to create, revise,
  polish, critique, or prepare a poster, display board, or visual presentation
  from data, rubrics, drafts, or existing PDFs/PPTX files.
---

# Academic Poster & Deck Studio

A gated, **visual-first, ask-before-building** workflow tailored for high-craft
engineering posters (A0 portrait/landscape), exhibition boards, and presentation
decks.

## Core Rules (Hard Gates)

1. **Ask and show before building.** Never jump straight into generating a final
   version when text, structure, style, fonts, or color balance have not been
   confirmed. Present a concise proposal or real-asset visual lookbook first,
   ask focused questions, and wait for explicit confirmation.
2. **Real assets only in lookbooks.** Every option preview image MUST use the
   project's actual title, authors, logo, lab photos, numbers, and geometry —
   never Lorem Ipsum or empty placeholder boxes.
3. **One decision cluster per visual round.** Do not bundle every visual choice
   into one giant guess. Offer 3–4 clearly labeled options (e.g., `A1–A4`,
   `T1–T4`, `S1–S3`, `B1–B3`), allow mix-and-match, and allow generating
   multiple final variants side by side (e.g., `B1` + `B3`).
4. **Never overwrite approved versions.** Always write new iterations to a fresh
   versioned folder (e.g., `v8`, `v9`, `Final_B1`, `Final_B3`).
5. **De-AI voice & print safety are mandatory.** Follow every rule in
   [references/preferences.md](./references/preferences.md) and pass the automated
   audit before declaring any poster ready for submission or printing.

## Coordinating with Installed Skills

Delegate specialized work instead of duplicating it when available:
- **`docx` / `pdf` / `pptx`**: Parse assessment briefs, rubrics, lecture slides,
  and legacy `.pptx`/`.pdf` drafts; build or validate native `.pptx` decks.
- **`doc-coauthoring`**: Run structured co-writing, clarifying interviews, and
  tightening loops during Stages 1–3.
- **`frontend-design` / `ui-ux-pro-max`**: Guide color contrast, spacing rhythm,
  visual hierarchy, and non-templated aesthetic choices during Stage 4.
- **`codex-orchestrator`** *(optional)*: When the user explicitly requests it,
  delegate heavy calculation, plotting, or parallel verification subtasks.

## End-to-End 6-Stage Workflow

Read the matching reference file when entering each stage. Script paths below
are relative to this skill's directory (`<skill-dir>/scripts/...`).

### Stage 0 — Data, Brief & Preferences Intake
1. Read the rubric/brief, raw CSV/JSON data, photos, geometry files, and any
   prior drafts (use `docx` / `pdf` / `pptx` as needed).
2. Extract hard constraints: output format (`A0 portrait`, `A0 landscape`, or
   `16:9 PPTX`), word budget, font minimums, referencing style (e.g., IEEE),
   required statements (e.g., GAI acknowledgement), and deadline/naming rules.
3. Build or verify a **single source of truth** (`points.json` + `Report.md` or
   equivalent structured data file) so prose, charts, tables, and conclusions
   never contradict each other. Draft a brief **Rubric Cross-Check Matrix**
   (`rubric_map.md`, template in
   [references/defense-pack-and-rubric.md](./references/defense-pack-and-rubric.md))
   flagging any mismatch between the brief and raw lab data.
4. **Gate 0 — Ask before drafting:** Confirm venue lighting (bright vs. soft),
   paper finish preference, target audience / 2-meter core takeaway, fixed
   elements to keep (photos, headings like `Next step`, exact terms), and
   overall tone.

### Stage 1 — Data-to-Poster Skeleton
1. Map raw evidence into a clear engineering storyline:
   `Problem & Aim → Design Evolution → Methods & Equations → Results → Discussion (Trend → Cause → Evidence → Prediction) → Conclusions & Next step`.
2. Verify visual balance of slots (figures, tables, equations, photos) and keep
   one clear idea per section.
3. **Gate 1:** Show the section outline + key numbers/claims table and confirm
   the narrative logic before polishing prose.

### Stage 2 — Tighten Pass I + De-AI Rewrite
Read [references/preferences.md](./references/preferences.md) and
[references/de-ai-guide.md](./references/de-ai-guide.md) for full rules and
rewrite examples.
1. Cut wordy background, redundant captions, and passive filler.
2. Run a **De-AI Rewrite**:
   - Strip `—` (em-dashes), `·` (middle dots used as glued separators), and
     formulaic `Code — Descriptor` headers.
   - Convert takeaways and conclusions into **plain, spoken, declarative
     sentences** with no awkward parenthetical stat dumps — sentences the user
     can say effortlessly during a note-free oral defense.
   - Ensure claims align with `Limitations` (do not over-claim single-variable
     causality when two variables changed together).
   - Keep natural headings the user chooses (e.g., `Next step`); write realistic,
     innovative, own-voice forward questions grounded in the variables tested.
3. **Gate 2:** Show a **Before vs. After** text proposal (not silent edits) and
   wait for user sign-off on wording.

### Stage 3 — Tighten Pass II (Final Locked Copy)
1. Re-check word count against the brief's recommended range (e.g., 600–800
   main-body words excluding captions/refs/GAI).
2. Remove duplicated facts across `Fig. captions`, `Discussion`, and
   `Conclusions`; check every unit, symbol, and citation (`[1]–[N]`).
3. **Gate 3:** Present the locked final copy table before shifting to visual
   design.

### Stage 4 — Progressive Visual Lookbook Selection
Read [references/visual-rounds.md](./references/visual-rounds.md) for exact round
specs, real-asset requirements, and question templates.
Include the baseline preset in
[references/preferences.md](./references/preferences.md) (`Segoe UI`, `A2-1`,
`T3`, `S3`, `B1/B3`) as one candidate alongside fresh alternatives — never
apply it silently without showing options first.

Execute rounds sequentially (skip a round only if the user explicitly says it is
already locked):
- **Round 4a — Header & Main Title:** Render 3–4 distinct headers (`A1–A4`); if
  needed, refine the winner into 3–4 title clarity/contrast variants
  (`A2-1`–`A2-4`).
- **Round 4b — Font & Engineering Glyph Preview:** Render real title, section
  header, body prose, KPI numbers, and glyph stress test
  (`Ω Ø ° ≥ × → − ρ π ² ³`). Prefer static TrueType fonts; flag missing glyphs
  and avoid variable fonts for print safety.
- **Round 4c — Section Title Styles:** Render 3–4 real-width card title headers
  (`T1–T4`) showing both primary (cool) and conclusion (warm) sections.
- **Round 4d — Cards, Small Boxes & Photo Framing:** Render 3 cohesive UI
  systems (`S1–S3`) using actual lab photos and callout copy.
- **Round 4e — Full-Page Color Depth & Area Balance:** Render miniature
  **full-page** comparisons (`B1–B3`) plus optional zoomed tonal swatches
  (`C1–C3`) to catch heavy-header/washed-body imbalance or glaring white zones.
  When exploring non-blue themes for other disciplines, draw print-safe color
  systems from [references/palettes.md](./references/palettes.md).

Use [scripts/make_lookbook_grid.py](./scripts/make_lookbook_grid.py) to stitch
multi-option boards cleanly, and publish a Markdown **Artifact Lookbook** with
embedded images (`RequestFeedback: true`) after each batch.

**Gate 4 — Final Build Lock-in:** Before running the high-precision build,
output a compact confirmation summary of the locked combo (e.g.,
`Header: A2-1 | Title bar: T3 | System: S3 | Font: Segoe UI | Color: B1 & B3`).

*PPT / Display Board Mode:* Keep the same 5 visual rounds, adapting dimensions
to `16:9` master/content/chart/closing slide mockups instead of a single A0
sheet. See [references/print-and-rubric.md](./references/print-and-rubric.md).

### Stage 5 — High-Precision Build, Audit & Visual QA
Read [references/print-and-rubric.md](./references/print-and-rubric.md).
1. Build into fresh folder(s) (`Final_<variant>`) with:
   - Vector PDF with **100% static TTF embedded fonts** and preserved clickable
     hyperlinks (or validated `.pptx` via `pptx` skill scripts).
   - **300 DPI lossless print-backup PNG** (`~9934 × 14044 px` for A0 portrait)
     to prevent print-shop RIP gradient banding or font fallback.
2. Run the automated audit script (including AI cliché scan):
   ```bash
   python scripts/audit_poster.py <path-to-pdf> --expect-a0-portrait --scan-cliches
   ```
   Verify: page count, exact dimensions, word count, `em-dash = 0`, `middot = 0`,
   zero unexpected AI clichés, all fonts embedded (no variable fonts),
   hyperlinks intact, and zero missing glyphs.
3. **Mandatory Visual Magnifier QA:** Generate a single labeled high-res
   magnifier sheet covering Header, Design, Equations, **Charts**, Table,
   Conclusions, and Footer using [scripts/crop_qa.py](./scripts/crop_qa.py):
   ```bash
   python scripts/crop_qa.py <path-to-pdf> --out qa_magnifier.png
   ```
   Inspect `qa_magnifier.png` (plus a `2.2×` custom `--zone` zoom on bar/scatter
   winner badges if tight). Fix any collision, clipping, or uneven spacing and
   re-render until spotless.
4. **Package & Optional Archive:** Use
   [scripts/pack_submission.py](./scripts/pack_submission.py) to bundle the
   officially named PDF + 300 DPI PNG + `Overview.png` +
   `print_shop_instructions.txt` (always run `--archive-root` in safe dry-run
   mode first, moving old drafts only after explicit user confirmation).
5. Deliver clickable links to the PDF, 300 DPI print backup, and overview PNG,
   plus a concise 1-sentence **print-shop instruction** (matte/satin 180–240g or
   PP matte, Acrobat 100% actual size, no glossy).

### Stage 6 (Optional) — Oral Defense & Q&A Companion Pack
After the poster PDF is finalized, offer to build `defense_pack.md` from the
same `points.json` + `Report.md` using the template in
[references/defense-pack-and-rubric.md](./references/defense-pack-and-rubric.md):
equitable ≥90 s per-speaker outline (no notes), natural transitions, and
anticipated assessor Q&A cards anchored honestly to `Limitations` and data.
