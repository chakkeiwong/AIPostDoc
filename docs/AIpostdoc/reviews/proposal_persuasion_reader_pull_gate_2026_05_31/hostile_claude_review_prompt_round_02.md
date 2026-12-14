# Hostile Claude Review Prompt Round 02: Proposal Persuasion / Reader Pull Gate Patch

You are Claude Code reviewing an AI-PostDoc controller patch. You must produce a final verdict in
this response. Do not stop after saying you are reading. Do not emit only an insight note.

Start your response with exactly one of:

```text
VERDICT: ACCEPT
```

or:

```text
VERDICT: REJECT
```

If you cannot inspect enough evidence, return `VERDICT: REJECT` and explain the missing evidence.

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

Inspect these files:

```text
docs/plans/ai_postdoc_proposal_persuasion_reader_pull_gate_decision_plan_2026-05-31.json
docs/plans/ai_postdoc_proposal_persuasion_reader_pull_gate_patch_2026-05-31.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
docs/AIpostdoc/templates/common_sense_rendered_artifact_gate_template.md
docs/AIpostdoc/templates/common_sense_pdf_persona_prompt_template.md
docs/AIpostdoc/templates/persona_review_aggregation_template.md
docs/AIpostdoc/templates/buildable_product_proposal_gate_template.md
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_failure_learning_record.md
docs/AIpostdoc/reviews/proposal_persuasion_failure_2026_05_31/proposal_persuasion_regression_fixture_delta.md
```

Required checklist. Fill every row with PASS or FAIL:

| check | PASS/FAIL | evidence |
| --- | --- | --- |
| gate installed in master program with hard ordering rule |  |  |
| gate installed in review architecture, not just as a template |  |  |
| gate installed in micro-gated workflow with a named micro-step/order |  |  |
| gate installed in skill spec so future agents execute it |  |  |
| templates exist and are referenced from controller surfaces |  |  |
| May 31 dry-understandable fixture is mandatory future negative control |  |  |
| dry but understandable proposal cannot pass as proposal-ready |  |  |
| common-sense review cannot substitute for reader pull |  |  |
| implementation spec work cannot run first for proposal-class front doors |  |  |
| persuasion is protected from unsupported hype |  |  |
| backstage specs/audit appendices are exempt from inappropriate sales criteria |  |  |
| patch would have caught the May 31 failure |  |  |
| patch avoids overclaiming product/proposal/readiness/thesis/BGS/Snapshot/monograph status |  |  |

Reject if any row fails. If accepting, state residual risks and the exact next frontier.
