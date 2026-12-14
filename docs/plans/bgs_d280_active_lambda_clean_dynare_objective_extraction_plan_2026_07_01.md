# BGS D280 Active-Lambda Clean Dynare Objective Extraction Plan

Date: 2026-07-01

## Objective

Repair the D279 Dynare bridge by bypassing the crashing high-level
`estimation(...)` reporting wrapper and calling Dynare's lower-level objective
machinery on the same package-local active-lambda paper-shadow surface.

D280 does not change the D279 model. It only asks whether the D279 pydsge
likelihood at `lambda_CBL=0.149` can be matched by a clean-return Dynare
objective route.

Endpoint:

```text
D280_ACTIVE_LAMBDA_CLEAN_DYNARE_OBJECTIVE_PASS
D280_ACTIVE_LAMBDA_CLEAN_DYNARE_OBJECTIVE_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the D279 Dynare blocker a high-level teardown issue, or does the active-lambda paper-shadow surface fail the same-objective bridge? |
| baseline/comparator | D279 pydsge likelihood and prior at fixed-low active lambda; D212 lower-level Dynare objective extraction pattern. |
| primary criterion | Lower-level Dynare route exits cleanly with `info0=0`; direct likelihood is finite; absolute pydsge-Dynare likelihood residual is under the inherited D246 tolerance `1.0`. |
| veto diagnostics | missing D279 generated artifacts; lower-level initialization failure; nonzero Dynare info; nonfinite objective; likelihood residual greater than `1.0`. |
| explanatory diagnostics | direct log posterior, prior density, direct likelihood, evaluate_likelihood result, residual against pydsge, stdout/stderr fingerprints. |
| not concluded | No posterior convergence, no final BGS truth, no exact OBC validation, no headline QE/CBL replication, no paper-error claim. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d280_active_lambda_clean_dynare_objective_extraction_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D280 uses the D279 artifacts and D279 pydsge likelihood. |
| proxy drift | PASS: clean objective extraction is only a bridge preflight, not final replication. |
| hidden assumption | PASS: the lower-level route is inherited from D212 and reports both direct and `evaluate_likelihood` paths. |
| missing stop condition | PASS: pass or block is decided by clean exit, `info0`, finite objective, and residual. |
| artifact irrelevance | PASS: the output directly repairs or confirms the D279 bridge blocker. |

Audit verdict:

```text
D280_PLAN_AUDIT_PASS_CLEAN_OBJECTIVE_EXTRACTION_FOR_D279
```

## Work Order

1. Copy D279 `.mod`, data, mode file, and generated `+d279...` package.
2. Build an init-only script from the generated D279 driver, stopping before
   `dynare_estimation(var_list_)`.
3. Call lower-level Dynare objective functions with the D279 generated
   structures.
4. Compare the resulting Dynare likelihood to the D279 pydsge likelihood.
5. Write result table, phase result, node card, gap ledger, and senior-PI
   readout.

## Forbidden

- Model/YAML/data edits.
- Optimizer or posterior/MCMC.
- Treating clean objective extraction as final replication.
- Paper-error or headline replication claims.
