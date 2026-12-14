# D58-L Consolidated-Base Retest Result

Date: 2026-06-21

## Verdict

```text
CONSOLIDATED_BASE_DOES_NOT_UNLOCK_REMAINING_MISSING_DIMENSIONS
```

D58-L retested the remaining missing pydsge-prior dimensions from the current
best D58-K reduced surface:

```text
d58k_w48_lcbl_low_pac050_m4cov
```

All four one-at-a-time active retests fail the finite/PD covariance gate.

## Results

| variant | active parameter | result | key evidence |
| --- | --- | --- | --- |
| `d58l_w49_phi_y_active_from_k_m4cov` | `phi_y` | fail: boundary nonfinite Hessian | `phi_y=0.0010025378`; `hh=2304/2401`; 97 nonfinite entries |
| `d58l_w49_LEV_active_from_k_m4cov` | `LEV` | fail: finite but non-PD | `LEV=4.25784483`; min eigenvalue `-20.9796202566`; weak direction dominated by `LEV` then `mean_term_spread` |
| `d58l_w49_rho_g_active_from_k_m4cov` | `rho_g` | fail: upper-bound nonfinite Hessian | `rho_g=0.9989998908`; `hh=2304/2401`; 97 nonfinite entries |
| `d58l_w49_theta_active_from_k_m4cov` | `theta` | fail: nonfinite Hessian | `theta=0.9525898754`; `hh=2304/2401`; 97 nonfinite entries |

## Interpretation

The D58-K financial consolidation improves the reduced W48 board, but it does
not unlock any remaining missing dimension under the current Dynare prior and
support translation. Together with D58-K active retests, all six pydsge-prior
dimensions absent from the W48 surface remain blocked as active estimated
parameters:

```text
phi_y, LEV, rho_g, lamb_cbl, theta, pac
```

The best package-local artifact is therefore a reduced diagnostic bridge, not
a full 54-dimensional match.

## Non-Claims

No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence,
shock extraction, counterfactual, or final parameter estimate is claimed.
