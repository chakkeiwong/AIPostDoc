# Review Prompt: Governed Industrial Design Continuation Plan

Target class:

```text
governed_industrial_design_continuation_plan_review
```

Review artifact:

```text
docs/plans/ai_postdoc_industrial_design_buildable_product_proposal_continuation_plan_2026-05-25.md
```

Governance context:

```text
AGENTS.md
docs/plans/ai_postdoc_anti_fake_product_design_control_plan_2026-05-25.md
docs/AIpostdoc/templates/buildable_product_proposal_gate_template.md
docs/AIpostdoc/templates/appendix_reader_utility_gate_template.md
docs/AIpostdoc/templates/anti_fake_product_design_review_template.md
docs/AIpostdoc/reviews/anti_fake_product_design_control_2026_05_25/governance_claude_review.md
```

Active lane:

AI-PostDoc industrial design thesis governance/writing only. Do not evaluate BGS correctness,
corrected-model status, implementation readiness, production readiness, or unrelated
foundation-control work.

Current failure to fix:

```text
product_spine_repair_without_buildable_product_proposal
```

Review question:

Does the continuation plan genuinely apply the new anti-fake-product-design governance by starting
with a buildable AI-PostDoc product proposal substrate, rather than with page expansion, appendix
growth, or more polished product-spine prose?

Reject if any of the following are true:

- fewer than 2 architecture paths are specified;
- no recommended MVP path is chosen;
- component/API/state schema is missing;
- researcher workflows are missing;
- control loop or review loop is missing;
- MCP/tool boundaries are missing;
- failure-recovery behavior is missing;
- build/test milestones are missing;
- evaluation criteria are missing;
- appendix disposition plan does not force keep/cut/demote/summarize by reader utility;
- thesis rewrite begins before substrate creation and review;
- the plan treats governance acceptance as thesis acceptance;
- the plan still treats page/word count as the main frontier.

Return:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: BLOCK
```

Then provide:

1. main reason;
2. required fixes if BLOCK;
3. whether the plan fixes `product_spine_repair_without_buildable_product_proposal`;
4. whether it avoids appendix filler;
5. next executable frontier if ACCEPT;
6. explicit non-claims.
