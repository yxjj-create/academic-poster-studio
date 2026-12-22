# Print Specs, Rubric Checklists & Deck Mode Adaptation

## 1. A0 Portrait Poster Specifications & True-Size Font Check

- **Standard A0 Portrait:** `841 mm × 1189 mm` (`2383.94 pt × 3370.39 pt` PDF
  points).
- **Design coordinate scaling (`1000`-unit width canvas → A0 PDF):**
  `scale_pt = 2383.94 / 1000 ≈ 2.384 pt per design unit`.
  Multiply design-unit font size by `2.384` to get real A0 physical point size:

| Element | Typical Course Target (A0) | Design Units (1000w canvas) | Real A0 pt |
|---|---:|---:|---:|
| Main Title | 80–100 pt | `33.8` | `~80.6 pt` |
| Section Header | 40–50 pt | `16.4` | `~39.1 pt` |
| Body Text | ≥ 24 pt | `10.2–11.7` | `~24.3–27.9 pt` |
| Chart Labels & Ticks | ≥ 20 pt | `10.4–11.8` | `~24.8–28.1 pt` |

---

## 2. Print Shop Paper & Delivery Guide

### Recommended Papers
1. **180g–240g Matte / Satin Photo Paper** *(top pick)*: rich gradient depth
   (no banding), crisp wood/photo textures, **zero glare** under classroom/hall
   overhead lights, flat and sturdy on display boards.
2. **PP Synthetic Paper + Matte Lamination** *(best durable budget alternative)*:
   tear-resistant, waterproof, vivid colors, zero glare.

### Avoid
- **Glossy photo paper / glossy lamination:** harsh ceiling reflections hide
  dark headers and chart values from angled viewers.
- **Thin 80g–120g CAD bond paper:** absorbs too much ink, washes out deep dark
  blocks, and ripples/wrinkles.
- **Coarse canvas / non-woven fabric:** eats thin equation lines, micro-shadows,
  and small ticks (only use if folding inside luggage for air travel).

### Print Adjustment Note
- Matte paper does not emit light like a monitor; deep colors print **5–8%
  darker** than on screen.
  - Dim/warm exhibition hall → recommend **`B1`** (brighter primary blue).
  - Very bright white-lit hall → recommend **`B3`** (soft ice-mist card fill,
    never glaring).

### One-Sentence Print-Shop Script (Copy-Paste Ready)
> “Please print **A0 portrait (841×1189 mm) at 100% actual size (do not scale)** on **180–240g matte/satin photo paper** (or PP synthetic paper with matte lamination). Print the PDF directly from **Adobe Acrobat**; if any gradient shows banding, use the matching `300dpi_Print.png` backup file.”

---

## 3. Mandatory Pre-Submission Audit Checklist

1. **Automated check** (`scripts/audit_poster.py --scan-cliches`):
   - `Pages == 1` and exact A0 portrait (or declared target size).
   - Word count within brief's guideline (report raw total vs. body estimate).
   - `em-dash (—) == 0` and `middot (·) == 0`.
   - Zero unaddressed AI clichés.
   - All fonts embedded as static TrueType / Type1 (flag any variable font).
   - Required clickable hyperlinks present (references + `mailto:` contact).
2. **Visual Magnifier QA** (`scripts/crop_qa.py`):
   - Header: watermark clear of title, evenly spaced author names & IDs, crisp
     institution crest mask.
   - Diagrams/CAD: equal scale clearly annotated, arrows unobstructed.
   - Equations: fractions and `\sum` subscripts/limits have generous padding.
   - Charts: `2.2×` zoom check — **zero collision** between badges/pills/bar
     numbers/scatter markers; dashed trajectory lines never falsely cut through
     another series' dot.
   - Conclusions & Footer: pure-text declarative takeaways, `Limitations`
     aligned with claims, `Next step` intact, GAI acknowledgement placed before
     IEEE references `[1]–[N]`.
3. **Deliverables bundle per final variant:**
   - Officially named vector PDF (e.g., `Group_XX_A0_Poster.pdf`).
   - Matching `*_300dpi_Print.png` (`9934 × 14044 px` for A0) backup.
   - `Overview.png` + `Preview.png` for quick mobile/team review.
4. **Oral Defense Quick Alignment** (when applicable):
   - Check every key takeaway can be read aloud smoothly in 1 breath.
   - Confirm team members can explain `Trend → Cause → Evidence → Prediction`
     and defend each `Next step` question without notes.

---

## 4. Presentation PPT / Display Board Mode Adaptation

When using this skill for a **slide deck (`16:9` PPTX)** or **multi-panel
exhibition board**:
- Delegate file generation, themes, layouts, and OOXML validation to an
  installed **`pptx`** skill when available.
- Keep the exact same **6-stage gated workflow** and **De-AI voice rules**.
- Adapt the **5 visual lookbook rounds** to deck mockups:
  - `4a`: Cover slide & divider slide variants (`A1–A4`)
  - `4b`: Safe static font pairing + glyph check
  - `4c`: Content slide header / kicker / numbering styles (`T1–T4`)
  - `4d`: Card / callout / chart / image frame system (`S1–S3`)
  - `4e`: 3-slide mini-deck strip (Title + Data + Conclusion) comparing color
    depth and light/dark area balance (`B1–B3`).
- Validate every generated `.pptx`, convert to PDF + images, and perform visual
  QA on every slide.
