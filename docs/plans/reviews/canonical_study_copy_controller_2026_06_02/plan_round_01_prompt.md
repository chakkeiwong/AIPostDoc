Review target: ai_postdoc_canonical_study_copy_plan_review

You are reviewing a controller patch plan, not thesis prose.

First line must be exactly ACCEPT or REJECT. No preamble before the verdict.

Repository: /home/chakwong/python/DynareMCP

Plan to inspect:
- docs/plans/ai_postdoc_canonical_study_copy_controller_patch_plan_2026-06-02.md

Relevant current controller surfaces:
- AGENTS.md
- CLAUDE.md
- docs/plans/ai_postdoc_master_program_2026-05-25.md
- docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
- docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
- docs/AIpostdoc/skills/ai_postdoc/SKILL.md
- docs/AIpostdoc/templates/literature_foundation_step0_review_template.md
- docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md

Question:
Does the plan adequately install a human learner first step for DSGE/model foundation work:
after primary benchmark model choice, before derivation-based baseline modeling, the agent must
faithfully reconstruct the selected canonical paper/textbook/code notation and equation order in a
study-copy layer, annotate compressed parts, flag typos/inconsistencies, compare to `.mod`/code
when relevant, and only then derive, rewrite, and extend?

Reject unless the plan closes these loopholes:
- the agent can derive a synthetic foundation while ignoring canonical notation and equation order;
- the agent can treat copied equations as understanding without annotations;
- the agent can skip typo/inconsistency handling;
- the agent can skip `.mod`/code comparison when code is relevant;
- the agent can use study-copy artifacts as final thesis prose;
- the agent can copy source prose verbatim into final exposition;
- the agent can claim BGS/thesis/product progress from this controller patch;
- the plan omits exact controller files/templates to patch;
- the plan omits a dedicated review target for the installed study-copy gate.

Return:
1. ACCEPT or REJECT on the first line.
2. If REJECT, list concrete required plan changes.
3. If ACCEPT, list any residual risks that execution review should check.
