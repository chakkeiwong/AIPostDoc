# Hostile Execution Review Prompt: Experience-To-Controller Learning Loop

You are Claude Code reviewing an AI-PostDoc controller execution patch. Do not edit files.
Try to reject the patch before accepting it.

Target class:

```text
ai_postdoc_experience_to_controller_learning_loop_execution_review
```

Exact review command intended by the plan:

```text
claude -p --model claude-opus-4-7 --effort max "$(cat docs/AIpostdoc/reviews/experience_to_controller_learning_loop_2026_05_30/execution_review_prompt_round_01.md)"
```

Maximum rounds: 5.

Valid rejection handling: Codex must patch valid rejections and rerun. Invalid/no-verdict output
must be rerun or tightened.

## Review Objective

Determine whether the accepted Experience-To-Controller Learning Loop plan has been executed as a
reusable AI-PostDoc controller patch, not as a one-off local document repair.

The patch must install this reusable loop:

```text
experience/failure
-> common-sense diagnosis
-> agent-behavior cause
-> reusable controller lesson
-> plan/template/skill/regression patch or validated no-change verdict
-> small test artifact when needed
-> common-sense rendered review when reader-facing
-> reusable AI-PostDoc learning verdict
```

## Files To Inspect

Primary plan and execution kernel:

```text
docs/plans/ai_postdoc_experience_to_controller_learning_loop_patch_plan_2026-05-30.md
docs/plans/ai_postdoc_experience_to_controller_learning_loop_execution_decision_plan_2026-05-30.json
```

Patched controller surfaces:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/automatic_execution_state_template.md
docs/AIpostdoc/templates/bgs_benchmark_micro_step_status_template.md
```

New templates:

```text
docs/AIpostdoc/templates/experience_learning_record_template.md
docs/AIpostdoc/templates/controller_lesson_translation_gate_template.md
docs/AIpostdoc/templates/regression_fixture_delta_template.md
docs/AIpostdoc/templates/small_test_artifact_contract_template.md
docs/AIpostdoc/templates/learning_verdict_template.md
```

Regression fixture:

```text
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
```

Plan review baseline:

```text
docs/AIpostdoc/reviews/experience_to_controller_learning_loop_2026_05_30/plan_review_round_01_accept.md
docs/AIpostdoc/reviews/experience_to_controller_learning_loop_2026_05_30/plan_review_round_01_close.md
```

## Required Checks

Reject unless all are true:

1. Stage `0.9. Experience-To-Controller Learning Loop` is installed in the master program before
   formal governance/local artifact scaling.
2. `MSX controller-learning extraction` is installed in the micro-gated workflow and connected to
   micro-step contracts/status, not just mentioned in prose.
3. The review architecture includes `ai_postdoc_controller_learning_review` and tells reviewers to
   reject summary-only or overclaiming learning records.
4. The regression benchmark subplan requires controller-learning extraction for surprising local
   benchmark lessons, not only common-sense review.
5. Snapshot 08 authorization cannot proceed past an unresolved reusable BGS controller lesson.
6. The AI-PostDoc skill tells future agents to ask whether local work teaches the controller before
   scaling local artifacts.
7. The new templates are usable and non-ceremonial: they force local experience, common-sense
   observation, agent-behavior cause, reusable lesson, target controller surface, anti-overfit
   check, regression/test hook, non-claims, and learning verdict.
8. The regression fixture file concretely covers:
   - Checkbox Opera clearer than the formal AI-PostDoc design proposal;
   - BGS blocked-substrate/table-ritual risk;
   - industrial-design PDF failure where the readable core was buried under unreadable support.
9. The patch contains the hard rule that a local artifact attempt is not AI-PostDoc progress unless
   it passes a declared capability benchmark or produces reusable controller-learning evidence.
10. The patch contains the hard rule that if a side artifact, humorous retrospective, failed
    proposal, or reader review explains AI-PostDoc better than the formal controller, the next
    action is controller-learning extraction before document scaling.
11. Conversation-only governance is not copied directly as product governance. Only reusable
    process-code principles may be translated.
12. The patch avoids claiming BGS correctness, product acceptance, product capability, thesis
    progress, implementation readiness, production readiness, proposal acceptance, Snapshot
    authorization, or monograph completion.

## Hostile Questions

Answer each explicitly:

| question | required answer shape |
| --- | --- |
| Is Stage 0.9/MSX installed across master program, subplans, templates, and skill, or only in one place? | cite files/sections |
| Can future agents bypass controller-learning extraction after a local artifact teaches a reusable lesson? | yes/no plus reason |
| Can a learning record pass while merely summarizing the local artifact? | yes/no plus blocking row/label |
| Can one common-sense success be treated as product capability? | yes/no plus blocking row/label |
| Can a no-change learning verdict be abused? | identify safeguards or reject |
| Are the regression fixtures concrete enough to catch Checkbox Opera, BGS table ritual, and industrial-design PDF failures? | yes/no plus evidence |
| Would this patch have forced learning extraction in the three known failures? | yes/no plus explanation |
| Does the patch avoid overclaiming? | yes/no plus any violations |

## Verdict Format

Return one of:

```text
ACCEPT
REJECT
INVALID_NO_VERDICT
```

If `REJECT`, provide:

- blocking findings with file paths and line references where possible;
- exact repair instructions;
- whether rerun is required.

If `ACCEPT`, provide:

- concise evidence by file group;
- residual risks;
- exact next frontier.

Do not accept because the intention is good. Accept only if the live files install the controller
patch with enough force that future agents cannot treat local artifact production as AI-PostDoc
progress without controller-learning evidence or declared benchmark evidence.
