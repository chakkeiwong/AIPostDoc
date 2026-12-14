# Product Proposal Substrate Review Prompt

Target class:

```text
buildable_product_proposal_substrate_review
```

Review artifacts:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/buildable_ai_postdoc_product_proposal_substrate.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/appendix_reader_utility_disposition.md
```

Governance context:

```text
AGENTS.md
docs/plans/ai_postdoc_anti_fake_product_design_control_plan_2026-05-25.md
docs/AIpostdoc/templates/buildable_product_proposal_gate_template.md
docs/AIpostdoc/templates/appendix_reader_utility_gate_template.md
docs/AIpostdoc/templates/anti_fake_product_design_review_template.md
```

Active baseline:

```text
product_spine_repair_without_buildable_product_proposal
appendix_reader_utility_failed
```

Review question:

Do the substrate artifacts satisfy the Buildable Product Proposal Gate and Appendix
Reader-Utility Gate well enough to allow thesis-body rewriting to begin?

Reject if any of the following are true:

- AI Postdoc definition is missing or indistinguishable from a doc generator;
- researcher workflow is missing;
- fewer than 2 architecture/build paths are specified;
- no MVP is selected or no rationale is given for why it should be built first;
- component map is missing;
- data/state model is missing;
- control loop is missing;
- APIs/MCP boundaries are missing;
- review/human-intervention loop is missing;
- failure recovery is missing;
- build/test roadmap is missing;
- evaluation criteria do not distinguish AI Postdoc from rule-governed doc generator;
- appendix disposition does not decide keep/cut/demote/summarize by reader utility;
- old appendix filler could still be retained as thesis progress;
- non-claims are used as a substitute for architecture.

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
3. whether the substrate fixes `product_spine_repair_without_buildable_product_proposal`;
4. whether the appendix disposition fixes `appendix_reader_utility_failed`;
5. whether thesis-body rewriting may begin;
6. explicit non-claims.
