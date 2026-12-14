# D59 Phase Result

Date: 2026-06-21

## Verdict

```text
D59_PHASE_CLOSE_RESOLVED_OR_BLOCKED_NOT_OVERALL_GOAL_COMPLETE
```

D59 did not produce final debugged BGS code or a final BGS report/doc. It did
produce a better source-aligned finite/PD diagnostic base, repaired one of the
six D58-blocked dimensions in a one-at-a-time retest, and narrowed the remaining
blockers.

## What Changed

The main D59 discovery is that the D58 reduced bridge was passing partly because
it estimated spread steady-state rows away from source calibrations. True
source spread handling matters.

| source/code row | D59 result | interpretation |
| --- | --- | --- |
| `rho_gz=0.01` | finite/PD pass alone | source `rho_gz` is not the blocker |
| `mean_spread=0.5739` | finite/PD pass after `mean_term_spread` source/prior start repair | source GZ spread mean is viable under start discipline |
| `mean_term_spread=0.1975` | finite mode but nonfinite Hessian under multiple starts | source term-spread calibration remains a robust current-bridge blocker |

The best D59 finite/PD base is:

```text
local_inputs/d59f_spreadgz_termsrc46_m4cov.mod
```

This base fixes source `mean_spread=0.5739` and source `rho_gz=0.01`, leaves
`mean_term_spread` active, and passes finite/PD with minimum Hessian eigenvalue
`0.7302328559542076`.

## Six-Blocker Retest Result

All six original D58 blockers were retested one at a time from the D59F finite
base.

| dimension | variant | finite/PD | result |
| --- | --- | --- | --- |
| `rho_g` | `d59g_rhog_from_f46_m4cov` | PASS | repaired one-at-a-time; `rho_g=0.9241167056794368`, min eigenvalue `0.7629044773859253` |
| `LEV` | `d59g_lev_from_f46_m4cov` | FAIL | nonfinite Hessian, entries include `LEV` and `mean_term_spread` |
| `phi_y` | `d59g_phiy_from_f46_m4cov` | FAIL | nonfinite Hessian, entries include `phi_y` and `mean_term_spread` |
| `theta` | `d59g_theta_from_f46_m4cov` | FAIL | nonfinite Hessian, entries include `theta`; `mean_term_spread` moves to `1.4184380389999354` |
| `lamb_cbl` | `d59g_lcbl_from_f46_m4cov` | FAIL | nonfinite Hessian; `lamb_cbl` collapses to `0.10000006883168003` |
| `pac` | `d59g_pac_from_f46_m4cov` | FAIL | nonfinite Hessian; `pac` collapses near lower region at `0.1588501711669361` |

## Current Best Artifacts

| role | path |
| --- | --- |
| best D59 finite base | `local_inputs/d59f_spreadgz_termsrc46_m4cov.mod` |
| best repaired `rho_g` candidate | `local_inputs/d59g_rhog_from_f46_m4cov.mod` |
| D59 plan | `docs/plans/bgs_d59_source_code_alignment_repair_plan_2026_06_21.md` |
| D59 gap ledger | `d59_gap_ledger.md` |
| D59 progress ledger | `progress_ledger.md` |
| source/code witness | `source_witnesses/d59_six_dimension_source_code_witness.md` |

## Remaining Blockers

The next work should not restart from D58M. It should use D59F or the
`rho_g`-repaired D59G candidate as the base, and it should focus on the
remaining five blockers:

```text
LEV
phi_y
theta
lamb_cbl
pac
```

The strongest common thread is the active `mean_term_spread` interaction. The
remaining failed variants all have nonfinite Hessian entries involving
`mean_term_spread`; source `mean_term_spread=0.1975` itself also fails when
fixed.

## Nonclaims

```text
No final BGS model has been produced.
No full 54-parameter surface has passed.
No posterior/MCMC convergence has been claimed.
No pydsge-Dynare equivalence has been established.
No shock extraction or counterfactual readiness has been established.
This is a D59 phase close only.
```
