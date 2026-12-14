# D71 Gap Ledger

Date: 2026-06-22

| gap | status after D71 | evidence | next action |
| --- | --- | --- | --- |
| sample-window mismatch | closed by D70 | D71 uses 187-row explicit window | retain D70 repaired baseline |
| TEnKF versus Dynare Kalman semantics | narrowed strongly | Kalman + QE covariance reduces D63 gap to 23.95 and D64 gap to 25.79 | treat Kalman route as current parity frontier |
| pydsge measurement covariance source | narrowed | downloaded QE script scales FFR, CB_Bonds_10Y, CB_Loans, CBL | use QE-script covariance as source-backed candidate |
| Dynare measurement-error bridge | open | D63/D64 have 11 structural shock stderr priors and 0 measurement-error priors | D72 should inspect whether package-local Dynare measurement-error variants are justified |
| objective accounting/constants | open | residual pydsge `lprob` is above Dynare `logpo2` by about 24-26 | D72 should compare likelihood, prior, constants, and Dynare `fval/logpo2` semantics |
| Kalman initialization parity | open | pydsge Kalman uses Lyapunov initialization; Dynare uses `lik_init=2` | D72 should inspect whether this explains residual gap |
| final BGS code/doc gates | blocked | no equivalence, posterior validity, convergence, or final truth claim | continue D72 before final report/code claims |

## Next Frontier

```text
BGS_D72_OBJECTIVE_ACCOUNTING_AND_MEASUREMENT_ERROR_BRIDGE
```

D72 should work backward from final code/doc gates and answer whether the
remaining 24-26 log-prob units are due to:

- Dynare objective accounting or constants;
- pydsge prior-density versus Dynare prior-density translation;
- missing Dynare measurement-error bridge for QE observables;
- Kalman initialization differences;
- or a deeper model-equation implementation gap.

No source edits, posterior/MCMC, shock extraction, or final equivalence claims
are allowed inside D72.
