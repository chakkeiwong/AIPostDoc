# D69 Gap Ledger

Date: 2026-06-22

## Closed Or Narrowed

| gap | D69 status |
| --- | --- |
| component decomposition feasibility | closed: pydsge `lprior`, `llike`, and `lprob` are finite for D63/D64 |
| projected parameter mapping | closed for D69: all 43 pydsge prior names map from Dynare mode names |
| Dynare objective witness inventory | closed for D69: mode `fval`, MH-mode `fval`, and chain `logpo2` summaries captured |
| prior density visibility | narrowed: per-parameter pydsge prior log-density table written |

## Still Open

| gap | status after D69 | next legitimate action |
| --- | --- | --- |
| effective sample alignment | blocked: pydsge loads 186 rows while Dynare commands request `nobs=187` | D70 data-window/filter alignment repair |
| pydsge-Dynare log-kernel equivalence | open; cannot be interpreted until sample/filter alignment is resolved | rerun component comparison after D70 |
| observation covariance/filter equivalence | open | inspect/align pydsge filter `R`, `lik_init=2`, ELB-adjusted FFR, and Dynare measurement-error treatment |
| prior translation equivalence | open | compare Dynare prior density components after sample/filter blocker is removed |
| posterior validity/convergence | open | separate posterior protocol only after equivalence gates |

## Recommended Next Frontier

```text
BGS_D70_DATA_WINDOW_FILTER_ALIGNMENT_REPAIR
```

The goal is to make pydsge and Dynare evaluate the same effective sample and
filter setup, or to document a precise non-equivalence certificate if that is
not technically possible without source edits.

