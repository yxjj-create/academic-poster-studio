# De-AI & Oral-Defense Natural Voice Guide

> Goal: Every sentence on the poster should sound like a sharp, honest student
> researcher who actually ran the experiment and can say it out loud smoothly
> without notes.

---

## 1. Punctuation & Structural Patterns to Eliminate

| Pattern | Why It Reads Like AI | Replace With |
|---|---|---|
| Em-dash `—` | Overused LLM connector | Comma, colon, period, or split sentence |
| Middle dot `·` | Glued SaaS/template tag style (`Step 1 · A → B`) | Colon or parentheses (`Step 1: A → B`, `Heavy load (100 Ω)`) |
| `Code — descriptor` | Templated summary pill (`Design C — wide blades`) | Natural `Design C: wide blades` |
| Inline stat tail dumps | Awkward to say aloud (`(+18% / +7% vs B)`) | Clean words in sentence; keep exact numbers in chart/KPI readout |
| Forced renaming | Turning `Next step` into `Future horizons` | Keep the user's preferred heading (`Next step`) |
| Mechanical rule-of-three | Padding with 3 vague adjectives (`robust, scalable, and innovative`) | 1–2 concrete experimental facts |

---

## 2. High-Risk AI Clichés to Replace (English)

Run `audit_poster.py --scan-cliches` to catch these automatically:

| Avoid | Prefer (Plain Engineering Voice) |
|---|---|
| `delve into` | `test`, `compare`, `check` |
| `pivotal` / `crucial` / `paramount` | `key`, `main`, or just show the number |
| `seamlessly` | `smoothly`, `directly`, or cut it |
| `it is worth noting that` | Delete and state the fact directly |
| `When it comes to [condition], ...` | `At 100 Ω, ...` / `Under heavy load, ...` |
| `In order to focus on...` | `To focus on...` |
| `leverage` / `utilize` | `use` |
| `underscore` / `highlight the importance of` | `show` |
| `testament to` | Delete |
| `holistic` / `comprehensive` / `synergy` | Name the actual variables tested |
| `furthermore` / `moreover` / `additionally` *(stacked)* | Short direct sentences or `also` |

**Chinese meta-drafting clichés to trim too:** `值得注意的是`、`总而言之`、`赋能`、`显著提升了……的综合性能`、`不仅……而且……更……`、`闭环`（除非确实指控制回路）。

---

## 3. Real Before → After Rewrites (Engineering Poster Examples)

### Conclusion Reason Line (Heavy Load)
- **Before (abstract / AI-ish):**
  `Best for heavy braking: extra blade area helps sustain low-speed torque.`
  *(Risky if two parameters changed together.)*
- **Too robotic with stat tails:**
  `Resists heavy braking: higher torque holds 468 rpm (5.5× baseline).`
- **After (pure text, spoken, honest):**
  `Wider, curved blades provide more torque, helping Rotor C overcome heavy braking.`

### Conclusion Reason Line (Light Load)
- **Before:**
  `Best for lighter braking: slimmer blades reduce high-speed drag (narrow lead at 1,000 Ω).`
- **After:**
  `Slimmer blades reduce high-speed drag, letting Rotor B spin faster under lighter loads.`

### Next Step (Passive Checklist → Authentic Innovative Questions)
- **Before (duplicates Prediction):**
  `Vary blade width only; compare torque at matched low rpm. Log U and rpm together across ≥3 independent runs.`
- **Too advanced/unownable:**
  `Can adaptive impedance-matching MPPT eliminate the 55% Cp drop at 1,000 Ω?`
- **After (innovative, grounded in tested variables, easy to defend):**
  - `1. Can a wide-root, slim-tip blade work well across all loads?`
  - `2. Could adjustable blade pitch keep efficiency high across loads?`

---

## 4. The One-Breath Read-Aloud Test
Before locking Stage 3 copy, read each takeaway aloud mentally:
- If you trip over parentheses, ratios, or nested clauses → split or simplify.
- If a word sounds more like a press release than a lab notebook → swap it for a plain verb.
- Check against `Limitations`: never say `proved` or `caused only by X` when confounding variables existed.
