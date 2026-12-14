# D64 Node 002: Active `pac` Low-Support Probe

Date: 2026-06-22

## Question

Did the active `pac` failures in D61-D62 partly come from a support mismatch
for a weakly identified household portfolio-adjustment-cost parameter?

## Source Basis

- BGS YAML calibration: `pac = 1`.
- BGS YAML prior: `pac: [gamma,2.0,4.0]`.
- BGS paper Table 2 text extract reports a low posterior region for the
  portfolio adjustment cost parameter, with lower tail below the previous
  Dynare lower bound `0.1`.
- BGS model equations put `pac` as a coefficient in the household direct
  holdings equations:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

## Authorized Local Move

Restore `pac` as an estimated parameter in a package-local D63-derived variant,
set start value near the reported posterior mean, and lower the support below
`0.1`. Keep `lamb_cbl` and `theta` fixed at D63 values for this one-front
diagnostic.

## Pass/Block Criterion

Pass if parser and bounded mode/covariance run produce finite `xparam1`,
finite positive-definite `hh`, and no source edits. Block if the Hessian still
localizes to `pac` or the optimizer remains at a lower-support boundary.

## Nonclaims

No posterior validity, convergence, pydsge-Dynare equivalence, shock readiness,
or final BGS truth claim follows from this node.
