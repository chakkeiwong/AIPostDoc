# D58-K Consolidation Result

Date: 2026-06-21

## Verdict

```text
CONSOLIDATED_REDUCED_W48_FINITE_PD_PASS_ACTIVE_LCBL_AND_PAC_STILL_BLOCKED
```

D58-K produced the current best package-local reduced Dynare diagnostic
surface:

```text
local_inputs/d58k_w48_lcbl_low_pac050_m4cov.mod
local_inputs/d58k_w48_lcbl_low_pac050_m4cov/Output/d58k_w48_lcbl_low_pac050_m4cov_mode.mat
```

This surface combines the two independently passing reduced financial repairs:
`lamb_cbl=0.1000000047150561` and `pac=0.50`.

## Consolidation Gate

| diagnostic | result |
| --- | --- |
| variant | `d58k_w48_lcbl_low_pac050_m4cov` |
| active parameters | 48 |
| mode vector | `48/48` finite |
| Hessian/covariance | `2304/2304` finite |
| Cholesky | pass |
| minimum eigenvalue | `0.7180966774` |
| objective | `1034.2685315504782` |

The consolidation pass means the two reduced financial repairs are compatible.
It does not mean either missing dimension has been restored as an active
estimated parameter.

## Tiny Mechanics

| diagnostic | result |
| --- | --- |
| variant | `d58k_w48_lcbl_low_pac050_mh40` |
| chain shape | `40 x 48` |
| finite draws | `1920/1920` |
| finite log posterior values | `40/40` |
| accepted draws | `38/40` |
| acceptance ratio | `95%` |
| mechanics gate | pass |

The modified harmonic mean warning remains explanatory only for MH40.

## Active Retests

| variant | active restoration | result | interpretation |
| --- | --- | --- | --- |
| `d58k_w49_lcbl_active_pac050_m4cov` | `lamb_cbl` | fail: `lamb_cbl=0.1000000005`, `hh=2304/2401`, 97 nonfinite entries | fixed `pac=0.50` does not unlock active `lamb_cbl`; it still pins at the lower bound |
| `d58k_w49_lcbl_low_pac_active_m4cov` | `pac` | fail: `pac=0.1000000001`, `hh=2304/2401`, 97 nonfinite entries | low `lamb_cbl` does not unlock active `pac`; it still pins at the lower bound |

## Updated Interpretation

The strongest package-local code artifact is now a reduced W48 diagnostic
surface with both financial quantities fixed:

```text
lamb_cbl = 0.1000000047150561
pac = 0.50
```

Active `lamb_cbl` and active `pac` remain blocked under the translated Dynare
prior/support contract. This narrows the final report: these two dimensions
can be used only as diagnostic freezes unless a later source/equation-backed
repair changes the prior/support or model mapping.

## Non-Claims

No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence,
shock extraction, counterfactual, or final parameter estimate is claimed.
