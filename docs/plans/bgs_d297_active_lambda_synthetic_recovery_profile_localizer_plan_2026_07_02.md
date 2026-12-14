# BGS D297 Active-Lambda Synthetic Recovery/Profile Localizer Plan

Date: 2026-07-02

## Objective

Localize the remaining selected-surface validation blocker after D296. D296
shows that active-lambda pydsge and Dynare evaluate the same generated-data
likelihood object on one zero-shock and two nonzero synthetic paths. D297 asks
whether the active-lambda generating vector is locally recovered on those
paths, or whether bounded nearby/profile points beat it in a way that must be
classified before any posterior-recovery claim.

Endpoint:

```text
D297_ACTIVE_LAMBDA_RECOVERY_PROFILE_NO_MATERIAL_WINNER
D297_ACTIVE_LAMBDA_RECOVERY_PROFILE_GEOMETRY_OPEN
D297_ACTIVE_LAMBDA_RECOVERY_PROFILE_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | On the D296 active-lambda generated-data paths, do bounded local/profile candidates beat the declared generating vector? |
| baseline/comparator | D296 active-lambda synthetic parity pass, D250/D255 finite-sample profile-geometry precedent, and the active-lambda mode vector. |
| primary criterion | For the two nonzero D296 paths, compare full-sigma truth, scale-consistent shock truth, and bounded profile points. If the best profile point beats scale-consistent truth by no more than 0.5 posterior units, classify as no material local winner. Otherwise classify recovery/profile geometry open and name the winning dimensions. |
| veto diagnostics | D296 not passed, active parameter count not 46, synthetic CSV missing or wrong length, nonfinite truth evaluation, all profile rows nonfinite, or selected pydsge/Dynare replay fails on truth/winners. |
| explanatory diagnostics | Profile grid, profile winners, truth comparison table, selected Dynare replay residuals, winner dimension family, and per-observation winner gains. |
| not concluded | No publication-grade known-truth recovery, no posterior convergence, no final full-BGS validation, no exact OBC validation, no structural QE/CBL effect-size validation, and no paper-error claim. |
| artifact | D297 result JSON, profile grid/winner TSVs, selected replay TSV, phase result, gap ledger update, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from active-lambda D296 paths, not D246 predecessor paths. |
| repeated D250 confusion | PASS: D297 explicitly evaluates both full-sigma truth and scale-consistent shock truth. |
| proxy promotion | PASS: profile localization is not posterior recovery and cannot close final BGS validation. |
| unfair comparison | PASS: compare against bounded fractional profile points and report per-observation gains. |
| hidden object mismatch | PASS: selected truth/winner points receive Dynare replay using D296 lower-level objective accounting. |
| stop condition | PASS: close with no-material-winner, geometry-open, or exact blocker; do not call D293 overall complete. |

Audit verdict:

```text
D297_PLAN_AUDIT_PASS_ACTIVE_LAMBDA_RECOVERY_PROFILE_LOCALIZER
```

## Default And Assumption Audit

| default | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| profile parameters | D250 profile precedent plus active-lambda dimensions | concentrates on shock variances and major policy/steady-state parameters | misses a winner outside the profile grid | nonclaim that this is bounded localizer only | baseline |
| profile fractions | D250 grid | comparable bounded local perturbations | grid too narrow or too coarse | report winner at boundary and next-frontier expansion | baseline |
| 0.5 posterior-unit materiality | D250 recovery gate | small finite-sample differences should not be overread | too permissive for publication-grade recovery | use only for localizer classification, not final recovery | convenience threshold |
| Dynare replay subset | selected truth and winners only | bounded runtime while checking object parity at consequential points | misses replay mismatch elsewhere | D296 already checked all generated paths at truth | reviewed default |

## Work Order

1. Reuse D296 package-local active-lambda YAML, data, mode, Dynare mod, and
   synthetic CSVs.
2. Load each D296 nonzero path in pydsge with the D296 fixed measurement
   covariance contract.
3. Evaluate full-sigma truth and scale-consistent shock truth.
4. Evaluate bounded one-dimensional profile points around scale-consistent
   truth.
5. Select winner rows and classify dimensions.
6. Replay selected truth/winner points in Dynare using the lower-level
   objective route from D296.
7. Write result artifacts and, if evidence changes the committee boundary,
   integrate into D293/report after the run.

## Boundary

Allowed: package-local copies, bounded pydsge likelihood evaluations, bounded
Dynare selected-point replay, result tables, and report integration.

Forbidden: source YAML/data/model edits, unbounded posterior/MCMC, final
known-truth recovery claims, exact-OBC claims, structural effect-size claims,
or paper-error claims.
