# Senior-PI Readout: D56H-D57

Date: 2026-06-21

## Bottom Line

We do not yet have the final debugged BGS model. We do have a meaningful reduced
Dynare runtime success:

```text
48-parameter D56H Dynare mode/covariance passes;
tiny 40-draw MH mechanics chain is finite;
final pydsge-Dynare equivalence remains blocked.
```

## Main Result

Freezing `phi_y` fixed the nonfinite Hessian row found in D56G, but exposed a
single negative Hessian direction dominated by `LEV`. Freezing `LEV` then
produced a usable reduced mode:

| diagnostic | result |
| --- | --- |
| active Dynare parameters | `48` |
| `xparam1` finite | `48/48` |
| Hessian/covariance finite | `2304/2304` |
| Cholesky | `pass` |
| tiny MH chain | `40 x 48`, all finite |
| accepted draws | `38/40` |

The data/observable bridge is no longer the bottleneck: D56H and pydsge both
have 11/11 observables and 187 observations.

## Why This Is Not Final

The working Dynare surface is reduced. It freezes/quarantines:

```text
phi_y, LEV, rho_g, lamb_cbl, theta, pac
```

pydsge still has a 54-parameter prior/backend surface. D56H has a 48-parameter
working Dynare surface. That gap blocks final matched posterior and final BGS
truth claims.

## Next Decision

Choose the D58 route:

1. staged unfreeze ladder toward a fuller Dynare surface; or
2. stop runtime debugging and write the final report as a reduced-surface
   success plus pydsge-Dynare non-equivalence certificate.

My recommendation is route 1 if the goal is a final working model; route 2 only
if we want to crystallize the current evidence without more debugging.
