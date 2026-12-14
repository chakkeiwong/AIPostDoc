# D446 Phase 03 Subplan: Synthetic Validation And Ridge Resolution

## Phase Objective

Close or true-block the selected-surface validation and ridge-resolution gap by
testing whether the selected or restricted surface recovers known truth under a
reviewed synthetic-data contract, or by proving that the current ridge prevents
the stronger validation claim.

## Entry Conditions

- Phase 01 has named the validation surface or restricted target.
- Phase 02 has recorded the posterior claim level and any ridge constraints.

## Required Artifacts

- `d446_phase03_synthetic_dgp_contract.md`
- `d446_phase03_ridge_diagnostic_plan.md`
- `d446_phase03_synthetic_validation_results.tsv`
- `d446_phase03_ridge_resolution_or_blocker.md`
- Runtime logs and structured outputs if diagnostics run.

## Required Checks/Tests/Reviews

- Define DGP: surface, parameters, shock scale, measurement covariance, sample
  length, seeds, and recovery criterion.
- Run zero-shock and low-amplitude sanity checks before larger tests.
- Compare pydsge and Dynare likelihoods on selected generated-data points.
- Localize ridge pressure: theta/shock variance, persistence, measurement
  error, prior boundary, or model-surface issue.
- Review validation certificate with Claude or Codex fallback.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the selected surface pass known-truth or accepted-equivalent synthetic validation, or is the ridge a genuine validation blocker? |
| Baseline/comparator | D198/D252-D255 accepted-amplitude bridge, D296-D302 active-lambda ridge diagnostics, selected Phase 01 surface. |
| Primary pass criterion | A declared synthetic validation criterion passes for the scoped surface, or a blocker certificate classifies the ridge and its falsifiers. |
| Veto diagnostics | DGP mismatch, shock-scale mismatch, measurement covariance mismatch, truth vector mismatch, likelihood parity promoted to known-truth recovery, wrong-surface validation transfer. |
| Explanatory diagnostics | Likelihood residuals, truth coverage, target gaps, ridge profile gains, train/holdout behavior, sample-length sensitivity. |
| Not concluded | Publication-grade posterior convergence, final BGS replication, exact OBC validation. |
| Artifact | Synthetic validation certificate or ridge blocker. |

## Forbidden Claims/Actions

- No blind chain extension after adverse diagnostics without a repaired
  validation standard.
- No source YAML/data/model edits.
- No promotion from implementation parity alone to scientific validity.

## Exact Next-Phase Handoff Conditions

Phase 04 may start after Phase 03 states the validation claim level for the
selected/restricted surface and records whether the ridge remains a true
blocker.

## Stop Conditions

Stop only if validation requires a senior-PI choice of a new scientific
standard, an unapproved long runtime, or five review/repair rounds fail.
