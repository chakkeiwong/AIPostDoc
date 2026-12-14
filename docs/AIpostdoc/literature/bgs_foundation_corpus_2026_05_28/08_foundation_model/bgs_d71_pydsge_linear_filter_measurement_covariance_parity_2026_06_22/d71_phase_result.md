# D71 Pydsge Linear-Filter And Measurement-Covariance Parity Result

Date: 2026-06-22

Plan:
`docs/plans/bgs_d71_pydsge_linear_filter_measurement_covariance_parity_plan_2026_06_22.md`

## Verdict

```text
D71_FILTER_COVARIANCE_SMALL_GAP_CANDIDATE_NEEDS_REVIEW
D71_KALMAN_QE_SCRIPT_COVARIANCE_IS_CURRENT_BEST_PARITY_FRONTIER
D71_NO_PYDSGE_DYNARE_EQUIVALENCE_CLAIM
```

D71 found that most of the D70 pydsge-Dynare log-kernel gap is explained by
filter and measurement-covariance semantics. The default D68-D70 pydsge route
used a reduced-form `TEnKF` likelihood with only FFR covariance scaled. The
closest pydsge analogue to Dynare is the pydsge `linear=True` KalmanFilter path.
When that Kalman path is combined with the downloaded QE author-script
measurement covariance scaling, the absolute `lprob` gaps shrink from hundreds
to roughly 24-26 log-prob units.

This is a strong next-direction result, not an equivalence certificate.

## Source Evidence

The full-sample author-style script scales only FFR in `filter.R`.

The downloaded QE author script scales FFR, `CB_Bonds_10Y`, `CB_Loans`, and
`CBL` in `filter.R`. D71 used this second script as a source-backed covariance
variant because the D63/D64 candidates include QE observables.

The Dynare candidates contain:

| item | D63 | D64 |
| --- | ---: | ---: |
| `varobs` count | 11 | 11 |
| structural shock stderr rows in `estimated_params` | 11 | 11 |
| estimated measurement-error rows | 0 | 0 |
| `first_obs` | 1 | 1 |
| `nobs` | 187 | 187 |
| `lik_init` | 2 | 2 |
| `prefilter` | 0 | 0 |

So D71 did not find explicit Dynare measurement-error priors corresponding to
pydsge `filter.R`.

## Component Evidence

Best source-backed pydsge parity variant:

```text
variant_id = kalman_qe_script_R_187
window = 1973-04-01 to 2019-10-01
filter = pydsge KalmanFilter via linear=True
covariance = downloaded QE script filter.R scaling for FFR, CB_Bonds_10Y, CB_Loans, CBL
```

| component | D63 | D64 |
| --- | ---: | ---: |
| Dynare MH `logpo2` max | -1354.700353071093 | -1138.6772448908148 |
| pydsge `lprior` | -35.799287838597486 | -44.776281097602435 |
| pydsge `llike` | -1294.9552414878729 | -1068.1140727247055 |
| pydsge `lprob` | -1330.7545293264704 | -1112.8903538223078 |
| `pydsge_lprob - Dynare_logpo2_max` | 23.945823744622658 | 25.786891068506975 |
| absolute `lprob` gap | 23.945823744622658 | 25.786891068506975 |

For comparison, the D70 repaired 187-row TEnKF author-covariance gaps were:

| component | D63 | D64 |
| --- | ---: | ---: |
| absolute `lprob` gap | 432.2535653932855 | 320.7283403177248 |

## Interpretation

D71 changes the leading hypothesis. The remaining gap is no longer best
explained by candidate-model equations or sample-window accounting. It is now
best explained by objective-accounting and measurement-error treatment:

- pydsge `linear=True` KalmanFilter is much closer to Dynare than pydsge TEnKF;
- the downloaded QE script covariance scaling is much closer than the
  full-sample FFR-only covariance scaling;
- Dynare candidate `.mod` files do not include explicit measurement-error
  priors for the four pydsge covariance-scaled observables;
- the residual 24-26 log-prob unit gap could come from prior-density/accounting,
  Dynare objective constants, Kalman initialization conventions, or the missing
  Dynare measurement-error bridge.

## What D71 Closed

- The default TEnKF route is not the right parity target for Dynare.
- QE-observable covariance scaling is source-backed and materially important.
- pydsge can evaluate both D63 and D64 under a 187-row KalmanFilter route with
  finite components.

## Next Frontier

```text
BGS_D72_OBJECTIVE_ACCOUNTING_AND_MEASUREMENT_ERROR_BRIDGE
```

D72 should inspect Dynare objective accounting and build only package-local,
source-backed measurement-error bridge variants if justified. It should not run
MCMC or claim equivalence.

## Nonclaims

```text
No source YAML/data/model edit.
No MCMC.
No posterior validity.
No convergence.
No pydsge-Dynare equivalence.
No final BGS truth.
No shock extraction.
No counterfactual readiness.
```
