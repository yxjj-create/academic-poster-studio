# Personal Preferences & Default Baseline Preset

> Customize this file to match your own writing voice, institution colors, and
> poster style. Always treat the visual preset as a **starting candidate** —
> still show visual options and confirm choices before running a final build.

---

## 1. Writing & De-AI Rules (Hard Rules)

- **Zero AI punctuation:**
  - Do **NOT** use `—` (em-dash) anywhere in poster/deck copy or headers.
  - Do **NOT** use `·` (middle dot) as glued metadata separators (e.g., avoid
    `COURSE101 · Project I · 2026/27` or `Step 1 · A → B`). Use natural colons,
    commas, or parentheses instead (`COURSE101: Project I (2026/27)`,
    `Step 1: A → B`).
  - Do **NOT** use templated `Code — descriptor` labels like
    `R3 — wide, curved blades`. Prefer natural `R3: wide, curved blades`.
- **Plain, spoken, declarative takeaways:**
  - Conclusion and summary sentences must be **pure words**, complete subject–
    verb statements the presenter can speak naturally during a note-free oral
    presentation.
  - Avoid awkward parenthetical stat dumps inside spoken takeaways such as
    `(+18% / +7% vs R3)` or `(narrow lead at 1,000 Ω)`. Put exact numbers in
    charts, tables, and KPI readouts instead.
- **Keep user-chosen headings:**
  - If the user asks to keep `Next step`, keep `Next step` (do not rename it to
    `Next questions` or `Future outlook` unprompted).
- **Innovative yet authentic `Next step`:**
  - Frame forward-looking, realistic engineering questions grounded directly in
    the **variables actually tested** (e.g., blade shape profile, adjustable
    pitch) so the speaker can defend every question naturally in Q&A.
  - Avoid passive "re-run checklist" prose when a `Prediction` strip already
    covers single-variable validation, and avoid overly advanced jargon the team
    did not build.
- **Causal honesty:**
  - Keep wording strictly consistent with `Limitations`. If two parameters
    changed simultaneously, do not claim only one of them caused the effect.
- **Two-pass tightening:**
  - Pass I cuts filler and rewrites in natural voice; Pass II trims redundant
    facts across sections so total main-body word count fits the target range
    (typically 600–800 words for A0 posters).

---

## 2. Default Visual Design Baseline Preset

Treat this combination as a proven starting point — include it as one candidate
in lookbooks alongside fresh alternatives:

| Dimension | Default Baseline Choice | Notes |
|---|---|---|
| **Typography** | **Segoe UI** (`Bold` / `Semibold` / `Regular`) *(or cross-platform humanist sans)* | Clean proportion next to university wordmarks; static TTF with zero missing engineering glyphs on Windows. |
| **Header** | **`A2-1`** (Deep ocean gradient + pure white 33–34 pt bold title + real CAD/geometry watermark + minimal warm-amber accents + borderless author strip) | High-contrast pure-white title without cluttered inner header boxes. Keep watermarks completely clear of title text. |
| **Section Titles** | **`T3`** (Refined full-width horizontal gradient bars: cool ocean blue for body sections, warm bronze for Conclusions, `1.7px` warm-amber divider between number and title) | High visibility from 2–3 m while staying cohesive with header gradient and warm accents. |
| **Cards, Small Boxes & Photos** | **`S3`** (Soft porcelain board background + floating white/ice-mist cards with ambient subtle drop shadow + borderless tonal small boxes + borderless soft-rounded photos with clean numbered labels beneath) | Eliminates nested "box-inside-box" clutter and "white stickers pasted on colored cards". |
| **Color Balance Variants** | **`B1`** (Bright Ocean `#1A517A→#317CA9`, canvas `#E4EFF8`, pure `#FFFFFF` cards) & **`B3`** (Balanced Steel Blue `#154369→#2E76A3`, canvas `#E2EEF7`, soft ice-mist `#F9FCFF` cards, matching chart background) | Always check **header-to-body tonal depth** and **full-page color area balance** so the header never feels heavy above a glaring white middle. |
| **Semantic Color Continuity** | Same entity = same color across EVERY section (`Design`, `Bar Chart`, `Scatter Plot`, `Table`, `Discussion`, and `Conclusions`). | Warm bronze/cream reserved exclusively for Conclusions/Prediction accents. |

---

## 3. Font Safety Rules

- Always verify glyph coverage before recommending any font using:
  `Ω Ø ° ≥ × → − ρ π ² ³ – ’ “ ”`
- Prefer **static TrueType** fonts (`Segoe UI`, `Arial`, `Calibri`, `Cambria`,
  `STIXGeneral` for equations; `Liberation Sans` / `DejaVu Sans` on Linux).
- Avoid **variable fonts** (e.g., `Bahnschrift`, `NotoSansSC-VF`) in print PDFs
  to prevent bold-to-regular fallback on older print-shop RIP drivers.
- If pairing a display font with missing Greek glyphs (e.g., `Artifakt Element`
  missing `ρ`), restrict it strictly to display titles and KPIs, and use a full
  symbol font for body text, units, and equations.

---

## 4. Interaction & Collaboration Preferences

- Match the user's preferred conversation language (e.g., concise Chinese
  explanations with crisp English poster/deck copy, or all-English if asked).
- Provide **visual previews and clear options FIRST**; ask targeted questions
  before generating final files.
- Return clickable links to every preview image, lookbook artifact, PDF, and
  300 DPI PNG produced.
- When verifying course/submission rules, quote exact requirements from the
  actual brief/rubric rather than guessing.
