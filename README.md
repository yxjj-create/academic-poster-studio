![Academic Poster Studio](assets/banner.svg)

# Academic Poster Studio (`academic-poster-studio`)

[English](./README.md) | [简体中文](./README.zh-CN.md)

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](./requirements.txt)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill%20(SKILL.md)-15446B.svg)](./SKILL.md)

A **visual-first, ask-before-building** Agent Skill for crafting publication- and exhibition-ready academic/engineering **A0 posters**, **display boards**, and **presentation decks** — from raw experimental data and assessment briefs all the way to print-ready PDFs, 300 DPI backups, and oral defense prep.

---

## Why This Skill?

Most AI poster workflows jump straight from a prompt to a finished layout filled with generic boxes, robotic prose (em-dashes, middle dots, hollow stat dumps), overlapping chart labels, and dark headers pasted over glaring white cards.

`academic-poster-studio` enforces a **6-stage gated workflow** so the agent behaves like a disciplined design partner:

1. **Ask & show before building** — hard gates prevent silent edits or unapproved full builds.
2. **Real-asset lookbooks only** — every style option is rendered using your *actual* title, authors, logo, lab photos, numbers, and geometry (no Lorem Ipsum).
3. **Human, de-AI voice** — strips em-dashes (`—`), middle-dot tag spam (`·`), and AI cliché phrases, turning takeaways into crisp, plain-spoken declarative sentences you can say effortlessly in a note-free defense.
4. **Progressive visual selection** — pick one cluster at a time: **Header → Fonts (+ glyph stress test) → Section Titles → Cards / Small Boxes / Photo Framing → Full-Page Color Depth & Area Balance**. Mix and match freely, or export two variants side by side (e.g., `B1` + `B3`).
5. **Print-safe QA & packaging** — checks static font embedding, variable-font risks, missing engineering glyphs (`Ω Ø ° ≥ × → − ρ π ² ³`), word count, hyperlinks, and generates a high-resolution **QA Magnifier Sheet** to catch label collisions before you print.

---

## 6-Stage Workflow

```text
Stage 0  Data, Brief & Preferences Intake   ──▶  [Gate 0: Confirm format, lighting, constraints + Rubric Map]
   ↓
Stage 1  Data-to-Poster Skeleton            ──▶  [Gate 1: Confirm storyline & single source of truth]
   ↓
Stage 2  Tighten Pass I + De-AI Rewrite     ──▶  [Gate 2: Review Before vs. After copy proposal]
   ↓
Stage 3  Tighten Pass II (Locked Copy)      ──▶  [Gate 3: Confirm word budget, claims vs. limitations, citations]
   ↓
Stage 4  Progressive Visual Lookbooks       ──▶  [Gate 4: Lock Header, Font, Title Bar, UI System, Balance]
   ↓
Stage 5  High-Precision Build & Print QA    ──▶  [Audit PDF + Magnifier Sheet + 300 DPI backup + Bundle]
   ↓
Stage 6  (Optional) Defense & Q&A Pack      ──▶  [≥90s/speaker split, transitions, assessor Q&A cards]
```

---

## What's Inside

```text
academic-poster-studio/
├── SKILL.md                             # Main skill instructions & gated workflow router
├── README.md                            # English overview (this file)
├── README.zh-CN.md                      # 简体中文说明
├── requirements.txt                     # Python dependencies for helper scripts
├── LICENSE                              # MIT License
├── CONTRIBUTING.md                      # How to add palettes, rules, or templates
├── CHANGELOG.md                         # Release history
├── references/
│   ├── preferences.md                   # Editorial, de-AI, font-safety & default baseline preset
│   ├── de-ai-guide.md                   # Banned AI punctuation, cliché list & Before/After rewrites
│   ├── visual-rounds.md                 # 5-round real-asset lookbook spec & confirmation template
│   ├── palettes.md                      # 5 print-safe discipline palettes (Ocean, Forest, Terracotta, Indigo, Teal)
│   ├── print-and-rubric.md              # A0 pt conversion, paper guide, print-shop script & PPTX mode
│   └── defense-pack-and-rubric.md       # Rubric alignment matrix & oral defense Q&A pack template
└── scripts/
    ├── audit_poster.py                  # Automated PDF audit (size, words, de-AI punctuation, clichés, fonts, glyphs)
    ├── crop_qa.py                       # Stitches dense regions into one high-res QA Magnifier Sheet
    ├── make_lookbook_grid.py            # Stitches 2–6 option renders into a labeled side-by-side lookbook
    └── pack_submission.py               # Packages final submission + print note; safe dry-run archiver
```

---

## Installation

### 1. Install the Skill

Clone this repository into your agent's skills directory:

```bash
# Global install (Antigravity / ~/.gemini/config/skills)
git clone https://github.com/yxjj-create/academic-poster-studio.git ~/.gemini/config/skills/academic-poster-studio

# Or workspace-local install (shareable with your team via Git)
git clone https://github.com/yxjj-create/academic-poster-studio.git .agents/skills/academic-poster-studio
```

On Windows PowerShell:

```powershell
git clone https://github.com/yxjj-create/academic-poster-studio.git "$env:USERPROFILE\.gemini\config\skills\academic-poster-studio"
```

### 2. Install Script Dependencies

```bash
pip install -r requirements.txt
```

*(Requires Python 3.9+ with `PyMuPDF` and `Pillow`.)*

---

## Quick Usage (Helper Scripts)

```bash
# 1. Automated poster audit (A0 portrait, de-AI punctuation, AI clichés, font embedding & glyph check)
python scripts/audit_poster.py path/to/poster.pdf --expect-a0-portrait --scan-cliches

# 2. High-resolution visual QA magnifier sheet (spot overlapping badges/labels fast)
python scripts/crop_qa.py path/to/poster.pdf --out qa_magnifier.png

# 3. Side-by-side visual lookbook comparison board
python scripts/make_lookbook_grid.py --out board.png --title "Color Balance Options" \
  --item "B1 Bright Ocean|Pure white cards|b1.png" \
  --item "B3 Balanced Steel|Soft ice-mist cards|b3.png"

# 4. Package final submission + print-shop instructions (dry-run archive preview)
python scripts/pack_submission.py \
  --src-dir output/Final_B1 \
  --out-dir submission_bundle \
  --submit-name Group_XX_A0_Poster.pdf \
  --archive-root output --keep Final_B1 --keep Final_B3
```

---

## Quick Prompt Examples

Trigger the skill naturally in your agent chat:

- *"Use `academic-poster-studio` to turn this assessment brief, CSV data, and lab photos into an A0 portrait poster."*
- *"Review my poster PDF with `academic-poster-studio`: tighten wording, remove AI tone, and show me real-asset style options before rebuilding."*
- *"Generate lookbook options for my header, fonts, section titles, and full-page color balance first. Don't build the final version until I pick."*
- *"Build a 10-minute note-free oral defense pack from my finalized poster."*

---

## Works Best Alongside

This skill is designed to coordinate cleanly with standard document and design skills when installed:
- `docx` / `pdf` / `pptx` (brief parsing & native slide validation)
- `doc-coauthoring` (iterative outlining & tightening)
- `frontend-design` / `ui-ux-pro-max` (layout & palette exploration)

---

