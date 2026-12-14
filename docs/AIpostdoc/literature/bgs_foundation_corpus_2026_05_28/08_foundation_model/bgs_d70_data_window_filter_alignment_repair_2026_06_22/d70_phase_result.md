# D70 Data-Window And Filter Alignment Result

Date: 2026-06-22

Plan:
`docs/plans/bgs_d70_data_window_filter_alignment_repair_plan_2026_06_22.md`

## Verdict

```text
D70_SAMPLE_WINDOW_REPAIR_PASS_REMAINING_KERNEL_GAP_NEEDS_D71
D70_AUTHOR_WINDOW_1973Q1_2019Q4_DROPS_2019Q4_UNDER_TIMESTAMP_INDEX
D70_NO_PYDSGE_DYNARE_EQUIVALENCE_CLAIM
```

D70 found and repaired the mechanical sample-window mismatch identified in D69.
The D68/D69 pydsge call `mod.load_data(..., start='1973Q1', end='2019Q4')`
loads only 186 observations because the corrected data index is a quarterly
timestamp index from `1973-04-01` to `2019-10-01`, and pandas slicing with
`end='2019Q4'` stops at `2019-07-01`.

Using `end='2019'`, `end='2020Q1'`, or explicit timestamp bounds
`1973-04-01` to `2019-10-01` loads all 187 observations.

## Core Evidence

| item | D63 | D64 |
| --- | ---: | ---: |
| source/Dynare data rows | 187 | 187 |
| Dynare `nobs` | 187 | 187 |
| author pydsge window `1973Q1` to `2019Q4` rows | 186 | 186 |
| author pydsge window last quarter | 2019Q3 | 2019Q3 |
| explicit repaired window rows | 187 | 187 |
| explicit repaired window last quarter | 2019Q4 | 2019Q4 |
| pydsge filter after repaired setup | TEnKF, `N=350`, reduced form | TEnKF, `N=350`, reduced form |
| Dynare likelihood options | `lik_init=2`, `prefilter=0` | `lik_init=2`, `prefilter=0` |

The raw data date parse has another compatibility hazard: author-style
`pd.read_csv(..., parse_dates=True)` parses eight early two-digit-year rows as
2073 or 2074. The D38/D68/D70 loaders already apply a century correction before
constructing the timestamp index. This is a data-read compatibility repair, not
a source data edit.

## Component Evidence

| component | D63 author 186 | D63 repaired 187 | D64 author 186 | D64 repaired 187 |
| --- | ---: | ---: | ---: | ---: |
| pydsge `lprior` | -35.799287838597486 | -35.799287838597486 | -44.776281097602435 | -44.776281097602435 |
| pydsge `llike` | -1669.7754525102516 | -1751.154630625781 | -1397.7226371539152 | -1414.6293041109373 |
| pydsge `lprob` | -1705.5747403488492 | -1786.9539184643786 | -1442.4989182515176 | -1459.4055852085396 |
| Dynare MH `logpo2` max | -1354.700353071093 | -1354.700353071093 | -1138.6772448908148 | -1138.6772448908148 |
| absolute `lprob` gap | 350.8743872777561 | 432.2535653932855 | 303.8216733607028 | 320.7283403177248 |

The repaired 187-row pydsge window is finite for both candidates, but it does
not explain the D69 log-kernel gap. In fact, including 2019Q4 makes the pydsge
log likelihood lower and increases the absolute gap.

## Interpretation

D70 closes the row-count ambiguity but does not certify pydsge-Dynare kernel
equivalence. The next likely blocker is solver/filter/objective-kernel
semantics:

- pydsge D68-D70 uses `prep_estim(N=350, seed=0, verbose=False)`, which creates
  a nonlinear `TEnKF` filter in reduced form by default;
- Dynare uses a linear Kalman likelihood path with `lik_init=2` and
  `prefilter=0`;
- pydsge constructs measurement covariance from sample variances via
  `create_obs_cov(1e-1)` and then scales FFR by another factor of ten;
- the Dynare candidates currently have no explicit measurement-error block
  analogous to pydsge `filter.R`.

The next admissible debugging front is therefore D71: compare pydsge
`linear=True`/KalmanFilter likelihood semantics and measurement-error covariance
against the Dynare candidates before deeper model-equation claims.

## What D70 Closed

- The D69 186-vs-187 mismatch is caused by the pydsge/pandas end-window
  convention, not by missing source data.
- A package-local 187-row pydsge comparison is feasible and finite for both
  D63 and D64.
- The sample-window repair does not explain the D63/D64 pydsge-Dynare
  log-kernel gap.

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
