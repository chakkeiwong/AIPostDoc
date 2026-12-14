# D58 Gap Ledger

Date: 2026-06-21

## Final D58 Verdict

```text
D58_FULL_54_SURFACE_BLOCKED_DUAL_REDUCED_BRIDGES_D58K_FIT_BEST_AND_D58M_SOURCE_PAC_PASS_WITH_LIMITS_ALL_ACTIVE_RETESTS_FAIL
```

This ledger supersedes the earlier D58 close that stopped after D58-L. The
continuation ran D58-M fixed source-calibration probes and D58-N active
restoration retests from the source-`pac` bridge. The full 54-parameter surface
remains blocked. The continuation changed the bridge-selection story from one
reduced bridge to two explicit reduced bridges:

| role | surface | fixed financial values | finite/PD | objective | mechanics |
| --- | --- | --- | --- | --- | --- |
| lowest-objective reduced bridge | `d58k_w48_lcbl_low_pac050_m4cov` | `lamb_cbl=0.1000000047150561`, `pac=0.50` | pass, min eigenvalue `0.7180966774` | `1034.2685315504782` | MH40 pass |
| source-`pac` reduced bridge | `d58m_w48_pac_source1_m4cov` | `lamb_cbl=0.1000000047150561`, `pac=1.0` | pass, min eigenvalue `0.6728457188` | `1043.7962509080` | MH40 pass |

`d58m_w48_pac_source1_m4cov` is numerically identical to the earlier
`d58_w48_ablate_lcbl_m4cov`; D58-M revalidated that low-`lamb_cbl`,
source-`pac=1.0` bridge and added the missing MH40 mechanics check.

The D58 run classified the six-parameter gap between the 54-parameter pydsge
prior surface and the 48-parameter Dynare finite/PD surface. Simple staged
restoration does not close the gap. The fit-best package-local diagnostic
surface is:

```text
lamb_cbl = 0.1000000047150561
pac = 0.50
```

## One-By-One Restoration Results

| parameter | D58 variant | result class | key evidence |
| --- | --- | --- | --- |
| `phi_y` | `d58_w49_unfreeze_phi_y_boundary_m4cov` | boundary nonfinite Hessian | active `phi_y` at lower bound; `hh=2304/2401`; 97 nonfinite entries |
| `phi_y` | `d58_w49_unfreeze_phi_y_interior_m4cov` | interior start returns to boundary | start `0.1148303626`; final `0.0010011978`; `hh=2304/2401` |
| `LEV` | `d58_w49_unfreeze_lev_m4cov` | finite but non-PD Hessian | `hh=2401/2401`; min eigenvalue `-415.9646`; negative direction dominated by `LEV` |
| `rho_g` | `d58_w49_unfreeze_rho_g_m4cov` | mode exists but covariance non-PD | final `rho_g=0.8775288`; min eigenvalue `-8.5023`; weak direction not dominated by `rho_g` |
| `lamb_cbl` | `d58_w49_unfreeze_lamb_cbl_m4cov` | boundary nonfinite Hessian | final `0.1000000047`; `hh=2304/2401`; 97 nonfinite entries |
| `theta` | `d58_w49_unfreeze_theta_m4cov` | nonfinite Hessian | final `0.9457165`; `hh=2304/2401`; reported `theta` s.d. `NaN` |
| `pac` | `d58_w49_unfreeze_pac_m4cov` | boundary nonfinite Hessian | final `0.1000000597`; `hh=2304/2401`; reported `pac` s.d. `NaN` |

## Reduced And Repair Results

