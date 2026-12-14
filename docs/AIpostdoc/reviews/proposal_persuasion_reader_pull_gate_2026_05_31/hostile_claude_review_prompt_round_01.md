# Hostile Claude Review Prompt: Proposal Persuasion / Reader Pull Gate Patch

You are Claude Code reviewing an AI-PostDoc controller patch. Try to reject the patch before
accepting it.

Review target:

```text
ai_postdoc_persuasive_proposal_reader_pull_controller_patch_review
```

Mission:

```text
The goal is reusable AI-PostDoc capability, not local proposal polishing. The master program is
executable process code future agents should imitate.
```

Patch objective:

```text
Install a reusable Persuasive Proposal / Reader Pull Gate so proposal-class artifacts cannot
advance from common-sense understandability to implementation/spec/proposal acceptance without
honest reader pull and decision-winning evidence.
```

Context/failure to inspect:

```text
docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_failure_learning_record.md
docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_regression_fixture_delta.md
docs/AIpostdoc/reviews/prologue_led_product_body_2026_05_31/common_sense_rendered_artifact_gate.md
```

Plan and Decision Kernel:

```text
docs/plans/ai_postdoc_proposal_persuasion_reader_pull_gate_decision_plan_2026-05-31.json
docs/plans/ai_postdoc_proposal_persuasion_reader_pull_gate_patch_2026-05-31.md
```

Patched controller surfaces:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

Templates and fixtures:

```text
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
docs/AIpostdoc/templates/common_sense_rendered_artifact_gate_template.md
docs/AIpostdoc/templates/common_sense_pdf_persona_prompt_template.md
docs/AIpostdoc/templates/persona_review_aggregation_template.md
docs/AIpostdoc/templates/buildable_product_proposal_gate_template.md
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
```

Required hostile questions:

1. Is the gate installed in the master program and subplans, not just a side note?
2. Can a dry but understandable proposal still pass as proposal-ready?
3. Can common-sense review substitute for reader pull?
4. Can implementation-spec work run before persuasive proposal review?
5. Can persuasion become unsupported hype?
6. Are backstage specs/audit appendices protected from inappropriate sales criteria?
7. Would this patch have caught the May 31 failure?
8. Does the patch avoid overclaiming product acceptance, proposal acceptance, product capability,
   implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
   authorization, or monograph completion?

Also inspect:

- whether the new templates are actually referenced from controller surfaces;
- whether the May 31 dry-understandable fixture is mandatory for future proposal-class reviews;
- whether the common-sense templates now route proposal-class `PASS` to the reader-pull gate;
- whether the Snapshot authorization language is not overbroad but catches proposal-class thesis
  introductions/openings when used for advancement;
- whether the gate has a clear not-applicable path for backstage support artifacts.

Return one of:

```text
VERDICT: ACCEPT
VERDICT: REJECT
```

If rejecting, give exact file/section failures and required repairs. If accepting, state the
remaining non-claims and exact next frontier.
