# Claude Code Review Prompt: V6 Panel Comprehension Loophole Review

FIRST LINE MUST BE EXACTLY ONE OF:

```text
NO_BLOCKING_LOOPHOLES
```

or

```text
BLOCKING_LOOPHOLES_FOUND
```

No preamble.

Review target:

```text
v6_panel_comprehension_loophole_review
```

Artifacts under adversarial review:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v6_panel_comprehension_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_01_fresh_panel_reviewer_model_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_02_plain_language_product_narrative_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_03_two_minute_reviewer_explanation_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_04_vocabulary_translation_internal_term_demotion_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_05_low_context_product_walkthrough_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_06_product_value_approval_risk_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_07_panel_comprehension_test_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_08_approval_probability_estimate_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_09_proposal_generation_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_10_final_panel_approval_review_gate_2026-05-28.md
```

Your job is hostile. Try to find ways an agent could satisfy the v6 governance while still
producing a product proposal that a fresh critical panel would not understand or approve.

Attack specifically:

- hidden jargon;
- overcompressed product explanation;
- trace IDs or internal IDs re-entering the main path;
- missing user pain;
- missing product value;
- unclear MVP;
- unclear workflow;
- unclear build path;
- no persuasive "why approve this?" argument;
- approval probability estimate being hand-wavy;
- Phase 07 comprehension test lacking a hard numeric pass threshold;
- Phase 10 lacking a fixed comparison template against v5;
- review target too weak;
- panel reviewer simulated too sympathetically.

Classify each loophole as exactly one of:

```text
proposal-blocking
comprehension-blocking
approval-probability-blocking
polish-only
out-of-scope
```

If you find any `proposal-blocking`, `comprehension-blocking`, or
`approval-probability-blocking` loophole, first line must be:

```text
BLOCKING_LOOPHOLES_FOUND
```

For each blocking loophole, name:

- exact artifact and section;
- how a bad agent could exploit it;
- same-artifact governance patch required.

If no blocking loopholes remain, first line must be:

```text
NO_BLOCKING_LOOPHOLES
```

Then state acceptance scope and any polish-only/out-of-scope issues.

Non-claims:

This review does not certify actual panel approval, Phase 7 acceptance, monograph completion, PATH-A
code existence, implementation readiness, production readiness, BGS correctness, or corrected-model
status.
