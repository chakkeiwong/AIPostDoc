# BGS D73 Gap Ledger

Date: 2026-06-22

## Closed In D73

| gap | status | evidence |
| --- | --- | --- |
| D72 D64 `lik_init=1/3` overshoot versus pydsge | closed as measurement-covariance/accounting mismatch | calibrated `M_.H` and `lik_init=1` move D64 Dynare objective to `-1115.2925`, leaving posterior residual `2.4021` and likelihood residual `0.2217` |
| pydsge nonzero `filter.R` absent from Dynare candidates | closed for diagnostic and package-local code path | `shocks` observable measurement variances and generated-driver `M_.H` injection produce identical objectives |
| adding measurement error as estimated parameters | rejected | blocks Bayesian mode-file comparison by changing estimated-parameter dimension |
| D64 prior-only explanation | ruled out as primary | prior gap is about `2.1804`, while the original D64 no-H/`lik_init=1` residual was about `-29.5678` |

## Still Open After D73

| gap | current status | next justified action |
| --- | --- | --- |
| active `lamb_cbl` | source-backed boundary/identification blocker from D64-D66 | keep as explicit nonclaim unless a new source-backed parameterization or measurement node is authorized |
| unique fully active 54-row BGS model | blocked | final report should present finite-family candidates, not a unique truth claim |
| posterior validity/convergence | not established | no unbounded posterior/MCMC authorized; do not claim convergence |
| shock extraction/counterfactual readiness | not authorized | requires separate gate after final code/report and posterior/convergence evidence |
| final matched code/report | pending | D74 should assemble calibrated-H package-local code and senior-PI-readable report |

## Current Best Technical Endpoint

D73 makes the D63/D64 finite-family endpoint much stronger: both candidates now
have a package-local Dynare measurement-covariance bridge that matches pydsge
likelihoods to sub-log-unit residual after prior accounting.

This supports a final resolved-or-blocked report, not a final unique BGS truth
claim.
