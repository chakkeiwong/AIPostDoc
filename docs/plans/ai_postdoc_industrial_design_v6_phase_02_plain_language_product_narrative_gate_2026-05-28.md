# V6 Phase 02 Plain-Language Product Narrative Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/plain_language_product_narrative.md
```

Unit contract:

Create a one-page product narrative that explains the AI Postdoc Workbench in plain language before
any internal IDs, schemas, or trace artifacts appear.

Required content:

- product in two sentences;
- target user and job-to-be-done;
- user pain;
- why existing document-generation or governance-only approaches fail;
- MVP and non-MVP;
- recommended first build path in plain language;
- why a panel should approve the product-design proposal;
- explicit non-claims.
- quoted-evidence self-test rows for user, pain, workflow, output, and approval rationale, each
  with a one-sentence cold-reader restatement.

Required narrative evidence table:

| claim | quoted narrative excerpt | cold-reader restatement | independently understandable without repo history? | verdict |
| --- | --- | --- | --- | --- |
| product | required | required | yes/no | PASS/BLOCK |
| user | required | required | yes/no | PASS/BLOCK |
| pain | required | required | yes/no | PASS/BLOCK |
| workflow | required | required | yes/no | PASS/BLOCK |
| output/value | required | required | yes/no | PASS/BLOCK |
| MVP/non-MVP | required | required | yes/no | PASS/BLOCK |
| approval rationale | required | required | yes/no | PASS/BLOCK |

Veto diagnostics:

- reviewer cannot state the product after reading one page;
- narrative starts from BGS, governance history, object IDs, or trace lineage;
- user pain is absent or vague;
- value proposition is absent;
- MVP/non-MVP is unclear;
- document generator baseline is not explained;
- evidence table is absent, has blank quoted excerpts, or relies on repo history;
- implementation readiness is claimed.

Same-artifact repair rule:

Rewrite the same one-page narrative until a fresh reviewer can explain the product without repo
context.

Pass condition:

The narrative gives a panel reviewer enough context to decide whether the remaining proposal is
worth reading.

Integration condition:

Future proposal/PDF opening must be sourced from this artifact, not from v5 trace prose.

Non-claims:

Narrative acceptance is not panel approval or implementation readiness.
