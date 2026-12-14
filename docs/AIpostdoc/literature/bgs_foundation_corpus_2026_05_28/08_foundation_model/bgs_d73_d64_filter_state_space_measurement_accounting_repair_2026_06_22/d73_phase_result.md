# BGS D73 Phase Result

Date: 2026-06-22

Plan:
`docs/plans/bgs_d73_d64_filter_state_space_measurement_accounting_repair_plan_2026_06_22.md`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d73_d64_filter_state_space_measurement_accounting_repair_2026_06_22/`

## Verdict

```text
D73_CLOSED_PASS_D64_OBJECTIVE_MISMATCH_RESOLVED_TO_MEASUREMENT_COVARIANCE_AND_PRIOR_NORMALIZATION
D73_CALIBRATED_H_LIKINIT1_BRIDGES_D63_AND_D64_LIKELIHOODS_TO_SUB_LOG_UNIT
D73_D64_NOT_A_MODEL_EQUATION_FAILURE_ON_CURRENT_OBJECTIVE_ACCOUNTING_EVIDENCE
D73_NO_OVERALL_BGS_GOAL_COMPLETION
```

D73 resolved the D72 split verdict. The large D64 pydsge-Dynare objective
residual was not primarily an active `pac`/`theta` model-equation failure. It
was mostly a measurement-covariance/accounting mismatch: pydsge's current best
parity frontier uses a nonzero QE-author-script `filter.R`, while the earlier
Dynare candidates had `M_.H=0`.

The mode-preserving calibrated measurement covariance probe shows:

```text
D63 pydsge lprob                                = -1330.7545293264704
D63 Dynare calibrated-H lik_init=1 objective     = -1332.9666
D63 posterior residual                           =  2.212070673529524
D63 likelihood residual after subtracting priors =  0.2621977831549884

D64 pydsge lprob                                = -1112.8903538223078
D64 Dynare calibrated-H lik_init=1 objective     = -1115.2925
D64 posterior residual                           =  2.402146177692202
D64 likelihood residual after subtracting priors =  0.221701271424763
```

The remaining 2.2-2.4 posterior-objective units match the already-measured
pydsge-vs-Dynare prior-density normalization gap:

```text
D63 pydsge prior minus Dynare prior = 1.949872890374714
D64 pydsge prior minus Dynare prior = 2.180444906267468
```

## Evidence

Primary accounting table:
`run/d73_calibrated_H_bridge_accounting.tsv`

Mode-preserving calibrated-H variants:
`run/d73_calibrated_H_variant_summary.tsv`

Earlier negative measurement-error parameter probe:
`run/d73_initialization_measurement_variant_summary.tsv`

D63/D64 state-space and surface diagnostics:

- `run/d73_likinit_accounting.tsv`
- `run/d73_mismatch_classification.tsv`
- `run/d73_key_parameter_delta.tsv`
- `run/d73_pydsge_state_space_signature.tsv`
- `run/d73_dynare_structure_signature.tsv`

Node cards:

- `node_cards/d73_node_001_initialization_measurement_covariance_probe.md`
- `node_cards/d73_node_002_calibrated_H_mode_preserving_probe.md`

## What Was Repaired

The first D73 measurement-error attempt added rows such as
`stderr GDP, <value>;` inside `estimated_params`. Dynare parsed these rows, but
runtime blocked because the Bayesian estimated-parameter structure changed
without matching priors and without matching the existing 43-row mode files.
That route is rejected as a bridge.

D73 then tested two calibrated, mode-preserving routes:

1. `shocks; var <observable>; stderr <sqrt(R)>; end;`
2. package-local generated-driver injection of `M_.H = diag(pydsge filter.R)`
   before `dynare_estimation`.

Both routes produced identical initial objectives for the matched candidates.
The calibrated-H result files confirm `estim_params_.nvx=11`,
`estim_params_.np=32`, `estim_params_.nvn=0`, and `M_.H` is an 11-by-11 matrix
with diagonal sum `0.2443562535522191`. Thus the calibrated-H probe preserves
the existing 43-row mode dimension.

## Remaining Gaps

This phase does not certify final BGS truth, posterior validity, convergence,
shock extraction, counterfactual readiness, or unique full 54-parameter BGS
replication.

Remaining scientific/model-selection gaps are inherited from D63-D66:

- active `lamb_cbl` remains a source-backed boundary/identification blocker;
- D63 and D64 remain two finite/mechanics-passing restricted candidate families;
- full active 54-parameter surface is not finite/PD;
- posterior/MCMC convergence has not been authorized or established;
- calibrated measurement covariance must be folded into the final package-local
  code/report rather than left as a diagnostic sidecar.

## Next Frontier

```text
BGS_D74_FINAL_MATCHED_FINITE_FAMILY_CODE_AND_REPORT
```

D74 should assemble the current endpoint: package-local runnable Dynare
candidate code with calibrated observable measurement covariance, a pydsge-Dynare
objective-accounting certificate, and a senior-PI-readable final resolved-or-
blocked report. It must not restart broad model search.
