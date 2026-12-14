# BGS Final Matched Finite-Family Report

Date: 2026-06-22

## Executive Verdict

We now have a runnable package-local finite-family BGS endpoint with matched
pydsge/Dynare objective accounting after the D73 measurement-covariance repair.

This is not a unique fully active 54-parameter BGS model. It is a final
resolved-or-blocked finite-family endpoint:

- two runnable restricted Dynare candidate families are retained;
- their measurement covariance is matched to the pydsge QE `filter.R` frontier;
- their no-MCMC Dynare objective checks run successfully;
- the remaining active `lamb_cbl` and full 54-parameter surface remain blocked.

## Current Code Artifacts

| family | current package-local `.mod` | role |
| --- | --- | --- |
| D63 | `local_inputs/d74_d63_matched_finite_family.mod` | active `phi_y`/`LEV`; source-fixed `lamb_cbl`, `pac`, `theta`, `zeta_w`, `rho_i`, `rho_w`, `rho_z` |
| D64 | `local_inputs/d74_d64_matched_finite_family.mod` | active `pac`/`theta`; fixed `phi_y`, `LEV`, `lamb_cbl`, `zeta_w`, `rho_i`, `rho_w`, `rho_z` |

The exact artifact hashes and check results are in
`run/d74_final_matched_code_summary.tsv`.

## Measurement-Covariance Contract

D73 showed that the earlier D64 pydsge-Dynare objective mismatch came mostly
from a covariance convention mismatch:

- pydsge parity frontier: nonzero QE author-script `filter.R`;
- earlier Dynare candidates: `M_.H=0`.

D74 therefore adds calibrated observable measurement variances in the Dynare
`shocks` block. The variances are exactly the pydsge QE `filter.R` diagonal in
`varobs` order:

```text
GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread
```

The D74 result inspection confirms both candidates have:

```text
M_.H dimension = 11x11
sum(diag(M_.H)) = 0.2443562535522191
estim_params_.nvx = 11
estim_params_.nvn = 0
estim_params_.np  = 32
estimated dimension = 43
```

So the calibrated measurement covariance does not add estimated measurement
error parameters or change the 43-row mode-file dimension.

## Objective Evidence

Bounded no-MCMC Dynare checks:

| family | initial objective | log data density | check status |
| --- | ---: | ---: | --- |
| D63 | -1332.9666 | -1437.117647 | pass |
| D64 | -1115.2925 | -1218.310432 | pass |

D73 objective accounting shows that after subtracting the known prior-density
normalization difference, the likelihood residuals are sub-log-unit:

| family | pydsge lprob | Dynare calibrated-H objective | posterior residual | likelihood residual |
| --- | ---: | ---: | ---: | ---: |
| D63 | -1330.7545 | -1332.9666 | 2.2121 | 0.2622 |
| D64 | -1112.8904 | -1115.2925 | 2.4021 | 0.2217 |

The remaining posterior residual is consistent with prior-density normalization,
not a large model-equation or filter failure.

## Remaining Blockers

| blocker | status | consequence |
| --- | --- | --- |
| active `lamb_cbl` | source-backed boundary/identification blocker | cannot claim a fully active QE/CBL model |
| full active 54-parameter surface | non-finite/non-PD in previous attempts | cannot claim unique full BGS posterior surface |
| posterior convergence | not run or established | no posterior validity claim |
| shock extraction/counterfactuals | not authorized | no BGS figure/counterfactual replication claim |
| source paper ambiguity | still present | candidate families remain hypotheses, not truth |

## Recommended Interpretation

The best current endpoint is:

```text
retain D63 and D64 as two runnable finite-family candidates;
use D74 calibrated-H code as the matched Dynare implementation layer;
present active lamb_cbl and full 54-row estimation as honest blockers;
defer posterior/shock/counterfactual claims until separately authorized.
```

## Nonclaims

D74 does not establish final BGS truth, posterior convergence, a unique fully
active 54-parameter model, shock extraction, counterfactual readiness, or QE/CBL
headline replication.
