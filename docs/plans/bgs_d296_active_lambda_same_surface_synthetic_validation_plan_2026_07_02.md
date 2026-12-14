# BGS D296 Active-Lambda Same-Surface Synthetic Validation Plan

Date: 2026-07-02

## Objective

Run a bounded generated-data validation preflight on the live active-lambda
paper-shadow surface. The purpose is to test whether the D285 active-lambda
pydsge object and its package-local Dynare replay evaluate the same synthetic
likelihood object on generated data from the same active-lambda parameter
vector.

Endpoint:

```text
D296_ACTIVE_LAMBDA_SYNTHETIC_PARITY_PASS_RECOVERY_STILL_OPEN
D296_ACTIVE_LAMBDA_SYNTHETIC_PARITY_FAIL
D296_ACTIVE_LAMBDA_SYNTHETIC_VALIDATION_BLOCKED
```

This phase can narrow the selected-surface validation blocker. It cannot close
final BGS replication by itself.

## Evidence Contract

| field | contract |
| --- | --- |
| question | On the live active-lambda paper-shadow surface, do pydsge and Dynare evaluate the same generated-data likelihood object at the generating vector? |
| baseline/comparator | D285 active-lambda four-point pydsge--Dynare bridge, D295 transfer audit, and the D255 accepted-equivalent synthetic standard as a precedent only. |
| primary criterion | At least one zero-shock and two finite nonzero active-lambda synthetic paths are generated package-locally, evaluated in pydsge with the Dynare fixed measurement covariance, replayed in Dynare with the same data window and mode vector, and have worst absolute likelihood residual at or below 1 log unit. |
| veto diagnostics | Wrong active-lambda surface, active parameter count not 46, unresolved Dynare/pydsge parameter order, nonfinite synthetic path, Dynare prior dimension not 46, Dynare replay failure, or residual above tolerance. |
| explanatory diagnostics | Shock-scale ladder, shock-to-sigma mapping, observable summaries, pydsge component accounting, Dynare prior/accounting rows, and generated-data file hashes. |
| not concluded | No posterior recovery, no publication-grade convergence, no exact OBC validation, no structural QE/CBL effect-size validation, no final full-BGS model recovery, and no paper-error claim. |
| artifact | D296 result JSON, TSV diagnostics, phase result, gap ledger update, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D296 starts from D285/D295 active-lambda, not D246 predecessor evidence. |
| proxy promotion | PASS: synthetic parity at the truth is not posterior recovery or paper replication. |
| hidden assumption | PASS: shock scale is declared before runtime and every accepted path records the shock-to-sigma mapping. |
| stale context | PASS: D295 says D246 validation does not transfer; D296 creates active-lambda same-surface evidence. |
| environment mismatch | PASS: runner records Python executable/prefix and uses package-local copies of D285 YAML/data/mode/mod/runtime files. |
| artifact irrelevance | PASS: artifacts directly answer generated-data pydsge--Dynare likelihood parity and declare nonclaims. |
| stop condition | PASS: stop with pass, parity fail, or exact blocker; do not call the overall D293 goal complete. |

Audit verdict:

```text
D296_PLAN_AUDIT_PASS_ACTIVE_LAMBDA_SYNTHETIC_VALIDATION
```

## Default And Assumption Audit

| default | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| active-lambda surface | D283/D285/D295 | live restricted surface-of-record | D246 evidence accidentally reused | require D285 YAML/data/mode/mod and 46 active parameters | reviewed default |
| likelihood tolerance 1 log unit | D285 and D248--D249 bridge practice | same tolerance used for prior same-object bridges | hides material likelihood mismatch | report exact residuals and classify above tolerance as fail | reviewed default |
| shock-scale ladder 0.15, 0.10, 0.05, 0.02, 0.01 | D249/D255 accepted-equivalent precedent | starts with accepted finite D246 scale, falls back only to obtain finite paths | active-lambda feasible only at tiny shocks | record selected scale and do not claim full-amplitude validation | baseline |
| fixed measurement covariance from Dynare mod | D248/D249 residual repair | makes pydsge likelihood object match Dynare measurement-error contract | default pydsge R would create false discrepancy | TSV compares fixed-R diagonal by observable | reviewed default |
| no posterior recovery in D296 | D295 next protocol split | keeps bounded preflight separate from publication-grade recovery | overclaims validation | nonclaim in result and report patch | reviewed default |

## Work Order

1. Copy D285 active-lambda YAML, BGS data, mode file, Dynare mod, and generated
   runtime folder into the D296 package.
2. Build the active-lambda pydsge model with the D281/D285 setup path.
3. Confirm the active parameter count is 46 and `lamb_cbl` is active.
4. Generate one zero-shock and two nonzero synthetic paths from the active
   lambda mode vector, with declared shock-scale ladder.
5. Evaluate pydsge likelihood at the generating vector using the fixed Dynare
   measurement covariance.
6. Replay each synthetic CSV in Dynare using the same active-lambda mode vector
   and extract the lower-level likelihood and prior.
7. Write pass/fail diagnostics, phase result, gap ledger update, and senior-PI
   readout.
8. If the phase changes the selected-surface validation boundary, patch the
   committee report and D293 gate matrix in a separate integration step.

## Boundary

Allowed: package-local copies, generated synthetic CSVs, package-local `.mod`
replays, bounded pydsge/Dynare objective diagnostics, and report integration if
the evidence changes a committee gate.

Forbidden: source YAML/data/model edits, unbounded posterior/MCMC, shock
extraction/counterfactuals, final BGS truth claims, and paper-error claims.
