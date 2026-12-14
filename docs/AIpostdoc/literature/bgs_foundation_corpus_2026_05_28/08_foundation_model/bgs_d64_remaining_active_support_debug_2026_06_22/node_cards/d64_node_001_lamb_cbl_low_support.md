# D64 Node 001: Active `lamb_cbl` Low-Support Probe

Date: 2026-06-22

## Question

Did the active `lamb_cbl` failures in D61-D62 partly come from an overly high
Dynare lower bound (`0.1`) for a parameter whose BGS posterior mass is near
zero?

## Source Basis

- BGS YAML calibration: `lamb_cbl = 2`.
- BGS YAML prior: `lamb_cbl: [gamma,3.0,3.0]`.
- BGS paper Table 2 text extract: posterior mean around `0.149`, 5 percent
  near `0.000`, 95 percent around `0.313`.
- BGS paper text says `lambda_CBL = 0` implies liquidity injections have no
  effect and that the prior is intentionally wide/agnostic.

## Authorized Local Move

Restore `lamb_cbl` as an estimated parameter in a package-local D63-derived
variant, set start value near the reported posterior mean, and lower the
support below `0.1`. Keep `pac` and `theta` fixed at source-calibrated D63
values for this one-front diagnostic.

## Pass/Block Criterion

Pass if parser and bounded mode/covariance run produce finite `xparam1`,
finite positive-definite `hh`, and no source edits. Block if the Hessian still
localizes to `lamb_cbl` or the optimizer remains at a lower-support boundary.

## Nonclaims

No posterior validity, convergence, pydsge-Dynare equivalence, shock readiness,
or final BGS truth claim follows from this node.
