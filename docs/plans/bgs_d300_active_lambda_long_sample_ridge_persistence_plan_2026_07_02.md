# BGS D300 Active-Lambda Long-Sample Ridge Persistence Plan

Date: 2026-07-02

## Objective

D299 classified the active-lambda selected-surface recovery blocker as a
\(\theta\)-shock-variance ridge on the 186-quarter D298 reference paths. D300
asks whether that ridge is mainly a finite-sample artifact by repeating the
same bounded geometry classifier on longer active-lambda generated samples.

Endpoint:

```text
D300_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_PERSISTS
D300_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_SHRINKS
D300_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the D299 \(\theta\)-shock-variance ridge persist when active-lambda synthetic paths are lengthened from 186 to 372 observations? |
| baseline/comparator | D299 186-quarter classifier: combined ridge in 7 of 8 paths, max two-dimensional gain 23.669, mean increment over one-dimensional winner 7.834. |
| primary criterion | Generate 4 finite active-lambda 372-observation paths at the D296/D298 shock scale \(0.15\). Run the same one-dimensional and two-dimensional \(\theta,\sigma_i,\sigma_r\) classifier. If a combined ridge appears in at least half the paths and mean two-dimensional gain per observation is not less than half D299's mean per-observation gain, classify ridge persists. If material winners largely disappear or gains per observation shrink by more than half, classify ridge shrinks. |
| veto diagnostics | D299 missing, active-lambda setup not 46 parameters, fewer than 3 accepted long finite paths, nonfinite scale-consistent truth, or all two-dimensional rows nonfinite for any accepted path. |
| explanatory diagnostics | Long-path generation table, one-dimensional component table, two-dimensional winner/classifier table, per-observation gain comparison against D299, and boundary flags. |
| not concluded | No publication-grade known-truth recovery, no posterior convergence, no exact OBC validation, no structural QE/CBL effect-size validation, no final full-BGS validation, and no paper-error claim. |
| artifact | D300 result JSON, long-path and classifier TSVs, phase result, gap ledger, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: uses D299 ridge classifier as the comparator, not older D246/D250 surfaces. |
| sample-length artifact | PASS: explicitly compares per-observation gains between 186 and 372 samples. |
| proxy promotion | PASS: long-sample ridge shrink/persistence is diagnostic only; it cannot certify recovery or posterior validity. |
| hidden data-index mismatch | PASS: D300 creates synthetic quarterly indices for the full generated sample instead of reusing the 186-row original data index. |
| grid-chasing | PASS: uses the same \(\theta,\sigma_i,\sigma_r\) grid family as D299 with no surface edits. |
| stop condition | PASS: close with persists, shrinks, or exact blocker; do not call D293 overall complete. |

Audit verdict:

```text
D300_PLAN_AUDIT_PASS_ACTIVE_LAMBDA_LONG_SAMPLE_RIDGE_PERSISTENCE
```

## Work Order

1. Reuse package-local active-lambda inputs from D298/D299.
2. Generate four 372-observation active-lambda synthetic paths at shock scale
   \(0.15\).
3. Load each generated path with a synthetic quarterly index and fixed
   measurement covariance.
4. Evaluate scale-consistent truth, one-dimensional \(\theta,\sigma_i,\sigma_r\)
   profiles, and the D299 two-dimensional grid.
5. Compare path-level and per-observation gains against D299.
6. Write result artifacts and integrate if the selected-surface validation
   boundary changes.

## Boundary

Allowed: package-local copies, bounded pydsge simulation and likelihood/profile
evaluations, result tables, and report integration.

Forbidden: source YAML/data/model edits, Dynare model edits outside the package,
unbounded posterior/MCMC, final known-truth recovery claims, exact-OBC claims,
structural effect-size claims, or paper-error claims.
