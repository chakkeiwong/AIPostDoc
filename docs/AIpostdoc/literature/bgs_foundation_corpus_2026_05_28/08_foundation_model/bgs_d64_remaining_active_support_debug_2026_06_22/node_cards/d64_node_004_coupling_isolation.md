# D64 Node 004: Coupling Isolation

Date: 2026-06-22

## Question

When an active support probe fails by migrating the full Hessian row to another
dimension that already passed in D63, is the newly active front itself blocked
or is the failure a coupled-identification problem?

## Source/Runtime Basis

- D63 finite/PD candidate has active `phi_y` and `LEV`, with mode values
  approximately `phi_y = 0.01788` and `LEV = 1.29852`.
- D64-B active `pac` low-support probe moved the full nonfinite Hessian row to
  `LEV`, with `LEV` at its lower bound.
- D64-C active `theta` admissible-support probe moved the full nonfinite
  Hessian row to `phi_y`, with `phi_y` at its lower bound.

## Authorized Local Move

Run package-local isolation variants:

- active `pac` with `LEV` fixed at the D63 finite/PD mode value;
- active `theta` with `phi_y` fixed at the D63 finite/PD mode value;
- if needed, active `theta` with both `phi_y` and `LEV` fixed at D63 mode
  values.

These are diagnostic isolations, not final posterior policy.

## Pass/Block Criterion

Pass if the isolated front produces finite `xparam1`, finite positive-definite
`hh`, and stays away from its support boundary. Block if the front itself still
localizes the Hessian or collapses to a bound.

## Nonclaims

No posterior validity, convergence, pydsge-Dynare equivalence, shock readiness,
or final BGS truth claim follows from this node.
