# D75 Node 001: Calibrated-H Active `lamb_cbl` Retest

Date: 2026-06-23

## Question

Does the D73/D74 calibrated observable measurement covariance repair change the
active `lamb_cbl` boundary/Hessian diagnosis from D64?

## Source And Prior Evidence

- D64 low-support active-`lamb_cbl` probe moved `lamb_cbl` to about `1e-6` and
  produced a full nonfinite Hessian row/column.
- D65 classified active `lamb_cbl` as a source-backed boundary/identification
  blocker and forbade blind `lamb_cbl` runtime.
- D73/D74 later added calibrated observable measurement covariance matching the
  pydsge QE `filter.R`, including CBL-family observables.

## Authorized Local Move

Create a package-local D74-D63 variant that:

- keeps the D74 calibrated measurement covariance and `lik_init=1` contract;
- restores `lamb_cbl` as an estimated parameter with low support
  `1e-6 <= lamb_cbl <= 20`;
- starts `lamb_cbl` near the paper posterior mean proxy `0.149`;
- keeps `pac=1` and `theta=0.95` fixed, as in the D64 source-backed isolated
  active-`lamb_cbl` probe.

## Pass/Block Criterion

Pass if the bounded Dynare mode/covariance diagnostic produces finite
`xparam1`, finite positive-definite `hh`, and no source edits.

Block if `lamb_cbl` remains at a near-zero/lower-support boundary, Hessian
nonfinite rows/columns localize to `lamb_cbl`, or the mode/covariance gate
cannot complete under bounded runtime.

## Nonclaims

This node does not establish posterior convergence, shock/counterfactual
readiness, QE headline replication, or unique BGS truth.

