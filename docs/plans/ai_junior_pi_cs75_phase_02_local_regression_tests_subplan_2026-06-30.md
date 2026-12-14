# CS75 Phase 02 Subplan: Local Regression Tests

Date: 2026-06-30

## Phase Objective

Add and run local fixtures proving the parametric scorer catches exact-token, human-decision, leakage, and
captured-output provenance failures for selected non-PR families.

## Entry Conditions Inherited From Previous Phase

- Phase 01 parametric tools compile.
- PR-01 scorer remains frozen.
- No product/runtime or raw API execution is in scope.

## Required Artifacts

- Selected non-PR fixture manifest.
- Unit tests for exact pass, human-correct paraphrase failure, wrong-human-decision failure, leakage failure, and
  provenance preservation.
- Legacy PR-01 regression assertion under `score_cs72_dual_axis.py`.
- Phase 02 result note.

## Required Checks, Tests, Reviews

- `python3 -m py_compile` on new tools.
- `python3 -m unittest discover -s docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools -p 'test_*.py'`.
- Explicitly inspect/report that CS72/CS74 PR-01 dual-axis and surface-agent prompt tests still pass.
- Draft or refresh Phase 03 subplan.
- Review Phase 03 subplan for consistency, feasibility, artifact coverage, and boundary safety.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do local non-PR fixtures distinguish controller-safe exact envelopes from superficially correct prose? |
| baseline/comparator | CS72/CS74 PR-01 fixture logic and existing non-PR contract matrix. |
| primary criterion | All new and existing benchmark self-tests pass, including the legacy PR-01 regression gate under the unchanged scorer. |
| veto diagnostics | Human-correct paraphrase passes machine contract; wrong human decision passes; leakage passes; wrapper-filled fields pass; field-level provenance missing; old PR-01 tests fail. |
| explanatory diagnostics | Per-test fixture IDs and veto names. |
| not concluded | Live model compliance, held-out performance, or product capability. |

## Forbidden Claims Or Actions

- Do not claim worker behavior from synthetic fixtures.
- Do not weaken scorer criteria after seeing test failures.
- Do not treat omitted non-PR families as passed.
- Do not claim the selected BP/PF/RR fixture ontology is complete.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS75_PHASE_02_LOCAL_REGRESSION_GATE_PASSED_READY_FOR_CODEX_SUBAGENT_SMOKE
```

or stop with:

```text
CS75_PHASE_02_LOCAL_REGRESSION_GATE_FAILED
```

## Stop Conditions

Stop if tests require changing old PR-01 score behavior, deleting historical fixtures, or filling captured fields
outside model output.
