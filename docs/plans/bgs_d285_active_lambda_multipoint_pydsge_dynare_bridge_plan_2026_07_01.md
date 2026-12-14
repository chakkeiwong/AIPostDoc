# BGS D285 Active-Lambda Multipoint pydsge/Dynare Bridge Plan

Date: 2026-07-01

## Objective

Strengthen the selected-surface code consistency evidence after D283 and D284.
D280 showed that the D279 active-lambda paper-shadow surface has a clean
one-point lower-level Dynare likelihood bridge. D285 asks whether the same
declared pydsge/Dynare surface remains consistent at multiple finite points
from the D282 active-lambda posterior diagnostic.

Endpoint:

```text
D285_ACTIVE_LAMBDA_MULTIPOINT_PYDSGE_DYNARE_BRIDGE_PASS
D285_ACTIVE_LAMBDA_MULTIPOINT_PYDSGE_DYNARE_BRIDGE_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the selected D279--D282 active-lambda surface have a multipoint pydsge/Dynare likelihood bridge, rather than only a one-point mode bridge? |
| baseline/comparator | D280 one-point active-lambda bridge; D282 active-lambda posterior diagnostic HDF points; D279 Dynare and pydsge local inputs. |
| primary criterion | At least three finite selected points, including the active-lambda mode and D282 best points, evaluate in both pydsge and lower-level Dynare with `info0=0`, finite direct likelihood, and absolute pydsge-Dynare likelihood residual no greater than `1.0`. |
| veto diagnostics | wrong parameter order, missing D282 HDF, nonfinite pydsge point, Dynare init/objective failure, `info0` nonzero, likelihood residual above tolerance, or claiming global implementation identity from a bounded point set. |
| explanatory diagnostics | pydsge lprior/llike/lprob, Dynare log posterior/prior/likelihood, residual, point source, `lambda_CBL`, and stdout/stderr fingerprints. |
| not concluded | No global pydsge/Dynare identity, no exact OBC validation, no publication-grade convergence, no final BGS truth, no paper-error claim. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D285 starts from D280's working lower-level Dynare route and D282 active-lambda HDF points. |
| proxy promotion | PASS: a bounded point set can strengthen selected-surface code consistency, but cannot prove global identity or final replication. |
| hidden order mismatch | PASS: D285 derives Dynare `xparam1` from the generated D279 `estimated_params` order and pydsge prior names. |
| stale OBC context | PASS: D284 still blocks exact OBC; D285 cannot reopen structural effect-size claims. |
| artifact-answer mismatch | PASS: the result is a point-by-point likelihood residual table, not a governance-only summary. |

Audit verdict:

```text
D285_PLAN_AUDIT_PASS_MULTIPOINT_SELECTED_SURFACE_BRIDGE
```

## Work Order

1. Copy D279 Dynare package-local artifacts into the D285 local directory.
2. Load the D281 active-lambda pydsge model and D282 HDF chains.
3. Select the active-lambda mode, D282 best point from each replicate, and a
   pooled coordinate-median point if finite.
4. Convert each pydsge point into Dynare `xparam1` order.
5. Evaluate pydsge likelihood and lower-level Dynare likelihood for each point.
6. Write point table, parameter-order table, manifest, result JSON, phase
   result, senior-PI readout, gap ledger update, and node card.

## Required Command

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d285_active_lambda_multipoint_pydsge_dynare_bridge_2026_07_01/run/d285_active_lambda_multipoint_pydsge_dynare_bridge.py --max-points 4
```

## Forbidden

- Source YAML/data/model/package edits.
- Optimizer, posterior, or MCMC launches.
- Treating this as exact OBC validation or final BGS replication.
- Global code-identity claims beyond the evaluated point set.
