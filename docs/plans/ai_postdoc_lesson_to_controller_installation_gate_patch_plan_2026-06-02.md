# AI-PostDoc Lesson-To-Controller Installation Gate Patch Plan

Date:

```text
2026-06-02
```

Status:

```text
patch_plan_validated
```

Decision Kernel:

```text
docs/plans/ai_postdoc_lesson_to_controller_installation_gate_decision_plan_2026-06-02.json
```

## Objective

Install a reusable next-step interrupt so future agents cannot recommend or execute local artifact
repair when a failed review exposes a reusable controller lesson that is not yet installed in the
AI-PostDoc master program, subplans, templates, skill, and regression fixtures.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the process code prevent the repeated failure: local repair recommended before reusable controller lesson installation? |
| baseline/comparator | Current state: Phase 0.9 captures controller lessons, but the June 2 trial still led to a local mini-demo recommendation until the user asked whether it was in the master program. |
| primary pass/fail criterion | Patched surfaces contain a fail-closed Lesson-to-Controller Installation Gate and hostile Claude accepts that future local repair is blocked until reusable lessons are installed or validated no-change is recorded. |
| veto diagnostics | Patches memory only; allows close-record local frontier to execute without installation check; omits regression fixture; omits skill/templates; overclaims product/proposal/readiness progress. |
| explanatory diagnostics | Search coverage for labels/gate name; Decision Kernel validation; Claude review comments. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/lesson_to_controller_installation_gate_2026_06_02/close_record.md` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Uses the repeated next-step drift and June 2 close/lesson files, not the proposal artifact quality alone. |
| proxy metric promoted | PASS | Search hits and Claude acceptance are controller-installation evidence only, not capability evidence. |
| missing stop condition | PASS | Stops after patch, review, checks, and close record; no mini-demo or implementation. |
| unfair comparison | PASS | Compares integrated controller patch against memory-only and local-mini-demo branches. |
| hidden assumption | PASS | Allows validated local-only/no-change verdict for genuinely non-reusable blockers. |
| stale context | PASS | Reads current Phase 0.9, MSX, reader-pull, skill, templates, and June 2 trial records. |
| artifact answerability | PASS | The patch can answer installation of next-step discipline; it cannot prove future product capability. |

Audit verdict:

```text
PASS_TO_PATCH_AFTER_DECISION_KERNEL_VALIDATION
```

## Patch Surfaces

Patch:

```text
memory.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/controller_lesson_translation_gate_template.md
docs/AIpostdoc/templates/experience_learning_record_template.md
docs/AIpostdoc/templates/learning_verdict_template.md
docs/AIpostdoc/templates/regression_fixture_delta_template.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/close_record.md
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/controller_lesson_capture.md
```

Create:

```text
docs/AIpostdoc/templates/lesson_to_controller_installation_gate_template.md
docs/AIpostdoc/templates/lesson_to_controller_installation_review_prompt_template.md
docs/AIpostdoc/reviews/lesson_to_controller_installation_gate_2026_06_02/
```

## Required Gate

Name:

```text
Lesson-To-Controller Installation Gate
```

Hard rule:

```text
If a failed review, close record, learning note, or user correction reveals a reusable controller
lesson, the next local artifact action is forbidden until the lesson is either installed in the
relevant reusable controller surfaces or explicitly declined through a validated no-change/local-only
verdict with evidence.
```

Required check before any next local artifact action after a failure:

| check | pass condition |
| --- | --- |
| reusable lesson classification | local-only or reusable is explicitly decided |
| installation status | reusable lesson is already installed or not installed |
| target surfaces | master program, subplan, template, skill, review prompt, and fixture needs are named |
| no-change/local-only verdict | required if no process-code patch will be made |
| regression fixture | recurrence fixture added or waived with reason |
| next frontier | controller installation decision/patch before local action unless already installed |

Failure labels:

```text
local_repair_recommended_before_controller_lesson_installed
close_record_frontier_executed_without_installation_check
controller_lesson_capture_substituted_for_controller_patch
lesson_installation_status_missing
validated_no_change_missing_for_uninstalled_lesson
user_had_to_ask_is_this_in_master_program
memory_rule_not_reflected_in_master_program
master_program_rule_not_reflected_in_skill_or_templates
```

## Claude Review

Create and run a hostile review prompt. Claude must try to reject the patch before accepting it and
ask:

- Is this installed in memory.md and reusable AI-PostDoc process code?
- Can a future agent still recommend a local mini-demo before checking installation?
- Can a close-record next frontier bypass the installation check?
- Is lesson capture distinguished from lesson installation?
- Can a local-only/no-change verdict be abused?
- Are target surfaces and regression fixtures required?
- Do the motivating close record and lesson-capture artifact consume the installed gate instead of
  preserving the old local-action bypass?
- Do reusable review prompts know to reject a close-record/local-action bypass?
- Would this have caught the June 2 repeated failure?
- Does the patch avoid overclaiming?

## Stop Condition

Stop after Decision Kernel validation, patching, hostile Claude review, local checks, and close
record. Do not create the mini-demo, rerun proposal reader-pull, produce implementation specs, or
claim product/proposal/readiness/thesis/capability progress.
