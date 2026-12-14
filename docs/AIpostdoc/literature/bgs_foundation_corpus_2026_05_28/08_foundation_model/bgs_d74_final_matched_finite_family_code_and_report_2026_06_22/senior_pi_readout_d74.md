# Senior PI Readout: BGS D74

Date: 2026-06-22

## Result

We have a final matched finite-family code/report endpoint for the current BGS
debugging run.

The package-local code artifacts are:

- `local_inputs/d74_d63_matched_finite_family.mod`
- `local_inputs/d74_d64_matched_finite_family.mod`

Both run bounded no-MCMC Dynare checks and both include calibrated observable
measurement covariance matching the pydsge QE `filter.R`.

## Key Evidence

| family | Dynare objective | `M_.H` | estimated dimension |
| --- | ---: | --- | --- |
| D63 | -1332.9666 | 11x11, nonzero | 43 |
| D64 | -1115.2925 | 11x11, nonzero | 43 |

D73 showed that the pydsge-Dynare likelihood residuals after prior accounting
are only about `0.26` for D63 and `0.22` for D64.

## Remaining Blockers

The final honest status is not "the BGS model is solved." It is:

```text
matched finite-family endpoint complete;
unique fully active BGS model still blocked.
```

Active `lamb_cbl`, full 54-row estimation, posterior convergence, and
shock/counterfactual replication remain unresolved or unauthorized.
