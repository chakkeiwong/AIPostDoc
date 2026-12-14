# D56H-D57 Close Report

Date: 2026-06-21

Work order ID:

```text
D56H_PHI_Y_COVARIANCE_REPAIR_OR_NO_POSTERIOR_CERTIFICATE
```

## Verdict

```text
D56H_REDUCED_DYNARE_RUNTIME_PASS_WITH_LIMITS
D57_FINAL_EQUIVALENCE_BLOCKED_WITH_EXACT_NEXT_TASKS
```

D56H repaired the immediate Dynare covariance blocker on a reduced diagnostic
surface. The final BGS model is still not resolved because the working Dynare
surface is a 48-parameter restricted surface, while the pydsge prior/backend
surface remains 54-dimensional.

## Decision Table

| decision item | status | evidence | consequence |
| --- | --- | --- | --- |
| D56G nonfinite `phi_y` covariance row | repaired with limits | `phi_y` freeze removed nonfinite Hessian entries but exposed one negative direction | proceed to next localization |
| D56H `LEV` negative direction | repaired with limits | W48 `phi_y`+`LEV` freeze gives `xparam1=48/48`, `hh=2304/2304`, Cholesky pass | usable reduced Dynare mode/covariance surface |
| tiny Dynare MH mechanics | pass with limits | `mh40_cova1` wrote finite `40 x 48` chain and `40/40` finite log posterior values; 38 accepted draws | mechanics only, no posterior claim |
| pydsge-Dynare artifact matching | partial | 11/11 observables/data columns and 187/187 rows match | data/observable bridge no longer main blocker |
| final pydsge-Dynare posterior equivalence | blocked | pydsge prior count `54`; D56H active Dynare count `48`; six restrictions remain | no final BGS truth or matched posterior claim |

## What Changed

The board no longer says:

```text
Dynare cannot produce a usable covariance on the dynamic bridge.
```

It now says:

```text
Dynare can produce a usable 48-parameter diagnostic mode/covariance and can
start a tiny MH mechanics chain from it.
```

That is real progress, but it is not the final model.

## Key Artifacts

| artifact | role |
| --- | --- |
| `local_inputs/d56h_w48_freeze_phi_y_lev_m4cov.mod` | working reduced Dynare mode/covariance variant |
| `local_inputs/d56h_w48_freeze_phi_y_lev_m4cov/Output/d56h_w48_freeze_phi_y_lev_m4cov_mode.mat` | finite/PD input mode |
| `run/d56h_w48_freeze_phi_y_lev_m4cov_mode_inspection.json` | covariance gate inspection |
| `local_inputs/d56h_w48_freeze_phi_y_lev_mh40_cova1.mod` | tiny mechanics variant |
| `run/d56h_w48_freeze_phi_y_lev_mh40_cova1_inspection.json` | finite chain inspection |
| `run/d56h_d57_matching_refresh_summary.json` | D57 reduced-surface matching summary |
| `run/d56h_d57_final_gap_ledger.tsv` | remaining final-report blockers |

## Current Restrictions

The working Dynare runtime surface freezes or quarantines:

```text
phi_y, LEV, rho_g, lamb_cbl, theta, pac
```

These restrictions are diagnostic. They cannot be reported as production priors
or as the final BGS model.

## Remaining Gaps

| gap | status | next exact task |
| --- | --- | --- |
| reduced 48-vs-54 parameter surface | open | Decide whether to attempt a staged unfreeze ladder or write a final reduced-surface non-equivalence report. |
| post-MH covariance/marginal density warnings | open | If continuing posterior work, run a real proposal/covariance protocol beyond tiny mechanics; do not use the emitted MH covariance as promotion evidence. |
| pydsge-Dynare likelihood equivalence | open | Build a common-point likelihood comparison harness before any matched posterior claim. |
| OBC/ZLB solver equivalence | open | Separate OccBin/pydsge constrained-solver evidence is still required before policy/counterfactual claims. |

## Recommended Next Move

The best next debugging move is:

```text
D58_STAGED_UNFREEZE_OR_REDUCED_SURFACE_DECISION_GATE
```

Run no more broad posterior work until this gate chooses one route:

1. **staged unfreeze ladder**: reintroduce one frozen/restricted parameter at a
   time, starting from closest-known-answer logic, and require finite/PD
   covariance at each step;
2. **reduced-surface final report**: stop debugging and report the current
   result as a useful reduced Dynare runtime model plus pydsge non-equivalence
   certificate.

## Non-Claims

This close report does not establish posterior validity, convergence, parameter
estimates, branch truth, final BGS model correctness, pydsge-Dynare equivalence,
shock extraction readiness, counterfactual readiness, or QE/CBL headline
validity.
