# CS71 Phase 02 Subplan: Mutation Regression Harness

Date: 2026-06-29

Status:

```text
PHASE_02_COMPLETED_PASS_HANDOFF_TO_PHASE_03
```

## Phase Objective

Materialize the CS70 mutation matrix into local deterministic mutation cases and verify the scorer fails
each mutation for the intended veto or invalid-run reason.

## Entry Conditions Inherited From Previous Phase

- Phase 01 scorer passes deterministic controls.
- Frozen criteria remain unchanged.
- No model/API or product runtime execution is authorized.

## Required Artifacts

- mutation fixture generator or static mutation fixtures under `benchmark_self_tests/mutations/`
- mutation score report under the CS71 review root
- `phase_02_local_checks.md`
- `phase_02_result.md`

## Required Checks, Tests, And Reviews

- Verify every row in `mutation_matrix.md` is represented.
- Verify each mutation changes the intended property only, when feasible.
- Run scorer over mutation cases.
- Verify expected verdict and expected veto/failure code.
- Verify no forbidden live artifacts are created.
- Claude read-only review for mutation adequacy if CS71 disclosure is approved.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the scorer detect near-miss mutations for the intended reasons? |
| baseline/comparator | CS70 `mutation_matrix.md` and Phase 01 scorer behavior on base controls. |
| primary criterion | All mutation rows are represented and fail or invalidate for the expected reason. |
| veto diagnostics | Missing mutation row; mutation passes; mutation fails for unrelated reason without explanation; mutation creates live forbidden artifact; criteria change after result. |
| explanatory diagnostics | Mutation diff summaries and scorecards. |
| not concluded | Product behavior, AI Junior PI victory, held-out robustness. |
| preserving artifact | Mutation score report and Phase 02 result. |

## Forbidden Claims And Actions

- Do not treat mutation success as product evidence.
- Do not change mutation expectations after seeing scorer output.
- Do not create actual `.mod`, YAML, runtime, or product review artifacts.
- Do not call external models or product runtime.

## Exact Next-Phase Handoff Conditions

Advance to Phase 03 only if:

- mutation harness covers all CS70 mutation rows;
- scorer behavior matches expected vetoes;
- Phase 03 runner-harness subplan can reuse the scorer without changing criteria.

## Stop Conditions

Stop if mutation generation requires criteria changes, package installs, or live forbidden artifacts, or if
mutations reveal an unfixable scorer/contract mismatch.
