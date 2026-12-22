# Rubric Cross-Check & Oral Defense Companion Pack

## 1. Rubric Cross-Check Matrix (`rubric_map.md`, Stage 0 & Stage 3)

Whenever an assessment brief or marking rubric is supplied, draft a short table
mapping every criterion to the exact poster block before finalizing copy:

```markdown
# Rubric Alignment Map

| Criterion (Weight) | Target Poster Section | Concrete Evidence Shown | Gap / Risk Check |
|---|---|---|---|
| Design literacy & theory (10%) | 01, 02, 03, Refs | Scale CAD Fig. 2, fixed conditions, IEEE [1]-[N] | Verify every citation number appears in body |
| Performance analysis (10%) | 04, 05 | Power bars, Cp vs TSR scatter, Table 1, Prediction | Confirm claims match Limitations |
| Manufacturing & realisation (10%) | 03 | Real lab photos Fig. 3, material thickness, balance note | Brighten dark photos for print |
| Live performance / Results (10%) | 04, 06 | Winners + exact measured values across all loads | Check brief vs. measured load/parameter match |
| GAI & Academic practice | Footer | Required GAI usage statement | Placed cleanly BEFORE References |
| Readability from 1.5–2 m | Whole poster | A0 pt sizes: Title ≥80, Head ≥39, Body ≥24 | Confirm zero label collision at 2.2× zoom |
```

> **Consistency trap to always check:** Look specifically for subtle mismatches
> between `Brief` and `Lab Data` (e.g., nominal resistor values in the brief
> vs. actual resistors tested), and flag them to the user cleanly without
> silently altering raw data.

---

## 2. Optional Stage 6 — Oral Defense & Q&A Companion Pack

Once the final poster PDF is approved, offer to generate a compact
`defense_pack.md` derived strictly from the **same `points.json` + `Report.md`**.

### A. Equitable Speaker Split Template (e.g., 10-min talk, 5–6 members, ≥90 s each)

| Speaker | Time | Poster Zone | Core Spoken Point (No Notes!) | Transition Line to Next Speaker |
|---|---|---|---|---|
| Member 1 | 0:00–1:40 | Header + 01 | Aim, test conditions, why this matters | "Next, [Name] will walk through our designs." |
| Member 2 | 1:40–3:20 | 02 | Scale comparison and key geometric change | "To test these fairly, [Name] will explain our setup." |
| Member 3 | 3:20–5:00 | 03 | Fixed controls, rig, equations | "Now [Name] will present our main results." |
| Member 4 | 5:00–6:40 | 04 | Winners per condition + key efficiency trend | "[Name] will explain why the winners switched." |
| Member 5 | 6:40–8:20 | 05 | Physical mechanism + supporting table evidence | "Finally, [Name] will share our conclusions and next step." |
| Member 6 | 8:20–10:00 | 06 | Pure-text conclusions, Prediction, Limitations, Next step | "Thank you. We are happy to take your questions." |

*(For 5-member teams, give each member ~2:00 and combine `04` or `02+03` as needed.)*

### B. Anticipated Assessor Q&A Cards (Always Include Honest Evidence-Backed Answers)

Prepare 5–6 tight Q&A cards anchored to the team's actual poster:
1. **Confounding variables:** *"Two design variables changed together — how do you know which drove the gain?"* → Acknowledge openly (matches `Limitations`), explain the `Prediction` single-variable test.
2. **Fixed parameters:** *"Why keep baseline parameters fixed at those values?"* → Reference course lecture principles or prior literature.
3. **Counter-intuitive trend:** *"Why did metric X rise while efficiency dropped?"* → Explain the physical balance clearly in plain words.
4. **Data hygiene / repeatability:** *"Were measurements logged simultaneously across repeat runs?"* → State actual `n` values and `Limitations` honestly.
5. **Next step justification:** *"How would your proposed next design actually improve performance?"* → Give a concise physics-backed explanation grounded in your measured data.
