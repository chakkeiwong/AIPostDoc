# BGS D301 Active-Lambda Train/Holdout Identification Validation Plan

Date: 2026-07-02

## Objective

D300 showed that the active-lambda \(\theta\)-shock-variance ridge persists in
longer generated samples but shrinks per observation. D301 asks whether the
ridge is merely an in-sample profile artifact or whether the winning ridge
directions also improve holdout likelihood on the second half of the same
generated samples.

Endpoint:

```text
D301_ACTIVE_LAMBDA_HOLDOUT_RIDGE_NOT_VALIDATED
D301_ACTIVE_LAMBDA_HOLDOUT_RIDGE_VALIDATED_WITH_LIMITS
D301_ACTIVE_LAMBDA_HOLDOUT_VALIDATION_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | On the D300 372-observation active-lambda generated paths, do first-half ridge winners improve second-half holdout likelihood relative to the scale-consistent generating vector? |
| baseline/comparator | Scale-consistent active-lambda truth at shock scale \(0.15\), evaluated separately on the first 186 observations and final 186 observations of each accepted D300 path. |
| primary criterion | For each D300 accepted path, evaluate scale-consistent truth, D300 full-sample winner, and the best first-half winner from the bounded D299 \(\theta,\sigma_i,\sigma_r\) grid. Classify holdout validation only if at least 3 of 4 first-half winners improve holdout log likelihood by more than 0.5 log units and the mean holdout improvement per observation is positive. Classify not validated if fewer than 3 paths pass or the mean holdout improvement per observation is not positive. |
| veto diagnostics | D300 result missing or not accepted, fewer than 3 D300 long paths, active-lambda setup not 46 parameters, split files fail to load exactly 186 observations after pydsge indexing, scale-consistent truth nonfinite on any split, or all first-half grid rows nonfinite for any path. |
| explanatory diagnostics | Train/holdout split table, candidate table, first-half grid table, path-level holdout transfer table, prior-vs-likelihood decomposition, and comparison against D300 full-sample winners. |
| not concluded | No publication-grade posterior convergence, no final known-DGP recovery certificate, no exact OBC validation, no structural QE/CBL effect-size validation, no final full-BGS surface authority, and no paper-error claim. |
| artifact | D301 result JSON, split/candidate/grid/transfer TSVs, phase result, gap ledger update, senior-PI readout, and node card. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| D300 accepted 372-observation paths | D300 package-local generated paths | Direct continuation of the current selected-surface validation frontier | If D300 generation was flawed, D301 inherits that flaw | Verify hashes, rows, and D300 verdict before running | baseline |
| 186/186 split | Original BGS data window and D297/D299 pydsge loader length | Keeps each split comparable to the original active-lambda synthetic diagnostics | Date/index handling can silently drop observations | Load each split and assert exactly 186 pydsge rows | reviewed diagnostic choice |
| D299 bounded grid | D299/D300 ridge classifier | Tests the exact ridge directions already implicated without widening the search | Grid can miss a nearby true ridge or overstate boundary evidence | Record boundary flags and nonclaim; do not promote to posterior proof | hypothesis test |
| Log likelihood as holdout transfer criterion | Recovery/identification logic | Holdout likelihood is less contaminated by prior preference than log posterior | Likelihood still depends on fixed measurement covariance and surface assumptions | Report prior and posterior decomposition separately | reviewed diagnostic choice |
| 0.5 log-unit material threshold | D297-D300 material threshold | Maintains continuity with prior diagnostics | Threshold is not a publication-grade Bayes-factor rule | Report raw per-observation gains and path count | diagnostic threshold |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: compares against scale-consistent generated truth on the same active-lambda surface and the same split data. |
| proxy metric promoted | PASS: holdout likelihood transfer can only validate or reject this ridge diagnostic; it cannot certify the final BGS model. |
| stale context | PASS: uses D300 result and long-sample files after D293 was refreshed through D300. |
| environment mismatch | PASS: uses the same `bgs-pydsge-py38` environment and package-local active-lambda YAML/MOD/mode inputs. |
| hidden data split mismatch | PASS: writes split CSVs and asserts 186 loaded observations for both train and holdout. |
| command artifact mismatch | PASS: required TSVs directly answer whether first-half winners transfer to holdout likelihood. |
| missing stop conditions | PASS: stop with validated, not validated, or blocked; do not call D293 overall complete. |

Audit verdict:

```text
D301_PLAN_AUDIT_PASS_ACTIVE_LAMBDA_TRAIN_HOLDOUT_IDENTIFICATION_VALIDATION
```

## Work Order

1. Copy D300 package-local active-lambda inputs and accepted long synthetic
   paths into the D301 package.
2. Split each accepted D300 long path into first-half and second-half CSV files
   that each load as 186 observations under the existing pydsge loader.
3. For each path, evaluate scale-consistent truth and D300 full-sample winner
   on both splits.
4. Search the bounded D299 \(\theta,\sigma_i,\sigma_r\) grid on the first half
   using log likelihood as the primary criterion.
5. Evaluate each first-half winner on the holdout half and classify holdout
   transfer.
6. Write result artifacts and integrate the outcome into the final report and
   D293 gate matrix.

## Boundary

Allowed: package-local copies, bounded pydsge likelihood/profile evaluations,
result tables, report integration, and D293 gate-matrix update.

Forbidden: source YAML/data/model edits, unbounded posterior/MCMC, Dynare source
edits outside the package, final BGS truth claims, paper-error claims, exact-OBC
claims, or structural QE/CBL effect-size claims.
