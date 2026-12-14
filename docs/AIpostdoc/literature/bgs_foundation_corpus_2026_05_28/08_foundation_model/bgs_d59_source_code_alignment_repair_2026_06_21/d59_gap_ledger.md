# D59 Gap Ledger

Date: 2026-06-21

## Starting State

| dimension | D58 status | D59 source-first target |
| --- | --- | --- |
| `phi_y` | active restoration lower-bound nonfinite Hessian | policy-rule scale/support/source mapping |
| `LEV` | finite but non-PD, weak direction dominated by `LEV`/`mean_term_spread` | leverage-spread normalization and steady-state mapping |
| `rho_g` | finite/non-PD or nonfinite depending on bridge | government-shock timing/support and `rho_gz` coupling |
| `theta` | nonfinite Hessian when active | banker survival/support and old-bank law/SDF mapping |
| `lamb_cbl` | lower-bound nonfinite when active; fixed low compatible | CBL shadow value scale/support and `rho_cbl` interaction |
| `pac` | lower-bound nonfinite when active; fixed `0.50` and `1.0` compatible | portfolio adjustment scale/support and prior/calibration mismatch |

## Current D59 Verdict

```text
D59_PHASE_CLOSE_RESOLVED_OR_BLOCKED_NOT_OVERALL_GOAL_COMPLETE
```

No overall final BGS model or final report/doc gate has passed. D59 produced a
better source-aligned finite/PD diagnostic base and repaired one original
blocked dimension (`rho_g`) in a one-at-a-time retest. Five original dimensions
remain blocked under the current best D59 base.

## D59 Node Results So Far

| node | dimensions | result | interpretation |
| --- | --- | --- | --- |
| Node 001 true source-spread freeze | `LEV`, `rho_g` | all safe completed variants failed finite/PD or runtime-artifact gate | D58's spread-row mismatch was real, but correcting it did not repair active `LEV` or active `rho_g` by itself |
| Node 004 source `rho_gz` coupling | `rho_g` | source-start active `rho_g` converged near upper bound with nonfinite Hessian; prior-start timed out before artifact write | source `rho_gz=0.01` plus true source spreads does not repair active `rho_g` under the source-`pac` low-`lamb_cbl` bridge |
| Node 005 corrected source-coupled bridge | source spreads, `rho_gz`, six fixed dimensions | corrected 45-parameter bridge and full source-fixed six-dimension bridge both fail finite/PD with 89 nonfinite Hessian entries | active retests from this failed base are not clean evidence; localize which source-fixed row family breaks the passing reduced bridge |
| Node 006 source-coupled failure localization | `mean_term_spread`, `mean_spread`, `rho_gz` | source `rho_gz=0.01` alone passes; both source spread rows fail; source `mean_term_spread=0.1975` fails; source `mean_spread=0.5739` initially BK-fails from old start | blocker localizes to the spread steady-state/start block, not to `rho_gz` alone |
| Node 007 spread-start localization | `mean_term_spread`, `mean_spread` | source `mean_spread=0.5739` passes finite/PD after source/prior-consistent `mean_term_spread` starts; source `mean_term_spread=0.1975` still fails under source/prior `mean_spread` starts | `mean_spread` is source-fixable under start discipline; source `mean_term_spread` remains a robust blocker under the current bridge |
| Node 008 source mean-spread plus source `rho_gz` base | `mean_spread`, `rho_gz` | `d59f_spreadgz_termsrc46_m4cov` passes finite/PD; prior-start sibling crashed with rc=-11 and is not model evidence | current best D59 source-aligned diagnostic base fixes source `mean_spread=0.5739` and source `rho_gz=0.01`, leaves `mean_term_spread` active |
| Node 009 one-at-a-time six-blocker retests from D59F base | six original D58 blockers | `rho_g` passes; `LEV`, `phi_y`, `theta`, `lamb_cbl`, and `pac` fail finite/PD | one original blocker is repaired from the improved base; five remain live blockers |
| prior-transform/API inspection | `theta`, `pac`, `lamb_cbl` | pydsge author-script transform calls remain a compatibility/non-equivalence warning | active Dynare boundary failures should not be overclaimed as pydsge posterior-surface truth |

## Current Dimension Classification

| dimension | D59 status | exact D59G result |
| --- | --- | --- |
| `rho_g` | repaired as a one-at-a-time diagnostic candidate from D59F base | `d59g_rhog_from_f46_m4cov` finite/PD pass, `rho_g=0.9241167056794368`, min Hessian eigenvalue `0.7629044773859253` |
| `LEV` | still blocked | `d59g_lev_from_f46_m4cov` finite mode but nonfinite Hessian, 93 nonfinite entries including `LEV` and `mean_term_spread` |
| `phi_y` | still blocked | `d59g_phiy_from_f46_m4cov` finite mode but nonfinite Hessian, 93 nonfinite entries including `phi_y` and `mean_term_spread` |
| `theta` | still blocked | `d59g_theta_from_f46_m4cov` finite mode but nonfinite Hessian, 93 nonfinite entries including `theta`; mode pushes `mean_term_spread` to `1.4184380389999354` |
| `lamb_cbl` | still blocked | `d59g_lcbl_from_f46_m4cov` finite mode but nonfinite Hessian, 93 nonfinite entries including `lamb_cbl`; mode collapses to `0.10000006883168003` |
| `pac` | still blocked | `d59g_pac_from_f46_m4cov` finite mode but nonfinite Hessian, 93 nonfinite entries including `pac`; mode collapses near lower region at `0.1588501711669361` |

## Current Best Diagnostic Code Artifacts

| role | artifact | status |
| --- | --- | --- |
| best D59 source-aligned finite base | `local_inputs/d59f_spreadgz_termsrc46_m4cov.mod` | finite/PD pass; fixes source `mean_spread=0.5739` and source `rho_gz=0.01`; leaves `mean_term_spread` active |
| best one-blocker repaired candidate | `local_inputs/d59g_rhog_from_f46_m4cov.mod` | finite/PD pass; adds active `rho_g` to the D59F base |
| robust spread blocker evidence | `local_inputs/d59e_termonly_spreadsrc47_m4cov.mod`, `local_inputs/d59e_termonly_spreadprior47_m4cov.mod` | source `mean_term_spread=0.1975` fails finite/PD under two companion starts |

## Phase-Close Nonclaims

```text
No final BGS truth claim.
No final full 54-parameter model claim.
No posterior/MCMC convergence claim.
No pydsge-Dynare equivalence claim.
No shock extraction or counterfactual readiness claim.
No final report/doc gate claim.
```
