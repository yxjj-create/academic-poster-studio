# Progressive Visual Selection Rounds (Real-Asset Lookbook Guide)

> Every preview sheet MUST use the project's **real title, real team names,
> real logo, real lab photos, and real geometry/data**. Never show abstract
> placeholder boxes or Lorem Ipsum.

Publish each round's images inside a Markdown **Artifact Lookbook** with
`RequestFeedback: true`, plus direct clickable links to the individual PNG
sheets, and ask **1–2 focused questions per round** before advancing.

---

## Round 4a — Header & Main Title (`A` series)

- **Show:** 3–4 genuinely distinct header architectures at exact poster header
  aspect ratio (e.g., `A1` framed CAD + dark author bar, `A2` borderless
  aerodynamic sweep, `A3` top full-width dark spec bar, `A4` dark banner +
  light-ice author bridge ledge).
- **Follow-up (when user picks a base style like `A2`):** Render 4 focused
  legibility/contrast refinements (`A2-1` pure white bold, `A2-2` warm accent
  keyword, `A2-3` weight contrast, `A2-4` cool accent keyword) ensuring the
  background watermark sits safely clear of the text.
- **Ask:**
  1. Which header architecture do you prefer (`A1`–`A4`), and if refining, which
     title treatment (`A2-1`–`A2-4`)?
  2. Any detail to move/adjust (e.g., contact email position, logo size, eyebrow
     wording)?

## Round 4b — Typography & Engineering Glyph Stress Test

- **Show:** Side-by-side preview of 3–4 installed **static TTF** fonts using
  real headline, section title, body sentence, KPI power/metric readout, author
  line, and symbol stress test: `Ω Ø ° ≥ × → − ρ π ² ³ – ’ “ ”`.
- **Verify automatically:** Report any missing glyphs and warn against variable
  fonts before presenting options.
- **Ask:**
  - Which font (or display+body pairing) feels best with your institution logo
    and poster tone?

## Round 4c — Section Title Treatments (`T` series)

- **Show:** 3–4 real-width card title bars rendered on **both** a cool primary
  section card (e.g., `02 Rotor design`) and the warm conclusion card (e.g.,
  `06 Conclusions and further work`):
  - `T1`: Sculpted two-tone pill tab wrapping title + hairline rule
  - `T2`: Soft pale gradient ribbon fading right + dark number badge
  - `T3`: Refined full-width gradient dark bar + warm divider accent
  - `T4`: Minimal editorial left accent bar + large dark numeral & title
- **Ask:**
  - Which section title style best matches your chosen header (`T1`–`T4`) from
    a 2-meter viewing distance?

## Round 4d — Cards, Small Boxes & Photo Framing (`S` series)

- **Show:** 3-column system sheet showing **3 rows** with actual project photos
  and real copy:
  1. Section header + hero photo framing
  2. Multi-step lab photos + progression small boxes (`Step 1` / `Key step`)
  3. Conclusion warm panel + winner card + callout strip (`Prediction`)
  Styles: `S1` (Swiss minimal mat frame + crisp thin borders), `S2` (precision
  CAD ticks + 4px corners + top-left spec tags), `S3` (soft drop-shadow cards +
  borderless tonal small boxes + borderless soft-rounded photos).
- **Ask:**
  - Pick one cohesive system (`S1`–`S3`), or mix-and-match (e.g., "cards/boxes
    `S3` + photo frames `S1`").

## Round 4e — Full-Page Color Depth & Area Balance (`B` / `C` series)

- **Show TWO complementary views:**
  1. **Miniature full-page A0 comparison (`B1–B3`)** rendered via
     [scripts/make_lookbook_grid.py](../scripts/make_lookbook_grid.py) so the
     user immediately sees **top-to-bottom visual weight** and **color area**
     (e.g., bright airy ocean vs. reduced dark header area + bottom anchor bar
     vs. even ice-tint card fill).
  2. **Zoomed Header-to-Body tonal strip (`C1–C3`)** comparing exact darkness
     matching between header, section bars, pills, and warm conclusion panel.
- **Ask:**
  - Which overall balance feels most cohesive (`B1` / `B2` / `B3`)? Export
    **one** final version or **two side-by-side** (e.g., `B1` + `B3`) for
    comparing on screen / at the print shop?

---

## Final Pre-Build Lock-in Summary Template

Before running the final high-precision build, present a 5-line confirmation
receipt:

```text
Ready for the high-precision build. Please confirm your final combo:
- Header & main title: <e.g., A2-1>
- Typography: <e.g., Segoe UI static TTF>
- Section title bar: <e.g., T3 gradient bar + warm-amber divider>
- Cards / small boxes / photos: <e.g., S3 soft-shadow cards + borderless tonal boxes + rounded photos>
- Color & area balance: <e.g., export both B1 (bright white cards) and B3 (even ice-mist fill)>
```

---

## Optional Quick-Check for Chart & Data Visuals

Whenever adding or changing charts:
- Check **winner badge / bar-top label clearance** at `2.2×` zoom before
  presenting (zero overlap between series pills and digits).
- Keep **consistent entity colors** across legends, bars, scatter markers,
  trajectory dashes, table highlights, and conclusion pills.
- Match **chart axes facecolor** to the enclosing card background (`#FFFFFF` for
  `B1`, `#F9FCFF` for `B3`) so plots melt seamlessly into the card.