| variant | active count | fixed-value change | finite/PD result | interpretation |
| --- | --- | --- | --- | --- |
| `d58_w48_retune_m4cov` | 48 | all six one-by-one implied fixed values | fail: `hh=1442/2304`, 862 nonfinite entries | objective improves to `1002.90696`, but covariance collapses |
| `d58_w48_ablate_pac_m4cov` | 48 | only `pac=0.1000000597` | fail: `hh=1679/2304`, 625 nonfinite entries | low `pac` alone breaks W48 covariance |
| `d58_w48_ablate_lcbl_m4cov` | 48 | only `lamb_cbl=0.1000000047` | pass | low `lamb_cbl` is compatible with W48 finite/PD |
| `d58i_w48_pac_fixed050_m4cov` | 48 | `pac=0.50` | pass | interior fixed `pac` repairs the low-`pac` covariance pathology diagnostically |
| `d58k_w48_lcbl_low_pac050_m4cov` | 48 | `lamb_cbl=0.1000000047`, `pac=0.50` | pass | fit-best reduced financial diagnostic surface |
| `d58m_w48_pac_source1_m4cov` | 48 | `lamb_cbl=0.1000000047`, `pac=1.0` | pass | source-`pac` bridge; same mode as `d58_w48_ablate_lcbl_m4cov`, now with MH40 pass |

## D58-J/D58-K Active Retests

| parameter | variant | result class | key evidence |
| --- | --- | --- | --- |
| `LEV` | `d58j_w49_pac050_unfreeze_lev_m4cov` | finite but non-PD | min eigenvalue `-20.8366`; weak direction dominated by `LEV`/`mean_term_spread` |
| `lamb_cbl` | `d58k_w49_lcbl_active_pac050_m4cov` | boundary nonfinite Hessian | final `0.1000000005`; `hh=2304/2401`; 97 nonfinite entries |
| `pac` | `d58k_w49_lcbl_low_pac_active_m4cov` | boundary nonfinite Hessian | final `0.1000000001`; `hh=2304/2401`; 97 nonfinite entries |

## Tiny Mechanics Checks

| variant | chain shape | finite draws | finite log posterior | accepted draws | mechanics gate |
| --- | --- | --- | --- | --- | --- |
| `d58_w48_ablate_lcbl_mh40` | `40 x 48` | `1920/1920` | `40/40` | `38/40` | pass |
| `d58i_w48_pac_fixed050_mh40` | `40 x 48` | `1920/1920` | `40/40` | `38/40` | pass |
| `d58j_w48_pac050_term_source_mh40` | `40 x 48` | `1920/1920` | `40/40` | `38/40` | pass |
| `d58k_w48_lcbl_low_pac050_mh40` | `40 x 48` | `1920/1920` | `40/40` | `38/40` | pass |
| `d58m_w48_pac_source1_mh40` | `40 x 48` | `1920/1920` | `40/40` | `38/40` | pass |

The modified harmonic mean reports `-Inf` in these tiny runs; this is
explanatory only and not a posterior-validity claim.

## Current Package-Local Dynare Surfaces

Use these only as diagnostic reduced Dynare surfaces:

```text
local_inputs/d58k_w48_lcbl_low_pac050_m4cov.mod
local_inputs/d58k_w48_lcbl_low_pac050_m4cov/Output/d58k_w48_lcbl_low_pac050_m4cov_mode.mat

local_inputs/d58m_w48_pac_source1_m4cov.mod
local_inputs/d58m_w48_pac_source1_m4cov/Output/d58m_w48_pac_source1_m4cov_mode.mat
```

These are not final BGS models. They are reduced W48 diagnostic surfaces with
`phi_y`, `LEV`, `rho_g`, and `theta` still absent from the estimated surface,
and with financial quantities fixed diagnostically. `d58k` is the lower
objective bridge; `d58m` is the source-`pac` bridge.

## D58-L Consolidated-Base Retests

| parameter | consolidated-base variant | result class | key evidence |
| --- | --- | --- | --- |
| `phi_y` | `d58l_w49_phi_y_active_from_k_m4cov` | boundary nonfinite Hessian | `phi_y=0.0010025378`; `hh=2304/2401`; 97 nonfinite entries |
| `LEV` | `d58l_w49_LEV_active_from_k_m4cov` | finite but non-PD | min eigenvalue `-20.9796202566`; weak direction dominated by `LEV` and `mean_term_spread` |
| `rho_g` | `d58l_w49_rho_g_active_from_k_m4cov` | upper-bound nonfinite Hessian | `rho_g=0.9989998908`; `hh=2304/2401`; 97 nonfinite entries |
| `theta` | `d58l_w49_theta_active_from_k_m4cov` | nonfinite Hessian | `theta=0.9525898754`; `hh=2304/2401`; 97 nonfinite entries |

