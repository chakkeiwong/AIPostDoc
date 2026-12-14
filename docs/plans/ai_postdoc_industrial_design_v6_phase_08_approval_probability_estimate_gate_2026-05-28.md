# V6 Phase 08 Approval Probability Estimate Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/approval_probability_estimate.md
```

Unit contract:

Create a rubric-backed critical-panel approval probability estimate.

Required content:

- assumed panel and decision context;
- scoring table for product clarity, user pain, value, MVP, workflow, build path,
  differentiation, evidence fit, readability, and risk honesty;
- blocking dimension checks;
- average scored dimension calculation;
- probability estimate;
- sensitivity analysis naming what would reduce the estimate below 75 percent;
- explicit statement that this is an internal estimate, not actual panel approval.
- deterministic probability calculation from dimension scores.

Required scoring evidence table:

| dimension | blocking pass? | score 1-5 | proposal excerpt/page required | fresh-reviewer objection | objection rebuttal | score valid? |
| --- | --- | --- | --- | --- | --- | --- |
| product clarity | PASS/BLOCK | required | required | required | required | PASS/BLOCK |
| user and pain | PASS/BLOCK | required | required | required | required | PASS/BLOCK |
| value proposition | PASS/BLOCK | required | required | required | required | PASS/BLOCK |
| MVP and non-MVP | PASS/BLOCK | required | required | required | required | PASS/BLOCK |
| workflow clarity | PASS/BLOCK | required | required | required | required | PASS/BLOCK |
| build path | PASS/BLOCK | required | required | required | required | PASS/BLOCK |
| doc-generator differentiation | PASS/BLOCK | required | required | required | required | PASS/BLOCK |
| evidence fit | PASS/BLOCK | required | required | required | required | PASS/BLOCK |
| readability | PASS/BLOCK | required | required | required | required | PASS/BLOCK |
| risk honesty | PASS/BLOCK | required | required | required | required | PASS/BLOCK |

Score anchors:

| score | meaning |
| --- | --- |
| 5 | fresh critical reviewer can explain the dimension immediately, evidence is prominent, and the strongest likely objection is answered |
| 4 | reviewer can explain the dimension with minor rereading, evidence is findable, and a likely objection is answered |
| 3 | reviewer can infer the dimension but it is underexplained or objection handling is weak |
| 2 | dimension is named but not clear enough for approval |
| 1 | dimension is missing, misleading, or dependent on repo history |

Score-validity rules:

```text
Every row, regardless of score, must include cited proposal/PDF text, a skeptical objection, and a
separate proposal-grounded rebuttal.
Any score above 4 without cited proposal/PDF text and a named reviewer objection rebuttal is invalid.
Any blank excerpt, objection, or rebuttal cell is invalid.
Any objection that could not plausibly sink or materially weaken approval is invalid.
Any rebuttal that merely paraphrases the same weak excerpt rather than using separate proposal/PDF
evidence is invalid.
Any invalid score makes the dimension BLOCK.
Any dimension BLOCK forces estimated approval probability below 75 percent.
Average score below 4.2/5 forces estimated approval probability below 75 percent.
The Phase 07 comprehension test must PASS before any probability estimate may be >=75 percent.
The Phase 06 proposal-form sufficiency table must PASS before any probability estimate may be >=75 percent.
No dimension score may be below 4 for any probability estimate >=75 percent.
```

Deterministic probability function:

```text
dimension_score_average = mean(10 dimension scores)
estimated_approval_probability = min(90, max(0, 20 * dimension_score_average - 10))

To report >=75 percent:
  every blocking dimension must PASS;
  every score must be >=4;
  dimension_score_average must be >=4.25;
  Phase 06 proposal-form sufficiency must PASS;
  Phase 07 comprehension test and contiguous opening-slice test must PASS;
  Phase 10 must confirm persuasive narrative integration, not only answer extractability.
```

Persuasiveness integration check:

| check | direct proposal/PDF quote | skeptical objection | separate rebuttal evidence | verdict |
| --- | --- | --- | --- | --- |
| first-half exposition reads as integrated proposal, not FAQ/checklist | required | required | required | PASS/BLOCK |
| novelty/value is persuasive, not merely stated | required | required | required | PASS/BLOCK |
| feasibility is persuasive, not merely asserted | required | required | required | PASS/BLOCK |

Veto diagnostics:

- probability is a casual opinion;
- deterministic probability calculation is absent or overridden;
- any blocking dimension fails but estimate is still at least 75 percent;
- average scored dimensions below 4.2/5 but estimate is still at least 75 percent;
- any dimension score below 4 while estimate is at least 75 percent;
- Phase 06 proposal-form sufficiency fails but estimate is at least 75 percent;
- score above 4 lacks cited proposal/PDF text and named objection rebuttal;
- any row lacks objection/rebuttal because score is 4 or lower;
- any score-validity cell is blank or invalid;
- reviewer objection is soft, implausible, or not approval-threatening;
- rebuttal merely restates the same weak sentence instead of grounding in separate evidence;
- Phase 07 comprehension test fails but estimate is still at least 75 percent;
- persuasiveness integration check is absent or BLOCK;
- estimate ignores readability or hidden jargon;
- estimate ignores rejection risks;
- actual panel approval is claimed.

Same-artifact repair rule:

Repair the same estimate until the probability follows the rubric mechanically.

Pass condition:

The estimate is at least 75 percent only if all blocking dimensions pass and the scored dimensions
meet the floor.

Integration condition:

Future proposal/PDF generation is blocked if this artifact estimates approval below 75 percent.

Non-claims:

This estimate is not actual panel approval.
