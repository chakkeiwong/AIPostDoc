# D75 Node 002: Fixed Low `lamb_cbl` Finite-Family Sensitivity

Date: 2026-06-23

## Question

If active `lamb_cbl` estimation is a boundary/Hessian blocker, should the
finite-family endpoint include a source-backed fixed-low or posterior-mean
`lamb_cbl` sensitivity rather than only the source-calibration value
`lamb_cbl=2`?

## Source And Prior Evidence

- The BGS paper posterior extract used in prior node cards reports
  `lambda_CBL` near zero, with a posterior mean proxy around `0.149`.
- D58 showed low fixed `lamb_cbl` values can be compatible with a reduced
  finite/PD bridge.
- D64 and D75 active low-support probes both pushed `lamb_cbl` to the lower
  boundary and failed covariance/Hessian checks.

## Authorized Local Move

Create package-local D74 calibrated-H variants that fix `lamb_cbl=0.149`:

1. D63 active `phi_y`/`LEV` family with fixed `pac` and `theta`;
2. D64 active `pac`/`theta` family with fixed `phi_y` and `LEV`;
3. if the fixed-low bases are finite/PD, one joint active
   `phi_y`/`LEV`/`pac`/`theta` integration probe with fixed `lamb_cbl=0.149`.

## Pass/Block Criterion

Pass as finite-family sensitivity if parser and bounded mode/covariance gates
produce finite `xparam1`, finite positive-definite `hh`, and no source edits.

Block if the mode/covariance fails, if the joint probe recreates the prior
coupling failures, or if any result is misreported as active `lamb_cbl`
estimation.

## Nonclaims

This node cannot establish active `lamb_cbl`, posterior validity, full
54-parameter BGS truth, shock/counterfactual readiness, or QE headline
replication.

