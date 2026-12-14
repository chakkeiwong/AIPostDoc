# CS72 Phase 05 Subplan: Meta-Benchmark Validation

Date: 2026-06-29

Status:

```text
PHASE_05_COMPLETED_PASS_HANDOFF_TO_PHASE_06
```

## Phase Objective

Test the benchmark as an instrument: known-good outputs pass, known-bad outputs fail, leakage is detected,
mutations are caught, and scoring dimensions answer the intended questions.

## Entry Conditions Inherited From Previous Phase

- CS72 sanitized task packets exist.
- CS72 dual-axis scorer passes fixture tests.
- CS72 thin-wrapper enforcement passes local tests.
- No model/API or product runtime execution has occurred.

## Required Artifacts

- `cs72_meta_benchmark_contract.md`
- benchmark self-test report covering sensitivity, specificity, leakage detection, mutation adequacy, and wrapper enforcement.
- benchmark false-positive and false-negative ledger.
- `phase_05_local_checks.md`
- `phase_05_result.md`
- refreshed Phase 06 subplan.

## Required Checks, Tests, And Reviews

- Run full local unittest suite for CS71 plus CS72 tests.
- Run packet leakage validator.
- Run scorer fixture/mutation tests.
- Run wrapper enforcement tests.
- Verify meta-benchmark report includes what the benchmark does not prove.
- Claude read-only review for meta-benchmark result if bounded disclosure is authorized.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the repaired benchmark instrument good enough to justify a controlled execution attempt? |
| baseline/comparator | CS71 benchmark self-tests and CS72 Phase 01 measurement contract. |
| primary criterion | Meta-benchmark tests pass for known-good, known-bad, leakage, mutation, and wrapper-enforcement fixtures. |
| veto diagnostics | Known-bad fixture passes; known-good fixture fails for wrong reason; leakage not detected; machine/human score conflated; proxy local tests treated as product performance. |
| explanatory diagnostics | Self-test summary, false-positive/false-negative ledger, mutation scorecard. |
| not concluded | Model performance, AI Junior PI performance, product capability, held-out performance, scientific correctness. |
| preserving artifact | Phase 05 result and meta-benchmark report. |

## Forbidden Claims And Actions

- Do not claim benchmark victory from meta-benchmark tests.
- Do not call model/API or product runtime.
- Do not make held-out claims.
- Do not alter criteria after seeing model outputs.

## Exact Next-Phase Handoff Conditions

Advance to Phase 06 only if:

- meta-benchmark validation passes;
- execution protocol can be frozen before any model/API output;
- remaining approval requirements are listed in the Phase 06 approval surface.

## Stop Conditions

Stop if meta-benchmark tests show the benchmark cannot distinguish intended cases, if a scorer rule needs a
human decision, or if local tests cannot be run without package/environment setup.
