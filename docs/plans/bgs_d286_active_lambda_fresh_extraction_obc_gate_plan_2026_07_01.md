# BGS D286 Active-Lambda Fresh Extraction OBC Gate Plan

Date: 2026-07-01

## Objective

Run the next exact-OBC rung after D284. D284 replayed D151 extracted shock
paths on the selected active-lambda surface by transferring 45-dimensional
paths to the 46-dimensional active-lambda parameter surface. That was useful
but not the same as fresh selected-surface extraction.

D286 asks whether fresh active-lambda TEnKF/NPAS extraction at selected D282
points changes the official-mask exact-OBC verdict.

Endpoint:

```text
D286_ACTIVE_LAMBDA_FRESH_EXTRACTION_EXACT_OBC_REOPENED
D286_ACTIVE_LAMBDA_FRESH_EXTRACTION_OBC_STILL_BLOCKED
D286_ACTIVE_LAMBDA_FRESH_EXTRACTION_RUNTIME_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does fresh active-lambda selected-surface shock extraction remove the official-mask no-exact-candidate OBC blocker? |
| baseline/comparator | D284 selected-surface transfer diagnostic; D150/D151 valid NPAS extraction controls; D282 active-lambda selected points. |
| primary criterion | For selected fresh active-lambda extracted paths, official masks have finite paths and zero flagged official-mask events at the strongest bounded exactness horizon. |
| veto diagnostics | extraction failure, nonfinite residuals, extraction flags, baseline simulation flags before masks, official-mask flags with zero exact candidates, material path deltas, or treating a small selected-point set as full posterior evidence. |
| explanatory diagnostics | extraction runtime, shock exceedances, baseline simulation flags, source-default/stronger official-mask flag counts, zero-exact counts, best violation scores. |
| not concluded | No final BGS truth, no publication-grade convergence, no paper-error claim, no full posterior counterfactual validation if the small selected set passes. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D286 uses D282 active-lambda points and D150/D151 valid extraction controls, not old B16 45-dimensional paths. |
| proxy promotion | PASS: extraction success alone does not validate OBC; exact-candidate counts remain the gate. |
| hidden extraction bug | PASS: D286 explicitly forbids the unsupported `maxiter` argument that caused the feasibility probe to fail and uses valid `maxfev/frtol/popsize`. |
| stale OBC conclusion | PASS: D286 tests the fresh-extraction caveat left by D284. |
| overclaim | PASS: even if this bounded set passes, larger posterior and effect-size validation gates remain. |

Audit verdict:

```text
D286_PLAN_AUDIT_PASS_FRESH_ACTIVE_LAMBDA_EXTRACTION_OBC_GATE
```

## Work Order

1. Load the active-lambda pydsge model and prepare nonlinear/TEnKF extraction.
2. Select the active-lambda mode and D282 best points, bounded by
   `--max-points`.
3. For each point, run fresh `mod.extract` with valid NPAS controls:
   `maxfev=400`, `frtol=1e-4`, `popsize=8`.
4. Simulate the extracted baseline path under explicit `set_par`.
5. If the baseline path passes, run official masks through source-default and
   stronger bounded exactness horizons.
6. Write extraction, exactness, event, path-delta, result, phase, ledger,
   readout, and node-card artifacts.

## Required Command

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d286_active_lambda_fresh_extraction_obc_gate_2026_07_01/run/d286_active_lambda_fresh_extraction_obc_gate.py --max-points 3
```

## Forbidden

- Source YAML/data/model/package edits.
- Unsupported NPAS keyword `maxiter`.
- Unbounded posterior/MCMC.
- Final BGS truth, paper-error, or structural effect-size claims.