## D58-M Source-Calibration Replacement Probes

| fixed replacement | variant | result class | key evidence |
| --- | --- | --- | --- |
| `phi_y=0.125` | `d58m_w48_phi_y_source0125_m4cov` | fail: nonfinite Hessian | command rc `0`; `fval=1075.0718208667`; `hh=2209/2304`; 95 nonfinite entries |
| `LEV=2.0` | `d58m_w48_lev_source2_m4cov` | fail: nonfinite Hessian | command rc `0`; `fval=1059.9583693643`; `hh=2209/2304`; 95 nonfinite entries |
| `lamb_cbl=2.0` | `d58m_w48_lcbl_source2_m4cov` | fail: bounded timeout | command rc `124`; no mode file; optimizer still near `f=1034.2698897` when timeout hit |
| `pac=1.0` | `d58m_w48_pac_source1_m4cov` | pass: finite/PD | `fval=1043.7962509080`; `hh=2304/2304`; Cholesky pass; min eigenvalue `0.6728457188` |

Only one D58-M replacement passed, so the plan did not authorize a
source-calibration combination search. The passing `pac=1.0` bridge received
the MH40 tiny mechanics check listed above.

## D58-N Source-PAC Active-Restoration Retests

The first D58-N build used variant names too long for Dynare and produced a
runner-level filename failure. That was repaired by rebuilding short-name
package-local variants. The long-name failure is not a model result.

| parameter | source-`pac` retest | result class | key evidence |
| --- | --- | --- | --- |
| `phi_y` | `d58n_phiy_m4cov` | lower-bound nonfinite Hessian | `phi_y=0.0010000542`; `hh=2304/2401`; 97 nonfinite entries |
| `LEV` | `d58n_lev_m4cov` | finite but non-PD | `LEV=3.5988964375`; min eigenvalue `-428.3779036453`; weak direction dominated by `LEV` and `mean_term_spread` |
| `rho_g` | `d58n_rhog_m4cov` | finite but non-PD | `rho_g=0.8775312574`; min eigenvalue `-8.8165211580`; weak direction involves `phiss`, `mean_term_spread`, `sig_l`, `psi`, and `e_u` |
| `theta` | `d58n_theta_m4cov` | nonfinite Hessian | `theta=0.9456770783`; `hh=2304/2401`; 97 nonfinite entries |
| `lamb_cbl` | `d58n_lcbl_m4cov` | lower-bound nonfinite Hessian | `lamb_cbl=0.1000000045`; `hh=2304/2401`; 97 nonfinite entries |
| `pac` | `d58n_pac_m4cov` | lower-bound nonfinite Hessian | `pac=0.1000002641`; `hh=2304/2401`; 97 nonfinite entries |

## Blocking Gaps

1. Full 54-parameter pydsge-Dynare equivalence is blocked on all staged
   one-by-one restorations run in D58, including consolidated-base and
   source-`pac` retests.
2. `lamb_cbl` and `pac` can be made compatible as fixed diagnostic values, but
   neither can be restored as an active parameter on the consolidated base.
3. `LEV` remains a finite non-PD leverage/term-spread curvature problem.
4. `phi_y`, `lamb_cbl`, and `pac` are explicitly boundary-seeking when active.
5. `rho_g` was active away from a hard boundary on the earlier W48 base,
   becomes upper-bound/nonfinite on the consolidated D58-K base, and becomes
   finite but non-PD on the source-`pac` bridge.
6. `theta` produces a nonfinite Hessian both before and after the D58-K
   consolidation.

## Non-Claims

No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence,
shock extraction, counterfactual, or QE/CBL headline claim is made.
