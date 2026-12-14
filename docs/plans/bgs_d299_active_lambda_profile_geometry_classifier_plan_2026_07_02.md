# BGS D299 Active-Lambda Profile Geometry Classifier Plan

Date: 2026-07-02

## Objective

D298 shows that active-lambda generated-data recovery has systematic bounded
profile winners. D299 classifies the geometry of those winners on the same
eight reference paths: is the issue mainly an interior \(\theta\) shift, a
lower shock-variance boundary, or a two-dimensional ridge involving \(\theta\)
and \(\sigma_i/\sigma_r\)?

Endpoint:

```text
D299_ACTIVE_LAMBDA_PROFILE_GEOMETRY_CLASSIFIED
D299_ACTIVE_LAMBDA_PROFILE_GEOMETRY_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | What local profile geometry explains the D298 systematic profile winners? |
| baseline/comparator | D298 eight-path winner table and profile grid. |
| primary criterion | For each D298 path, compare the best one-dimensional \(\theta\), \(\sigma_i\), and \(\sigma_r\) profiles and a bounded two-dimensional \((\theta,\sigma_i,\sigma_r)\) grid around scale-consistent truth. Classify interior \(\theta\), boundary shock-variance, or combined-ridge dominance. |
| veto diagnostics | D298 missing or not systematic, missing D298 synthetic CSVs, active-lambda setup not 46 parameters, nonfinite scale-consistent truth, or all two-dimensional rows nonfinite for any accepted path. |
| explanatory diagnostics | One-dimensional component table, two-dimensional grid/winner table, ridge-frequency table, boundary flags, incremental gain over D298 one-dimensional winner, and selected pydsge component decomposition. |
| not concluded | No publication-grade known-truth recovery, no posterior convergence, no exact OBC validation, no structural QE/CBL effect-size validation, no final full-BGS validation, and no paper-error claim. |
| artifact | D299 result JSON, component and two-dimensional profile TSVs, classifier TSV, phase result, gap ledger, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D298 same-surface active-lambda paths. |
| overclaiming profile geometry | PASS: D299 classifies local geometry only; it cannot prove recovery or identify the final model. |
| grid-chasing | PASS: the grid is limited to \(\theta\), \(\sigma_i\), and \(\sigma_r\), the dimensions already selected by D298. |
| hidden software mismatch | PASS: D296-D298 already establish selected pydsge/Dynare likelihood parity; D299 is pydsge-only geometry classification with explicit nonclaim. |
| stop condition | PASS: close with classified geometry or exact blocker; do not call D293 overall complete. |

Audit verdict:

```text
D299_PLAN_AUDIT_PASS_ACTIVE_LAMBDA_PROFILE_GEOMETRY_CLASSIFIER
```

## Work Order

1. Reuse D298 accepted synthetic CSVs and active-lambda package-local inputs.
2. Re-evaluate scale-consistent truth for each D298 path.
3. Extract one-dimensional \(\theta\), \(\sigma_i\), and \(\sigma_r\) best rows
   from the D298 grid.
4. Run a bounded two-dimensional grid combining \(\theta\) with lower
   \(\sigma_i\) and lower \(\sigma_r\).
5. Classify path-level and aggregate profile geometry.
6. Write result artifacts and integrate only if the selected-surface
   validation boundary changes.

## Boundary

Allowed: package-local copies, bounded pydsge likelihood/profile evaluations,
result tables, and report integration.

Forbidden: source YAML/data/model edits, Dynare model edits outside the package,
unbounded posterior/MCMC, final known-truth recovery claims, exact-OBC claims,
structural effect-size claims, or paper-error claims.
