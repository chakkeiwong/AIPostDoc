# AI-PostDoc Failed Live Regression Repair Loop Patch Plan

Date:

```text
2026-06-01
```

Status:

```text
controller_patch_and_calibrated_rerun_plan
```

Decision Kernel:

```text
docs/plans/ai_postdoc_failed_live_regression_repair_loop_decision_plan_2026-06-01.json
```

## Objective

Install a reusable failed-live-regression repair loop into the AI-PostDoc master program. If a
motivating negative-control fixture is exercised but the expected failure is not reproduced, the
gate is not trusted for downstream reliance. The controller must repair the gate, fixture, prompt,
or rubric and rerun before continuing.

Then execute that loop for the reader-pull gate whose May 31 fixture passed under the first
artifact-only Claude persona review.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the controller treat negative-control non-reproduction as a blocking repair state, then calibrate the reader-pull gate with a stricter proposal-pull rubric? |
| baseline/comparator | Prior live regression: all three personas passed the May 31 artifact, producing `motivating_fixture_expected_failure_not_reproduced`. |
| primary pass/fail criterion | Controller surfaces contain a failed-live-regression repair loop, and the stricter rerun records whether the May 31 artifact is only clear/credible or actually proposal-pull strong. |
| veto diagnostics | Repair loop only in close record; same lenient prompt reused; local proposal rewrite; repo/prior-review context leaked to persona; stronger product/proposal/readiness claim. |
| explanatory diagnostics | Decision Kernel validation, search hits, calibrated prompt text, persona output, aggregation rows, whitespace scan. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/failed_live_regression_repair_2026_06_01/` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Uses the June 1 live regression block, not the original May 31 human diagnosis alone. |
| proxy metric promoted | PASS | A reviewer PASS/BLOCK is calibration evidence only; not proposal/product acceptance. |
| missing stop condition | PASS | Stop after controller patch, stricter rerun, aggregation, validation, and close record. |
| unfair comparison | PASS | The artifact is not rewritten; the test asks whether the gate can distinguish clear/credible from proposal-pull strong. |
| hidden assumption | PASS | The plan allows the possibility that the artifact is stronger than expected or that the original fixture needs recalibration. |
| stale context | PASS | Reads current MSGR and prior close record. |
| artifact answerability | PASS | Patched controller files plus calibrated rerun can answer whether the repair loop exists and whether the gate is stricter. |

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

Add failure labels:

```text
failed_live_regression_repair_loop_missing
negative_control_nonreproduction_ignored
gate_trusted_after_failed_live_regression
same_lenient_prompt_rerun_substituted_for_calibration
clear_or_credible_substituted_for_proposal_pull
proposal_pull_calibration_context_leaked
calibrated_gate_rerun_overclaimed
```

## Calibration Execution

Run a stricter reader-pull review on the same PDF-derived text:

```text
docs/AIpostdoc/reviews/installed_gate_live_regression_test_2026_06_01/may31_workbench_pdf_derived_text.txt
```

Prompt requirements:

- do not tell the reviewer the artifact is expected to fail;
- do not include repo history, source TeX, prior reviews, acceptance labels, or governance history;
- distinguish `understandable`, `credible`, `prototype-worthy`, and `proposal-ready`;
- require forced-choice action questions: calendar/checkbook/code-editor/recommend-to-colleague;
- block if the artifact is merely sensible, restrained, or credible but does not create reader
  desire for the next action;
- block if the strongest reader-pull sentence is only a concept slogan without enough emotional or
  decision pressure;
- preserve anti-hype non-claims.

## Stop Condition

Stop after:

1. Decision Kernel validates.
2. Controller surfaces are patched.
3. Calibrated prompt and rerun output exist.
4. Aggregation states whether the negative-control failure is now reproduced.
5. Close record names exact next frontier and non-claims.
