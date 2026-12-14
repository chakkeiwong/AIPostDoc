# D70 Gap Ledger

Date: 2026-06-22

| gap | status after D70 | evidence | next action |
| --- | --- | --- | --- |
| pydsge raw/source data row count | closed | source/local data have 187 rows and unchanged hash | retain source data; no source edit |
| pydsge author full-sample window | closed with compatibility finding | `start='1973Q1', end='2019Q4'` loads 186 rows ending 2019Q3 | use explicit timestamp/year-end window for fair 187-row comparison |
| pydsge 187-row component feasibility | closed | D63/D64 repaired windows are finite | use repaired 187-row pydsge components as D71 baseline |
| sample-window explanation for log-kernel gap | rejected | repaired 187-row gap is larger for both candidates | stop treating row count as primary explanation |
| pydsge-Dynare filter/objective-kernel equivalence | open | pydsge uses TEnKF reduced-form likelihood; Dynare uses `lik_init=2`, `prefilter=0` Kalman path | D71 linear-filter and measurement-covariance semantics audit |
| measurement-error covariance parity | open | pydsge sets `filter.R=create_obs_cov(1e-1)` with FFR divided by ten; Dynare candidates have no explicit measurement-error analogue | D71 source/code-backed covariance parity node |
| final BGS code/doc gates | blocked | no equivalence, posterior validity, shock/counterfactual readiness, or final truth claim | continue source-backed D71 debugging |

## Next Frontier

```text
BGS_D71_PYDSGE_LINEAR_FILTER_AND_MEASUREMENT_COVARIANCE_PARITY
```

D71 should work backward from the final code/doc gates and answer whether the
remaining pydsge-Dynare gap is mainly due to:

- nonlinear `TEnKF` versus linear Kalman filter semantics;
- reduced-form versus non-reduced-form pydsge filter setup;
- pydsge measurement covariance `R` versus absent or implicit Dynare
  measurement errors;
- Dynare `lik_init=2` initialization versus pydsge Lyapunov initialization;
- or a deeper objective/model-equation implementation gap.

No MCMC, source edits, shock extraction, or final equivalence claims are allowed
inside D71.
