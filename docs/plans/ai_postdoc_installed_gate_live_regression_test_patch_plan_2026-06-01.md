# AI-PostDoc Installed Gate Live Regression Test Patch Plan

Date:

```text
2026-06-01
```

Status:

```text
controller_patch_and_live_regression_execution_plan
```

Decision Kernel:

```text
docs/plans/ai_postdoc_installed_gate_live_regression_test_decision_plan_2026-06-01.json
```

## Objective

Install a light reusable rule: when the AI-PostDoc controller adds or repairs a gate to prevent a
recorded failure, installation is incomplete until the gate is exercised on its motivating
regression fixture or a precise no-fixture blocker is recorded.

Then execute that rule immediately for the Persuasive Proposal / Reader Pull Gate by running it on
the May 31 prologue-led Workbench PDF, the known dry-understandable proposal-class fixture.

This is controller repair and gate-regression evidence only. It must not rewrite the proposal,
create a new PDF, produce an implementation spec, or claim product/proposal/readiness/thesis/BGS
progress.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the master program be repaired so newly installed gates are live-tested against the failure they were created to prevent, and can the reader-pull gate be exercised on the May 31 fixture now? |
| baseline/comparator | Current state: reader-pull gate installed, but `run_installed_reader_pull_gate_on_paired_regression_test_or_real_proposal_class_artifact` lives only in the May 31 close record. |
| primary pass/fail criterion | Controller surfaces require installed-gate live regression, and the May 31 artifact receives a recorded `persuasive_proposal_reader_pull_review` verdict under artifact-only persona prompts. |
| veto diagnostics | Rule appears only in a side note; no master-program or skill authority; no live May 31 verdict; persona prompts include repo history, source TeX, prior reviews, or expected verdict; result claims proposal/product/readiness acceptance. |
| explanatory diagnostics | Decision Kernel validation, search hits for the new rule/failure labels, PDF-derived text provenance, persona outputs, aggregation rows, no-trailing-whitespace scan. |
| non-conclusions | No proposal acceptance, product acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | Live regression package under `docs/AIpostdoc/reviews/installed_gate_live_regression_test_2026_06_01/`. |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Baseline is the May 31 reader-pull gate close record where the next frontier was not a master-program phase. |
| proxy metric promoted | PASS | Search hits and template existence are explanatory; the primary criterion requires live fixture execution. |
| missing stop condition | PASS | Stop only after validation, controller patch, live reader-pull verdict or true review blocker, and close record. |
| unfair comparison | PASS | The live test asks whether the artifact passes proposal reader-pull, not whether the product idea is correct or implemented. |
| hidden assumption | PASS | The May 31 PDF is explicitly the motivating dry-understandable fixture already recorded in the controller. |
| stale context | PASS | Uses the installed common-sense PASS and reader-pull gate from May 31. |
| artifact answerability | PASS | Patched controller files plus live review artifacts can answer whether installation now requires behavior evidence. |

Audit verdict:

```text
PASS_TO_EXECUTION
```

## Patch Scope

Patch these surfaces:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/installed_gate_live_regression_template.md
```

Required failure labels:

```text
installed_gate_live_regression_missing
controller_rule_installed_without_exercised_fixture
motivating_fixture_not_tested
motivating_fixture_expected_failure_not_reproduced
template_presence_substituted_for_live_gate_behavior
live_gate_test_context_leaked
live_gate_regression_overclaimed
```

## Execution Scope

Run the installed reader-pull gate on:

```text
docs/AIpostdoc/design/ai_postdoc_workbench_prologue_led_product_body_2026_05_31/ai_postdoc_workbench_prologue_led_product_body_2026_05_31.pdf
```

Use PDF-derived text only for fresh persona prompts. Do not include repo history, source TeX, prior
reviews, common-sense PASS details, governance context, acceptance labels, or the expected fixture
verdict in persona prompts.

Required personas:

```text
skeptical decision-maker
practical builder/funder
hostile anti-hype reviewer
```

The aggregation may cite the existing common-sense rendered-artifact PASS as the prerequisite, but
the persona prompts must not.

## Stop Condition

Stop when:

1. Decision Kernel JSON validates.
2. Patch plan exists with evidence contract and skeptical audit.
3. Controller surfaces and template are patched.
4. The May 31 reader-pull live regression verdict is recorded, or a true review-unavailable
   blocker is recorded.
5. Validation/search/whitespace checks pass.
6. Close record names the exact next frontier and non-claims.
