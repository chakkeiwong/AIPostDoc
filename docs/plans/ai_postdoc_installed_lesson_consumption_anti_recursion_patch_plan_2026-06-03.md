# AI-PostDoc Installed Lesson Consumption Anti-Recursion Patch Plan

Date:

```text
2026-06-03
```

Status:

```text
patch_plan_validated
```

Decision Kernel:

```text
docs/plans/ai_postdoc_installed_lesson_consumption_anti_recursion_decision_plan_2026-06-03.json
```

## Objective

Patch the AI-PostDoc controller so an accepted `Lesson-To-Controller Installation Gate` does not
recursively point back to another installation decision. Once installation is accepted, the next
state is an installed-gate consumption verdict that authorizes a named next Decision Kernel
frontier or blocks with evidence.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the controller transition from accepted lesson installation to a next authorized frontier without skipping into local work or looping in governance? |
| baseline/comparator | Current accepted Lesson-To-Controller close record still names `run_lesson_to_controller_installation_decision` as the exact next frontier. |
| primary pass/fail criterion | Patched surfaces contain an accepted-installation-to-consumption transition, Claude accepts the patch, and a consumption verdict names a next Decision Kernel frontier without executing local artifact work. |
| veto diagnostics | Local mini-demo/proposal/implementation work is executed; consumption verdict authorizes execution without a later Decision Kernel; patch is only in memory or close record; accepted installation can still recurse to installation; product/proposal/readiness progress is claimed. |
| explanatory diagnostics | Decision Kernel validation; targeted search for `consume_installed_lesson_gate`; Claude review comments; close record. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/installed_lesson_consumption_2026_06_03/close_record.md` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Uses the accepted June 2 installation close record with recursive next frontier. |
| proxy metric promoted | PASS | Claude acceptance and search coverage certify controller state transition only. |
| missing stop condition | PASS | Stop after patch, review, consumption verdict, and close record; no mini-demo execution. |
| unfair comparison | PASS | Compares anti-recursion transition against local action and recursive governance branches. |
| hidden assumption | PASS | Requires explicit consumption verdict instead of assuming accepted installation authorizes local work. |
| stale context | PASS | Reads current master program, micro workflow, skill, memory, template, and close record. |
| artifact answerability | PASS | Patch can answer controller transition; it cannot prove product/proposal capability. |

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
docs/AIpostdoc/templates/lesson_to_controller_installation_gate_template.md
docs/AIpostdoc/reviews/lesson_to_controller_installation_gate_2026_06_02/close_record.md
```

Create:

```text
docs/AIpostdoc/templates/installed_lesson_consumption_verdict_template.md
docs/AIpostdoc/reviews/installed_lesson_consumption_2026_06_03/
```

## Required Rule

Name:

```text
Installed Lesson Consumption Anti-Recursion Rule
```

State transition:

```text
lesson_installation_gate_triggered
-> installation_patch_or_no_change_verdict
-> hostile_review_acceptance_or_valid_blocker
-> installed_lesson_consumption_verdict
-> next Decision Kernel frontier or true blocker
```

Hard rule:

```text
After a Lesson-To-Controller Installation Gate is accepted, the next frontier is not another
installation decision. It is an installed-gate consumption verdict that records whether a named
local or controller action is authorized under the installed rule. Consumption authorizes only the
next Decision Kernel frontier, not execution of the local action itself.
```

Allowed consumption verdicts:

```text
AUTHORIZED_NEXT_DECISION_KERNEL_FRONTIER
BLOCKED_PENDING_MISSING_INSTALLATION_EVIDENCE
BLOCKED_PENDING_CONTROLLER_PATCH
BLOCKED_PENDING_TRUE_EXTERNAL_BLOCKER
```

Failure labels:

```text
accepted_installation_gate_recursed_to_installation_again
consumption_verdict_missing_after_installation_acceptance
consumption_verdict_substituted_for_local_action_plan
local_action_executed_before_consumption_verdict
accepted_controller_patch_treated_as_product_progress
```

## Claude Review

Create and run a hostile Claude review prompt. Claude must try to reject before accepting and ask:

- Can an accepted Lesson-To-Controller Installation Gate still recurse to another installation
  decision?
- Can local mini-demo/proposal/implementation work run without a consumption verdict?
- Does consumption authorize only a next Decision Kernel frontier, not execution?
- Are master program, micro workflow, skill, memory, templates, and live close record patched?
- Does the patch avoid product/proposal/readiness/thesis/BGS/Snapshot overclaiming?

## Execution After Review

If Claude accepts, execute the consumption verdict for the accepted June 2 Lesson-To-Controller
gate. Do not create the mini-demo in this task. The likely authorized next frontier, if the verdict
passes, is:

```text
create_decision_plan_for_artifact_level_mini_demo_exhibit_under_installed_reader_pull_lesson
```

## Stop Condition

Stop after Decision Kernel validation, patching, hostile Claude review, installed-gate consumption
verdict, local checks, and close record. Do not create the mini-demo, rerun proposal reader-pull,
produce implementation specs, or claim product/proposal/readiness/thesis/capability progress.
