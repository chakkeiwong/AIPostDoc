# Senior PI Readout: D76

Date: 2026-06-23

## Bottom Line

D76 is a real technical improvement. D75-D is now the leading restricted BGS
candidate, not just a Dynare sensitivity. It has:

- finite/PD Dynare mode/covariance from D75;
- MH40 mechanics from D75;
- a clean 45-row restricted pydsge surface from D76;
- complete projected-mode pydsge log-kernel evaluation;
- matched-H Dynare no-MCMC replay with preserved 45-row dimension;
- near-D73/D74 objective accounting.

## Key Numbers

| item | value |
| --- | ---: |
| pydsge `lprob` | -1050.2603826704933 |
| Dynare matched-H objective | -1052.2719 |
| posterior/accounting gap | 2.0115173295066597 |
| likelihood residual after prior accounting | 0.24187429993378373 |
| D75 MH40 max `logpo2` | -1052.3290585195928 |
| D75 mode `fval` | 1052.2718610901754 |

## What This Means

D75-D should replace the earlier D63/D64 two-family endpoint as the leading
restricted candidate family. D63 and D64 remain controls/predecessors, but
D75-D jointly activates `phi_y`, `LEV`, `pac`, and `theta` while keeping
`lamb_cbl` fixed at the paper-posterior proxy `0.149`.

This still does not solve active `lamb_cbl`, the full 54-row surface, posterior
convergence, or counterfactual replication.

## Recommended Continuation

Continue with D77:

```text
consolidate D75-D as leading restricted candidate;
build the final code/report candidate around D75-D with D63/D64 as controls;
run bounded posterior-readiness diagnostics only if the plan forbids unbounded
MCMC and final truth claims;
keep active lamb_cbl/full-54/shock-counterfactuals as explicit blockers.
```
