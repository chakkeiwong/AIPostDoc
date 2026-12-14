# V6 Phase 05 Low-Context Product Walkthrough Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/low_context_product_walkthrough.md
```

Unit contract:

Create a walkthrough that shows how a researcher uses the Workbench without asking the reviewer to
decode raw trace chains.

Required content:

- situation: what the researcher is trying to produce;
- user action sequence in plain language;
- system response after each action;
- what happens when the system finds a weak step;
- how same-artifact repair works in human terms;
- how review/frontier persistence works in human terms;
- one supporting evidence note pointing to the v5 worked trace, not replacing the walkthrough.
- cold-reader reconstruction test with quoted passages for entry point, step sequence,
  user-visible output, and approval-relevant payoff.

Required reconstruction table:

| walkthrough element | quoted passage | cold-reader reconstruction | approval relevance | verdict |
| --- | --- | --- | --- | --- |
| entry point | required | required | required | PASS/BLOCK |
| step sequence | required | required | required | PASS/BLOCK |
| weak-step response | required | required | required | PASS/BLOCK |
| same-artifact repair | required | required | required | PASS/BLOCK |
| review/frontier persistence | required | required | required | PASS/BLOCK |
| user-visible output | required | required | required | PASS/BLOCK |
| payoff | required | required | required | PASS/BLOCK |

Veto diagnostics:

- walkthrough is only a trace table or ID chain;
- user action is missing;
- system response is missing;
- diagnostic/repair/review/frontier loop is unclear;
- reviewer needs repo history to follow the scenario;
- product value is not visible through the walkthrough.
- reconstruction table is absent or any quoted passage does not support the cold-reader
  reconstruction.

Same-artifact repair rule:

Repair the same walkthrough until a fresh reviewer can imagine using the product.

Pass condition:

The walkthrough explains the product experience without raw IDs on the main reading path.

Integration condition:

Future proposal/PDF must place this walkthrough before trace-detail evidence.

Non-claims:

This walkthrough is not a claim that PATH-A code exists.
