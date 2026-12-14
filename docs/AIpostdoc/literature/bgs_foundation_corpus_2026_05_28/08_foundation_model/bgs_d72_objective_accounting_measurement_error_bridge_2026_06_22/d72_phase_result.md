# D72 Phase Result

Date: 2026-06-22

Verdict:

```text
D72_CLOSED_PASS_WITH_SPLIT_VERDICT
D72_D63_OBJECTIVE_GAP_NEARLY_BRIDGED_BY_LIK_INIT_1_OR_3
D72_D64_REMAINS_UNRESOLVED_FILTER_STATE_SPACE_OR_MEASUREMENT_ACCOUNTING_MISMATCH
D72_NO_OVERALL_BGS_GOAL_COMPLETION
```

## Question

D72 asked what explains the remaining 24-26 log-probability-unit gap between
the D71 best pydsge frontier and the package-local Dynare finite-family
candidates.

The D71 baseline was:

```text
187 rows, 1973-04-01 to 2019-10-01
pydsge linear=True KalmanFilter
QE author-script filter.R scaling for FFR, CB_Bonds_10Y, CB_Loans, and CBL
```

## Evidence

Primary scripts and tables:

```text
run/d72_objective_accounting_bridge.py
run/d72_best_frontier_component_recompute.tsv
run/d72_dynare_prior_probe.tsv
run/d72_gap_accounting_hypotheses.tsv
run/d72_likinit_variant_summary.tsv
run/d72_build_and_run_likinit_variants.py
```

The accounting recompute passed for both D63 and D64: complete 43-parameter
projection, 187 pydsge rows, finite pydsge components, finite Dynare objective
witnesses, and no source YAML/data/model edits.

## Main Findings

### D63

At the D71/D72 pydsge frontier:

```text
pydsge lprob = -1330.7545293264704
Dynare logpo2 max under original lik_init=2 = -1354.700353071093
raw residual = 23.945823744622658
```

The prior-density translation is not the main explanation:

```text
pydsge prior = -35.799287838597486
Dynare prior = -37.7491607289722
prior difference = 1.9498728903747136
```

The no-MCMC Dynare initialization variants are decisive:

```text
Dynare lik_init=1 = -1331.0771
Dynare lik_init=2 = -1354.647
Dynare lik_init=3 = -1331.0771
```

Thus D63 is nearly bridged by the Dynare Kalman initialization contract:

```text
pydsge lprob - Dynare lik_init=1 initial objective = 0.3225706735297
```

D63 should no longer be treated as a broad model-equation mismatch on the
current evidence. It is a near-match diagnostic, not an equivalence certificate.

### D64

At the D71/D72 pydsge frontier:

```text
pydsge lprob = -1112.8903538223078
Dynare logpo2 max under original lik_init=2 = -1138.6772448908148
raw residual = 25.786891068506975
```

Prior translation again explains only about two log units:

```text
pydsge prior = -44.776281097602435
Dynare prior = -46.9567260038699
prior difference = 2.180444906267468
```

The no-MCMC Dynare initialization variants do not bridge D64:

```text
Dynare lik_init=1 = -1083.3226
Dynare lik_init=2 = -1138.6238
Dynare lik_init=3 = -1083.3226
```

So D64 lies between the two Dynare initialization objectives:

```text
pydsge lprob - Dynare lik_init=2 = 25.7334461777
pydsge lprob - Dynare lik_init=1 = -29.5677538223
```

That pattern is candidate-specific. The next debugging frontier is not a broad
pydsge-Dynare gap but the D64-specific state-space, measurement, and objective
accounting difference caused by the D64 active/fixed surface.

## Nonclaims

D72 does not establish:

```text
final BGS truth
full 54-parameter active model
posterior validity or convergence
pydsge-Dynare equivalence
shock extraction readiness
counterfactual readiness
QE or CBL headline replication
```

## Next Frontier

Proceed to:

```text
BGS_D73_D64_FILTER_STATE_SPACE_AND_MEASUREMENT_ACCOUNTING_REPAIR
```

D73 should use D63 as the control case and ask why the initialization-accounting
bridge that nearly closes D63 fails for D64. The first targets are D63-vs-D64
state-space matrices, observable loading, shock covariance, pydsge filter
initialization surfaces, Dynare `oo_.dr`/`M_` structures, and the active
`pac`/`theta` versus active `phi_y`/`LEV` surface difference.
