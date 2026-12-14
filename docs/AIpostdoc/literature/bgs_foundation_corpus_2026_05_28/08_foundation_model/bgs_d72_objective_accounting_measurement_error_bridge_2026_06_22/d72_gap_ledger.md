# D72 Gap Ledger

Date: 2026-06-22

| gap | D72 status | evidence | next action |
| --- | --- | --- | --- |
| D63 residual pydsge-Dynare objective gap | nearly bridged | pydsge `lprob=-1330.7545293264704`; Dynare no-MCMC `lik_init=1/3=-1331.0771`; residual about `0.3226` | retain as near-match diagnostic; do not claim equivalence without a strict gate |
| D64 residual pydsge-Dynare objective gap | unresolved | pydsge `lprob=-1112.8903538223078`; Dynare `lik_init=2=-1138.6238`; Dynare `lik_init=1/3=-1083.3226` | D73 D64-specific state-space/filter/measurement accounting repair |
| Prior-density translation | mostly ruled out as main residual explanation | Dynare-pydsge prior differences are about `1.95` for D63 and `2.18` for D64 | preserve in accounting table; no prior-only repair |
| Sample window | closed from D70 | both D72 pydsge and Dynare use 187 rows | no further sample-window branching unless new evidence appears |
| pydsge filter family and QE covariance | current best frontier from D71 | linear Kalman plus QE author-script `filter.R` makes the residual small | use as D73 baseline |
| Dynare explicit measurement-error priors | absent | D72 parsed zero estimated measurement-error rows; `M_.H=0` | do not add measurement-error priors blindly; inspect source/code semantics first |
| D64 candidate surface | live blocker | D64 active `pac`/`theta`, fixed `phi_y`/`LEV`/`lamb_cbl`; bridge fails differently from D63 | compare against D63 control at state-space and filter-accounting level |

## Closure

D72 closes the generic 24-26-unit residual inquiry with a split verdict.
D63 has a plausible and quantitatively strong initialization-accounting
explanation. D64 remains the live technical blocker.

This is a phase close, not overall project completion.
