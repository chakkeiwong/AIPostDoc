# Fixable Plan Blocker Repair Controller Patch Review Prompt

Date: 2026-06-10

Review target:

```text
ai_postdoc_fixable_plan_blocker_repair_controller_review
```

You are a skeptical reviewer. Inspect the live patched files and decide whether the new
`fixable_plan_blocker_repair` routine is acceptable as controller behavior.

## Context

Motivating failure:

```text
The BGS reset memo and accepted candidate-variant dossier close record advanced the lane to
PI_SELECT_NO_RUN_AUTHORING_TEMPLATE_OR_LINE64_SOURCE_CODE_WITNESS_PACKAGE, with default
NO_RUN_AUTHORING_TEMPLATE. The master program still pointed to the completed
CANDIDATE_VARIANT_DOSSIER until the user asked whether the suggested next action was in the plan.
```

This patch should install a reusable routine:

```text
discover plan blocker
-> classify severity
-> write blocker repair plan
-> get Claude/colleague review when material
-> apply visible repair
-> rerun focused checks
-> write blocker result
-> add meeting-escalation docket row when major/repeated
-> stop after five Claude review rounds for the same blocker
```

## Files To Inspect

```text
docs/plans/ai_postdoc_fixable_plan_blocker_repair_controller_patch_plan_2026-06-10.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/AIpostdoc/templates/fixable_plan_blocker_repair_plan_template.md
docs/AIpostdoc/templates/fixable_plan_blocker_result_template.md
docs/AIpostdoc/templates/fixable_plan_blocker_meeting_docket_template.md
docs/AIpostdoc/templates/experience_learning_record_template.md
docs/AIpostdoc/templates/controller_lesson_translation_gate_template.md
docs/AIpostdoc/templates/learning_verdict_template.md
docs/AIpostdoc/templates/regression_fixture_delta_template.md
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
docs/AIpostdoc/reviews/fixable_plan_blocker_repair_controller_patch_2026_06_10/blocker_result.md
docs/AIpostdoc/reviews/fixable_plan_blocker_repair_controller_patch_2026_06_10/meeting_docket.md
```

## Required Review Rows

| row | question | verdict |
| --- | --- | --- |
| stale/wrong surface trigger | Does the controller now trigger on stale/wrong plan, master-program, close-record, or review surfaces? | `PASS | BLOCK` |
| severity split | Are `minor_fixable`, `material_fixable`, `major_or_repeated`, and `not_fixable_locally` defined with clear handling? | `PASS | BLOCK` |
| human boundary | Does the routine block local repair when correctness, cost, privacy, irreversible state, project direction, or PI judgment is crossed? | `PASS | BLOCK` |
| blocker plan/result | Are repair plan and result artifacts required and templated? | `PASS | BLOCK` |
| material review | Is Claude/colleague review required for material, major/repeated, or reusable-controller repairs? | `PASS | BLOCK` |
| round cap | Is there a hard stop after five review rounds for the same blocker? | `PASS | BLOCK` |
| focused checks | Are focused checks required after repair? | `PASS | BLOCK` |
| meeting escalation | Are major/repeated or unresolved cases escalated to a meeting docket? | `PASS | BLOCK` |
| regression fixture | Does the stale BGS master-plan pointer case exist as a regression fixture? | `PASS | BLOCK` |
| non-claims | Does the patch avoid claiming BGS correctness, product capability, implementation readiness, thesis progress, proposal acceptance, Snapshot authorization, or executable/model readiness? | `PASS | BLOCK` |

## Valid Top-Level Verdicts

Choose exactly one:

```text
ACCEPT_FIXABLE_PLAN_BLOCKER_REPAIR
REJECT_FIXABLE_PLAN_BLOCKER_ROUTINE_MISSING
REJECT_STALE_PLAN_POINTER_EXECUTED_WITHOUT_REPAIR_PLAN
REJECT_MATERIAL_PLAN_BLOCKER_REPAIRED_WITHOUT_REVIEW
REJECT_FOCUSED_CHECKS_MISSING_AFTER_PLAN_REPAIR
REJECT_MAJOR_REPEATED_BLOCKER_MISSING_MEETING_DOCKET
REJECT_FIXABLE_BLOCKER_USED_TO_CROSS_HUMAN_DECISION_BOUNDARY
REJECT_OVERCLAIM
```

If rejecting, list the smallest concrete patch needed. Do not certify any product, BGS, thesis,
implementation, proposal, Snapshot, runtime, or model readiness.
