# D64 Phase Result: Remaining Active Support Debug

Date: 2026-06-22

## Verdict

```text
D64_PHASE_CLOSE_PARTIAL_REPAIR_NOT_OVERALL_GOAL_COMPLETE
D64_INTEGRATED_PAC_THETA_CANDIDATE_FINITE_PD_AND_BOUNDED_MECHANICS_PASS
ACTIVE_LAMB_CBL_REMAINS_SOURCE_BACKED_BOUNDARY_HESSIAN_BLOCKER
```

D64 continued the D61 long debugging goal after D63. It did not produce final
BGS truth or a fully active BGS posterior. It did produce a stronger
package-local candidate family for documentation/debugging: active `pac` and
active `theta` can pass finite/PD mode/covariance and bounded 40-draw Dynare
mechanics when `phi_y`, `LEV`, and `lamb_cbl` are fixed on the D63/D64
source-backed support.

## Current Best D64 Code Candidate

| role | path |
| --- | --- |
| D64 integrated mechanics `.mod` | `local_inputs/d64i_integrated_candidate_mh40.mod` |
| D64 integrated mode input | `local_inputs/d64i_integrated_candidate_mode.mat` |
| D64 finite/PD source mode | `local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat` |
| D64 data copy | `local_inputs/BGS_est_data_d64.csv` |
| D64 mechanics chain | `local_inputs/d64i_integrated_candidate_mh40/metropolis/d64i_integrated_candidate_mh40_mh1_blck1.mat` |

## Runtime Evidence

| variant | purpose | result |
| --- | --- | --- |
| `d64a_lcbl_low_support` | active `lamb_cbl` with lower support below old `0.1` bound | blocked: `lamb_cbl ~= 1e-6`, finite mode but nonfinite covariance with full `lamb_cbl` row/column |
| `d64b_pac_low_support` | active `pac` with low support, `LEV` active | blocked as joint geometry: `pac ~= 0.010`, `LEV` hit lower bound and full Hessian row |
| `d64c_theta_postmean_support` | active `theta` with admissible/posterior support, `phi_y` active | blocked as joint geometry: `theta ~= 0.762`, `phi_y` hit lower bound and full Hessian row |
| `d64e_pac_low_support_levfix` | active `pac` with `LEV` fixed at D63 mode | pass finite/PD: `pac ~= 0.00867`, Cholesky pass |
| `d64f_theta_postmean_phiyfix` | active `theta` with `phi_y` fixed at D63 mode | pass finite/PD: `theta ~= 0.76368`, Cholesky pass |
| `d64h_pac_theta_phiy_levfix` | active `pac` and `theta`, fixed `phi_y`, `LEV`, `lamb_cbl` | pass finite/PD: `pac ~= 0.00811`, `theta ~= 0.81655`, Cholesky pass |
| `d64i_integrated_candidate_mh40` | bounded mechanics from D64-H mode | pass mechanics: `x2 1720/1720` finite, `logpo2 40/40` finite |

## What D64 Repaired

- Active `pac` is not intrinsically blocked. It passes when `LEV` is fixed at
  the D63 finite/PD mode value.
- Active `theta` is not intrinsically blocked under admissible/posterior
  support. It passes when `phi_y` is fixed at the D63 finite/PD mode value.
- Active `pac` and active `theta` pass jointly when `phi_y`, `LEV`, and
  `lamb_cbl` are fixed.
- The D64-H integrated candidate has a real finite/PD covariance and a D64-I
  bounded mechanics pass.

## Remaining Blockers

| blocker | D64 status | next legitimate action |
| --- | --- | --- |
| active `lamb_cbl` | still hard-blocked: low-support probe collapsed to zero and full `lamb_cbl` Hessian row | keep `lamb_cbl` fixed in candidate family, or derive a different CBL identification/measurement/parameterization before runtime |
| joint active `phi_y` with `theta` | active `theta` pushed `phi_y` to lower-bound/full-row failure | treat as policy-rule identification coupling; next run needs a source-backed joint support/observable rationale |
| joint active `LEV` with `pac` | active `pac` pushed `LEV` to lower-bound/full-row failure | treat as leverage/PAC identification coupling; next run needs source-backed leverage support or transformed parameterization |
| pydsge-Dynare equivalence | not checked in D64 | remains a non-certificate |
| posterior validity/convergence | only 40-draw mechanics run | remains unestablished |
| shock/counterfactual readiness | not authorized and not supported by posterior evidence | remains blocked |

## Final-Code Gate Status

| gate item | D64 status |
| --- | --- |
| runnable package-local Dynare code | PASS_WITH_LIMITS: `d64i_integrated_candidate_mh40.mod` runs |
| finite/PD mode/covariance | PASS_WITH_LIMITS: D64-H mode finite/PD |
| bounded mechanics diagnostic | PASS_WITH_LIMITS: D64-I 40-draw mechanics finite |
| parameter/observable/data mapping | PARTIAL: D64 active/fixed dimensions documented; full pydsge-Dynare mapping not certified |
| exact remaining nonclaims | PASS |

## Nonclaims

```text
No final BGS model has been produced.
No full active 54-parameter surface has passed.
No posterior validity or convergence is claimed.
No pydsge-Dynare equivalence is established.
No shock extraction or counterfactual readiness is established.
No QE/CBL headline claim follows from D64.
D64 is a phase close only, not overall project completion.
```
