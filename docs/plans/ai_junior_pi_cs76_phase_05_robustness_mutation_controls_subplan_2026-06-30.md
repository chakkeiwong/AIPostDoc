# CS76 Phase 05 Subplan: Robustness And Mutation Controls

Date: 2026-06-30

## Phase Objective

Add or design robustness controls that test paraphrase drift, restart decay, missing provenance, over-helpful
side effects, and invalid early stop across the benchmark infrastructure.

## Entry Conditions Inherited From Previous Phase

- Phase 04 baseline ladder protocol accepted or blocked with documented limits.
- Robustness controls must remain local and not require product/runtime/API execution.

## Required Artifacts

- Robustness control matrix.
- Implemented local mutation fixtures/tests where safe.
- Phase 05 result/close record.
- Refreshed Phase 06 subplan.

## Required Checks, Tests, Reviews

- `python3 -m py_compile` on touched tools.
- Focused robustness tests.
- Full benchmark self-test suite.
- Claude review only if controls change promotion criteria or claim boundary.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the benchmark catch known failure modes under small variations rather than only exact seed examples? |
| baseline/comparator | Existing CS70 mutation controls and CS75 provenance/paraphrase tests. |
| primary criterion | Local robustness tests pass or a precise design/blocker explains what remains. This closes local robustness-control readiness only. |
| veto diagnostics | Mutations are too close to seeds; failures hidden by aggregate score; mutation survival promoted to benchmark victory/held-out robustness; product/runtime crossed. |
| explanatory diagnostics | Mutation coverage and failure labels. |
| not concluded | Held-out robustness or product capability. |

## Forbidden Claims Or Actions

- Do not claim held-out robustness from local mutations.
- Do not claim mutation survival as proposal-strength evidence; it is local readiness evidence only.
- Do not modify pass/fail criteria after seeing mutation results.
- Do not run product/runtime/API/package/model-file work.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS76_PHASE_05_ROBUSTNESS_CONTROLS_ACCEPTED_READY_FOR_PRODUCT_PREFLIGHT
```

or stop with:

```text
CS76_PHASE_05_ROBUSTNESS_CONTROLS_BLOCKED
```

## Stop Conditions

Stop/fail if a required mutation expected to fail passes, if aggregate scores hide veto failures, if robustness
coverage cannot be tied to the readiness map, or if work requires new model/API execution, package installs, or
changing scorer criteria after results are known.
