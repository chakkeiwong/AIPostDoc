# V6 Phase 03 Two-Minute Reviewer Explanation Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/two_minute_reviewer_explanation.md
```

Unit contract:

Create a short spoken-style explanation a panel reviewer could absorb in about two minutes.

Required content:

- 150-250 word explanation;
- one sentence each for product, user, pain, MVP, first build path, and approval rationale;
- explicit mention of workflow, output, buildability, and why approve now;
- no raw ID chain;
- optional parenthetical translation of one or two internal terms only after the human term;
- final sentence naming the main non-claim.
- checklist tying each required sentence to exact explanation text.

Required explanation checklist:

| element | exact sentence or phrase | cold-reader takeaway | verdict |
| --- | --- | --- | --- |
| problem | required | required | PASS/BLOCK |
| user | required | required | PASS/BLOCK |
| workflow | required | required | PASS/BLOCK |
| MVP boundary | required | required | PASS/BLOCK |
| buildability | required | required | PASS/BLOCK |
| why approve now | required | required | PASS/BLOCK |
| non-claim | required | required | PASS/BLOCK |

Veto diagnostics:

- explanation exceeds the time/word budget;
- explanation depends on prior thesis history;
- private vocabulary appears before human explanation;
- reviewer cannot repeat product/user/pain/MVP/build path;
- approval rationale is missing;
- checklist is absent or any required element lacks exact text and cold-reader takeaway;
- non-claim is absent or overpowers the pitch.

Same-artifact repair rule:

Revise the same explanation until it can be read aloud to a fresh panel without losing the product.

Pass condition:

A reviewer can repeat the product proposal accurately after one reading.

Integration condition:

Future abstract/introduction must be consistent with this explanation.

Non-claims:

The explanation is a comprehension artifact, not evidence of implementation readiness.
