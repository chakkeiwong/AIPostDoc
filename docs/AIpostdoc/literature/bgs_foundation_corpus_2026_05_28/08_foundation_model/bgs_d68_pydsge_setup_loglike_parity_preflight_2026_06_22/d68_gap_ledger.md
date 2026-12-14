# D68 Gap Ledger

Date: 2026-06-22

## Closed Or Narrowed

| gap | D68 status |
| --- | --- |
| pydsge representation of D63/D64 restricted surfaces | closed for setup/loglike preflight: both instantiate as 43D pydsge prior surfaces |
| pydsge observable/data feasibility | narrowed: both restricted surfaces preserve 11 observables and load 186 x 11 adjusted estimation data |
| projected Dynare-mode pydsge evaluation | narrowed: projected mode vector maps completely and returns finite `lprob` for both D63 and D64 |

## Still Open

| gap | status after D68 | next legitimate action |
| --- | --- | --- |
| pydsge-Dynare log-kernel equivalence | open | D69 should decompose pydsge `lprior`, `llike`, and `lprob` at the projected Dynare modes and compare them to Dynare mode/history quantities, with careful scale/sign/component mapping |
| posterior validity/convergence | open | requires a separate posterior protocol; D68 does not authorize MCMC |
| full 54-parameter BGS surface | open | D63/D64 remain restricted 43D families |
| active `lamb_cbl` | open | remains D65 source-backed boundary/identification blocker |
| joint active `pac`/`LEV` and `theta`/`phi_y` | open | D63 and D64 remain alternative restricted families |
| shock/counterfactual readiness | open | blocked until posterior/equivalence gates pass |

## Recommended Next Frontier

```text
BGS_D69_PYDSGE_DYNARE_LOG_KERNEL_DECOMPOSITION
```

Run a bounded, package-local decomposition at the projected Dynare modes:

- pydsge `lprior`;
- pydsge `llike`;
- pydsge `lprob`;
- Dynare mode/history `fval` or `logpo` quantities;
- parameter order/sign/scale mapping;
- exact nonclaims.

The goal is not to force equality. The goal is to determine whether the next
blocker is a known objective-component mismatch, sign convention, data-window
difference, observation covariance/filter difference, prior density
translation, or a true implementation-equivalence gap.

