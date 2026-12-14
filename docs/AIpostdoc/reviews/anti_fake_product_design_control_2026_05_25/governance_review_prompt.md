# Governance Review Prompt: Anti-Fake-Product-Design Control

Target class:

```text
anti_fake_product_design_control_review
```

Review the following artifacts:

```text
AGENTS.md
docs/plans/ai_postdoc_anti_fake_product_design_control_plan_2026-05-25.md
docs/AIpostdoc/templates/buildable_product_proposal_gate_template.md
docs/AIpostdoc/templates/appendix_reader_utility_gate_template.md
docs/AIpostdoc/templates/anti_fake_product_design_review_template.md
```

Context:

The active lane is AI-PostDoc industrial design thesis governance/writing only. Do not evaluate BGS
foundation control, corrected-model status, implementation readiness, or production readiness. The
foundation anti-fake-work plan may be used only as a pattern.

Current failure fixture:

```text
product_spine_repair_without_buildable_product_proposal
```

The scaled product-spine draft improved prose and removed old scaffold labels, but still lacked a
concrete proposal for how to build the AI Postdoc and retained appendix material that appeared
reader-useless/page-filler-like.

Question:

Would the proposed governance make that failure harder to repeat by forcing future agents to stop
or create a buildable product proposal substrate before writing more industrial-design thesis prose?

You must reject if any of the following are true:

- the Buildable Product Proposal Gate is optional or can be satisfied by external citation alone;
- the live approval artifact does not require rows for AI Postdoc definition, researcher workflow,
  2-3 architecture paths, recommended MVP, component map, state/data model, control loop, MCP/tool
  boundaries, review/human loop, failure recovery, build/test roadmap, evaluation criteria, and
  explicit non-claims;
- the Appendix Reader-Utility Gate does not force cut/demote/summarize for appendix material that
  cannot reproduce a decision, inspect evidence, trace a product consequence, or build/test a
  component;
- the negative controls PD-NC01-PD-NC10 are missing or non-binding;
- a reviewer could still accept polished product prose with no build path;
- review acceptance could still substitute for a product proposal;
- the current scaled product-spine failure could still pass;
- the plan does not change the next industrial-design continuation frontier.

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
3. whether the current failure fixture would be rejected;
4. whether the governance is sufficient to proceed to a governed industrial-design continuation
   plan;
5. explicit non-claims.
