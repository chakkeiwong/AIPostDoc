# AI-PostDoc Fixable Plan Blocker Repair Controller Patch Plan

Date: 2026-06-10

Status:

```text
EXECUTION_PLAN_CREATED_AND_ENTERED
```

## Objective

Install a reusable routine for the recurring case where an agent discovers that the current plan,
master-program pointer, close-record frontier, or review surface is stale, wrong, or internally
inconsistent, but the problem is fixable without changing project direction or authorizing a
stronger scientific/product claim.

The routine is:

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

This patch is motivated by the 2026-06-10 BGS navigation case: the reset memo and dossier close
record correctly advanced to `NO_RUN_AUTHORING_TEMPLATE`, while the master program still pointed at
the already completed `CANDIDATE_VARIANT_DOSSIER`.

## Evidence Contract

| field | value |
| --- | --- |
| question | Can the controller handle fixable stale/wrong-plan blockers through a visible repair routine rather than ad hoc plan patching or repeated user correction? |
| baseline/comparator | existing Phase 0.9 experience-to-controller loop, Lesson-To-Controller Installation Gate, installed-gate live regression rule, and the 2026-06-10 stale BGS master-plan pointer |
| primary criterion | master program, micro-gated workflow, review architecture, templates, and regression fixtures name a `fixable_plan_blocker_repair` routine with severity classification, blocker plan, material-review rule, visible repair, focused checks, blocker result, meeting escalation, and five-round Claude cap |
| veto diagnostics | routine allows silent plan rewrites; fixable blocker bypasses user/PI decision boundaries; Claude review is optional for material controller changes; review loop has no round cap; result artifact missing; major/repeated cases lack escalation docket; repair claims product/BGS/thesis progress |
| explanatory diagnostics | grep checks for routine name, blocker plan/result templates, five-round cap, material review, meeting escalation, and non-claims |
| artifact preserving result | this plan; patched controller docs/templates/fixtures; review prompt/result under `docs/AIpostdoc/reviews/fixable_plan_blocker_repair_controller_patch_2026_06_10/` |
| not concluded | no BGS correctness, no product capability, no implementation readiness, no thesis progress, no proposal acceptance, no Snapshot authorization |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | pass: extends installed controller-learning surfaces rather than inventing a parallel governance lane |
| proxy metrics | pass: search-visible wording is not enough; focused checks and blocker result are required |
| missing stop condition | pass: stop after patch, focused checks, and at most five Claude review rounds for the same blocker |
| unfair comparison | pass: distinguishes minor fixable blockers from material/major/repeated blockers rather than requiring heavy process for every typo |
| hidden assumptions | pass with limits: "fixable" is allowed only when no correctness, cost, privacy, irreversible-state, PI-judgment, or project-direction boundary is crossed |
| stale context | pass: uses the exact BGS stale-plan case as the motivating regression fixture |
| environment mismatch | pass: controller patch is static docs/templates/fixtures; no runtime/GPU/model execution required |
| artifact mismatch | pass: output is a controller routine and review evidence, not local BGS model work |

Audit verdict:

```text
PASS_TO_PATCH_FIXABLE_PLAN_BLOCKER_REPAIR_CONTROLLER
```

## Severity Contract

| severity | definition | allowed handling |
| --- | --- | --- |
| `minor_fixable` | typo, stale pointer, missing row, or local navigation mismatch where accepted upstream evidence is clear and no target-class boundary changes | blocker repair plan may be compact; Claude review optional; focused checks and blocker result required |
| `material_fixable` | plan/controller/review mismatch that affects next action, review authority, downstream gating, or repeated agent behavior | blocker repair plan required; Claude/colleague review required when available; focused checks and blocker result required |
| `major_or_repeated` | same blocker class recurs, affects a controller rule, changes project direction, crosses target class, or could cause false product/thesis/BGS/scientific progress | blocker repair plan, Claude/colleague review, focused checks, blocker result, and meeting-escalation docket required; may need user/PI direction |
| `not_fixable_locally` | correctness, cost, privacy, irreversible state, publication/project direction, or explicit PI/human judgment boundary is crossed | stop and ask for direction or write true-blocker report |

## Required Controller Changes

Patch these surfaces:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/AIpostdoc/templates/experience_learning_record_template.md
docs/AIpostdoc/templates/controller_lesson_translation_gate_template.md
docs/AIpostdoc/templates/learning_verdict_template.md
docs/AIpostdoc/templates/regression_fixture_delta_template.md
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
```

Create templates:

```text
docs/AIpostdoc/templates/fixable_plan_blocker_repair_plan_template.md
docs/AIpostdoc/templates/fixable_plan_blocker_result_template.md
docs/AIpostdoc/templates/fixable_plan_blocker_meeting_docket_template.md
```

Create review artifacts:

```text
docs/AIpostdoc/reviews/fixable_plan_blocker_repair_controller_patch_2026_06_10/review_round_01_prompt.md
docs/AIpostdoc/reviews/fixable_plan_blocker_repair_controller_patch_2026_06_10/review_round_01_result.md
docs/AIpostdoc/reviews/fixable_plan_blocker_repair_controller_patch_2026_06_10/close_record.md
```

## Review Contract

Review target:

```text
ai_postdoc_fixable_plan_blocker_repair_controller_review
```

Claude/colleague review rule:

```text
Claude review is required when the blocker is material, major/repeated, or patches controller
surfaces. Stop after five Claude review rounds for the same blocker. If still unresolved, write a
true-blocker result and escalate to the meeting docket.
```

If Claude is unavailable, write a review-unavailable certificate and perform the focused local
checks; do not claim review acceptance.

## Non-Claims

```text
NO_BGS_CORRECTNESS
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_PROPOSAL_ACCEPTANCE_CLAIM
NO_SNAPSHOT_AUTHORIZATION
```
