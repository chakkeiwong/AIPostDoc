# BGS D115 Dual-Lane Ledger

Date: 2026-06-26

## Lane A: Restricted Posterior Protocol

| item | state from D114 | D115 action |
| --- | --- | --- |
| current restricted candidate | D75-D/D76/D77 with D110-D113 updates | verify artifacts and protocol thresholds |
| active dimensions | 45 | preserve restricted scope |
| finite mechanics | D110 finite `16384/16384`; D77 finite MH200 | preflight longer posterior protocol |
| posterior validity | not established | run only under declared diagnostics |
| nonclaim boundary | does not certify full 54-row or active `lamb_cbl` | keep separate from Lane B |

## Lane B: Active `lamb_cbl` / Full-54 Repair

| item | state from D114 | D115 action |
| --- | --- | --- |
| active `lamb_cbl` | blocked; D75 active retest collapsed near lower support/nonfinite Hessian | inspect source/code parameterization and historical node evidence |
| full 54 rows | blocked; D76 restricted to 45 rows | restore rows only with source-backed hypotheses |
| measurement/model ambiguities | `mean_l` active/watched; nominal scalar repair rejected | avoid scalar freezes; pursue joint/source geometry only |
| posterior validity | not established | no posterior claims from Lane B preflights |

## New Bug Intake

| disposition | meaning |
| --- | --- |
| `LANE_A_EXPAND_NOW` | pursue because it affects restricted posterior validity or sampler mechanics |
| `LANE_B_EXPAND_NOW` | pursue because it affects active `lamb_cbl`, full-54 restoration, or source/model parameterization |
| `RECORD_AND_DEFER` | preserve but do not pursue in this phase |
| `STOP_AND_ESCALATE` | requires senior PI decision, source edit authorization, unbounded runtime, or scientific direction change |

New bugs must be routed before runtime and must not mix lane claims.

## D115-A1 Lane A Runtime Node

| field | value |
| --- | --- |
| node_id | `D115-A1` |
| lane | Lane A restricted posterior protocol |
| baseline | D110 current-best restricted pydsge/DIME mechanics surface |
| planned artifact | `run/d115_lane_a_restricted_dime_posterior_protocol.py` |
| planned runtime | bounded author-style DIME diagnostic on package-local inputs |
| pass gate | finite log probabilities, accepted moves, max split R-hat `<= 1.20`, rough min ESS `>= 96` |
| nonclaim | no full-54, active-`lamb_cbl`, shock/counterfactual, or final BGS truth claim |

Status after execution:

| field | value |
| --- | --- |
| runtime artifact | `run/output/d115_lane_a_restricted_dime_96w512.h5` |
| finite log probabilities | `49152 / 49152` |
| accepted moves | `12964` |
| max split R-hat | `1.3949441646499776` |
| rough min ESS | `508.7580575234856` |
| primary gate | `BLOCKED_BY_RHAT` |
| disposition | `LANE_A_EXPAND_NOW` |

## D115-A2 Lane A R-Hat Localization Node

| field | value |
| --- | --- |
| node_id | `D115-A2` |
| lane | Lane A restricted posterior protocol |
| trigger | D115-A1 finite/moved run failed posterior R-hat gate |
| planned artifact | `run/d115_lane_a_rhat_window_and_source_coordinate_diagnostics.py` |
| planned action | analyze D115-A1 backend by burn-in windows and source-root coordinates |
| pass gate | post-burn raw/source-coordinate max split R-hat `<= 1.20` before any longer confirmatory rung |
| nonclaim | post-hoc chain analysis is diagnostic only and cannot certify final posterior validity |

Status after execution:

| field | value |
| --- | --- |
| full-window max split R-hat | `1.3949441646499776` |
| drop50 raw max split R-hat | `1.788487512293341` |
| drop50 source-coordinate max split R-hat | `1.4558213876848345` |
| last25 raw max split R-hat | `2.3264077782343047` |
| last25 source-coordinate max split R-hat | `1.695237371940238` |
| verdict | `D115_LANE_A_POSTERIOR_MIXING_BLOCKED_BY_PERSISTENT_GEOMETRY` |
| disposition | `LANE_A_RECORD_BLOCKER_THEN_PROCEED_TO_LANE_B` |

Lane A result: the restricted candidate is executable and finite under the
author-style DIME sampler, but the posterior gate remains blocked by persistent
mixing geometry. This does not certify posterior validity and does not decide
Lane B.

## D115-B1 Lane B Active `lamb_cbl` Source-Geometry Node

| field | value |
| --- | --- |
| node_id | `D115-B1` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | D75 active `lamb_cbl` retest collapsed to lower support with nonfinite Hessian row |
| source/code anchor | CBL incentive row `+(lamb_cbl+DYN_NU_CBL)*cbl` and old-bank net-worth row `(DYN_R-DYN_RCBL)/DYN_Y*cbl(-1)` |
| hypothesis | active `lamb_cbl` is weakly identified or boundary-prone because the CBL marginal-value channel overlaps with CBL shock/observable/net-worth channels |
| planned artifact | `run/d115_lane_b_lamb_cbl_source_geometry_audit.py` |
| planned action | inspect source YAML/Dynare rows, prior/mode artifacts, and D75 Hessian evidence; create a source-backed hypothesis card before any new runtime |
| nonclaim | no active-`lamb_cbl` repair or full-54 restoration unless a later bounded runtime node passes |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B1_ACTIVE_LAMBCBL_SOURCE_GEOMETRY_BLOCKER_STRENGTHENED` |
| hessian evidence | `lamb_cbl row_nonfinite=44, col_nonfinite=44` |
| source/code anchor | `(lamb_cbl+DYN_NU_CBL)*cbl` CBL incentive row |
| D76 row status | `lamb_cbl` removed in restricted 45-row surface |
| next frontier | `D115_B2_PACKAGE_LOCAL_LAMBCBL_CONDITIONAL_PROFILE` |

## D115-B2 Conditional `lamb_cbl` Profile Node

| field | value |
| --- | --- |
| node_id | `D115-B2` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B1 source-geometry blocker strengthened |
| planned artifact | `run/d115_lane_b_lamb_cbl_conditional_profile.py` |
| planned action | evaluate conditional pydsge log-kernel profile over boundary-to-prior-center `lamb_cbl` values with D75-D values otherwise fixed |
| pass gate | interior finite profile with credible improvement over fixed-low value before any active-restoration runtime node |
| nonclaim | conditional profile does not repair active estimation or restore full 54-row model |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B2_LAMBCBL_PROFILE_SUPPORTS_FIXED_OR_BOUNDARY_NONIDENTIFICATION` |
| finite profile points | `15 / 15` |
| best conditional value | `lamb_cbl=1e-6` |
| fixed-low value | `lamb_cbl=0.149` |
| best minus fixed-low log kernel | `0.7429385730574722` |
| best minus prior-center log kernel | `16.92571166978314` |
| disposition | no interior active-restoration node nominated; preserve `lamb_cbl` as boundary/nonidentification blocker |

## D115-B3 Remaining Removed-Row Conditional Profile Node

| field | value |
| --- | --- |
| node_id | `D115-B3` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B2 closed `lamb_cbl` as boundary/nonidentification evidence; full 54-row gap still has eight removed rows |
| rows | `zeta_w`, `rho_g`, `rho_i`, `rho_z`, `rho_w`, `rho_gz`, `mean_term_spread`, `mean_spread` |
| planned artifact | `run/d115_lane_b_remaining_removed_rows_profile.py` |
| planned action | evaluate package-local conditional pydsge profiles for each remaining removed row around source/fixed/prior values with D75-D active vector fixed |
| pass gate | classify each row as source-fixed supported, boundary-prone, profile-wants-restoration, or runtime-blocked |
| nonclaim | conditional row profiles do not restore a full active 54-row model or certify posterior validity |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B3_REMAINING_ROWS_NOMINATE_RESTORATION_OR_REFIT_NODES` |
| source-fixed/nearly supported rows | `zeta_w`, `rho_i`, `rho_w`, `mean_term_spread`, `mean_spread` |
| boundary-prone rows | `rho_g`, `rho_z` |
| restoration/refit row | `rho_gz` |
| next frontier | `D115-B4` joint shock-process block profile |

## D115-B4 Joint Shock-Process Block Profile Node

| field | value |
| --- | --- |
| node_id | `D115-B4` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B3 found high-persistence boundary profiles for `rho_g/rho_z` and mild `rho_gz` refit evidence |
| source/code anchor | BGS YAML `z = rho_z*z(-1) + e_z`; `g = rho_g*g(-1) + e_g + rho_gz*e_z`; SW comparator `g = crhog*g(-1) + eg + cgy*ea` |
| prior evidence anchor | D59 repaired active `rho_g` from the D59F base at `rho_g ~= 0.9241167056794368`; source `rho_gz=0.01` alone was not a blocker |
| planned artifact | `run/d115_lane_b_joint_shock_block_profile.py` |
| planned action | evaluate named package-local conditional shock-block hypotheses against the D75-D restricted pydsge surface |
| pass gate | classify whether shock-block evidence supports preserving source fixed values, updating fixed shock calibrations, or later active restoration/refit nodes |
| nonclaim | conditional shock-block profile does not restore a full active 54-row model or certify posterior validity |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B4_SHOCK_BLOCK_NOMINATES_SOURCE_COMPARATOR_UPDATE` |
| finite profile points | `12 / 12` |
| best point | `sw_prior_center_coupling`: `rho_g=0.993`, `rho_z=0.9676`, `rho_gz=0.5` |
| best-minus-source log kernel | `81.91966565305961` |
| next frontier | `D115-B5` shock-updated restricted-candidate mechanics diagnostic |

## D115-B5 Shock-Updated Restricted Candidate Mechanics Node

| field | value |
| --- | --- |
| node_id | `D115-B5` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B4 nominated a source/comparator-backed shock-block update |
| candidate shock block | `rho_g=0.993`, `rho_z=0.9676`, `rho_gz=0.5` |
| baseline/comparator | D115-A1 D75-D restricted candidate and B4 BGS source shock point |
| planned artifact | `run/d115_lane_b_shock_updated_candidate_dime_diagnostic.py` |
| planned action | run bounded author-style DIME mechanics diagnostic on a package-local shock-updated restricted YAML |
| pass gate | finite setup, finite chain, accepted moves, split R-hat/ESS diagnostics, and explicit posterior/nonposterior verdict |
| nonclaim | mechanics success does not repair active `lamb_cbl`, restore full 54 rows, or prove final BGS truth |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B5_SHOCK_UPDATED_CANDIDATE_RUNNABLE_BUT_MIXING_BLOCKED` |
| finite log probabilities | `16384 / 16384` |
| accepted moves | `5585` |
| acceptance fraction | `0.34088134765625` |
| rough min ESS | `275.4616293547109` |
| max split R-hat | `1.4508676342223708` |
| next frontier | `D115-B6` shock-updated mixing and `lamb_cbl` interaction diagnostics |

## D115-B6 Shock-Updated Mixing And `lamb_cbl` Interaction Nodes

| field | value |
| --- | --- |
| node_id | `D115-B6a` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B5 finite/moving run failed the R-hat gate |
| planned artifact | `run/d115_lane_b6a_shock_updated_rhat_localization.py` |
| planned action | post-hoc window/source-coordinate R-hat localization on the B5 HDF backend |
| pass gate | classify B5 R-hat failure as early-window/root-coordinate artifact or persistent geometry |
| nonclaim | post-hoc diagnostics do not certify posterior validity |

| field | value |
| --- | --- |
| node_id | `D115-B6b` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B5 shock-updated restricted candidate changes the macro-shock surface, so the B2 `lamb_cbl` boundary result must be retested under the new source/comparator-backed surface |
| planned artifact | `run/d115_lane_b6b_shock_updated_lamb_cbl_profile.py` |
| planned action | conditional `lamb_cbl` profile with B4/B5 shock block held fixed |
| pass gate | classify whether `lamb_cbl` remains boundary/fixed-supported or nominates an interior restoration node under the shock update |
| nonclaim | conditional profile does not repair active `lamb_cbl` or restore the full 54-row model |

Status after execution:

| field | value |
| --- | --- |
| B6a verdict | `D115_B6A_B5_MIXING_BLOCKED_BY_PERSISTENT_GEOMETRY` |
| B6a drop50 raw max R-hat | `1.9695117511318148` |
| B6a last25 raw max R-hat | `2.548805586882702` |
| B6b verdict | `D115_B6B_LAMBCBL_REMAINS_FIXED_OR_BOUNDARY_NONIDENTIFIED_UNDER_SHOCK_UPDATE` |
| B6b best `lamb_cbl` | `1e-6` |
| B6b best-minus-fixed-low | `0.8228202312692474` |
| next frontier | `D115-B7` shock-updated active-block conditional profiles |

## D115-B7 Shock-Updated Active-Block Conditional Profile Node

| field | value |
| --- | --- |
| node_id | `D115-B7` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B6a persistent geometry and B6b non-`lamb_cbl` boundary result |
| target block | `pac`, `LEV`, `theta`, `phi_y`, `rho_lk`, `rho_p`, `zeta_p`, `i_w`, `mu_w`, `mean_term_spread` |
| source/code anchor | BGS YAML rows for portfolio adjustment, leverage, banker survival, Taylor/spread rule, liquidity-persistence, markup persistence/stickiness, and long-bond spread mean |
| planned artifact | `run/d115_lane_b7_shock_updated_active_block_profiles.py` |
| planned action | bounded one-parameter conditional profiles under the B4/B5 shock-updated restricted candidate |
| pass gate | classify each target as current/source-supported, boundary-prone, profile-update candidate, or runtime-blocked |
| nonclaim | conditional profiles do not establish posterior validity or a final full-54 model |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B7_ACTIVE_BLOCK_NOMINATES_CANDIDATE_UPDATE_OR_REFIT_NODES` |
| profile rows | `92` |
| current/source-supported rows | `9` |
| update/refit nominations | `phi_y=0`, `rho_lk=0.95` |
| next frontier | `D115-B8` joint active-mode override and bounded mechanics diagnostic |

## D115-B8 Joint Active-Block Update Diagnostic Node

| field | value |
| --- | --- |
| node_id | `D115-B8` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B7 nominated `phi_y=0` and `rho_lk=0.95` as active profile-update candidates |
| active-mode override | `phi_y=0`, `rho_lk=0.95` |
| baseline/comparator | B5 shock-updated projected mode |
| planned artifact | `run/d115_lane_b8_joint_active_update_dime_diagnostic.py` |
| planned action | finite joint profile gate, then bounded DIME mechanics if gate passes |
| pass gate | finite/moving chain plus split R-hat/ESS diagnostics; otherwise classify runtime or mixing blocker |
| nonclaim | active-mode override is not an optimized mode, final parameter default, posterior validity, or full-54 model |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B8_JOINT_ACTIVE_UPDATE_RUNNABLE_BUT_MIXING_BLOCKED` |
| joint profile delta vs B5 | `4.485096744086036` |
| finite log probabilities | `16384 / 16384` |
| accepted moves | `5681` |
| acceptance fraction | `0.34674072265625` |
| rough min ESS | `325.3206322844695` |
| max split R-hat | `1.3882287417397507` |
| B8 minus B5 max split R-hat | `-0.06263889248262` |
| next frontier | `D115-B9` B8 window/source-coordinate mixing localization |

## D115-B9 B8 Mixing Localization Node

| field | value |
| --- | --- |
| node_id | `D115-B9` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B8 finite/moving active-mode override improved B5 but failed R-hat gate |
| backend | `run/output/d115_lane_b8_phi0_rholk095_dime_64w256.h5` |
| planned artifact | `run/d115_lane_b9_b8_rhat_localization.py` |
| planned action | no-new-MCMC window and source-coordinate R-hat localization on B8 backend |
| pass gate | drop-50 and last-25 raw/source-coordinate max split R-hat `<= 1.20` before any confirmatory B8 rung |
| nonclaim | post-hoc localization does not certify posterior validity, final defaults, active `lamb_cbl`, or full-54 truth |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B9_B8_MIXING_BLOCKED_BY_PERSISTENT_GEOMETRY` |
| drop50 raw max split R-hat | `1.8913858616645867` |
| drop50 source-coordinate max split R-hat | `1.7237913634016884` |
| last25 raw max split R-hat | `2.459053680974305` |
| last25 source-coordinate max split R-hat | `2.194417051162365` |
| next frontier | `D115-B10` source-backed active-geometry profile |

## D115-B10 B8 Active-Geometry Source Profile Node

| field | value |
| --- | --- |
| node_id | `D115-B10` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B9 persistent-geometry offender set under B8 active-mode base |
| target block | `phiss`, `i_p`, `rho_r`, `mu_p`, `theta`, `rho`, `kap_tau`, `psi`, `rho_u`, `rho_cbl`, `phi_dy`, `phi_pi`, `zeta_p`, `LEV`, `rootb1`, `rootb2`, `rootk1`, `rootk2`, `mean_l` |
| source/code anchor | BGS YAML equations/prior rows for investment adjustment, NKPC, Taylor rule, shock processes, fiscal feedback, banker survival/leverage, QE roots, and labor observation |
| planned artifact | `run/d115_lane_b10_b8_active_geometry_profiles.py` |
| planned action | bounded one-parameter conditional profiles around the B8 active-mode base vector |
| pass gate | classify each target and nominate only source/profile-backed next candidate nodes |
| nonclaim | conditional profiles do not certify posterior validity, optimized mode, final defaults, active `lamb_cbl`, or full-54 truth |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B10_ACTIVE_GEOMETRY_NOMINATES_NEXT_CANDIDATE_UPDATE` |
| profile rows | `147` |
| B8-supported/nearly-supported rows | `18` |
| update/refit nominations | `phiss=8.0` |
| phiss best-minus-B8-base | `3.814010238682954` |
| next frontier | `D115-B11` joint `phiss` active-mode update diagnostic |

## D115-B11 Joint `phiss` Active-Mode Update Diagnostic Node

| field | value |
| --- | --- |
| node_id | `D115-B11` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B10 nominated `phiss=8.0` as the only active-geometry profile-update row around B8 |
| active-mode override | `phi_y=0`, `rho_lk=0.95`, `phiss=8.0` |
| baseline/comparator | B8 active-mode candidate |
| planned artifact | `run/d115_lane_b11_phiss8_active_update_dime_diagnostic.py` |
| planned action | finite joint profile gate, then bounded DIME mechanics if gate passes |
| pass gate | finite/moving chain plus split R-hat/ESS diagnostics; otherwise classify runtime or mixing blocker |
| nonclaim | active-mode override is not an optimized mode, final parameter default, posterior validity, or full-54 model |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B11_PHISS8_ACTIVE_UPDATE_RUNNABLE_BUT_MIXING_BLOCKED` |
| candidate delta vs B8 | `3.814010238682954` |
| finite log probabilities | `16384 / 16384` |
| accepted moves | `5859` |
| acceptance fraction | `0.35760498046875` |
| rough min ESS | `272.1373637436677` |
| max split R-hat | `1.4576975126168563` |
| B11 minus B8 max split R-hat | `0.06946877087710557` |
| next frontier | `D115-B12` B11 window/source-coordinate mixing localization |

## D115-B12 B11 Mixing Localization Node

| field | value |
| --- | --- |
| node_id | `D115-B12` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B11 finite/moving `phiss=8` active-mode override improved local log kernel but worsened R-hat versus B8 |
| backend | `run/output/d115_lane_b11_phi0_rholk095_phiss8_dime_64w256.h5` |
| planned artifact | `run/d115_lane_b12_b11_rhat_localization.py` |
| planned action | no-new-MCMC window and source-coordinate R-hat localization on B11 backend |
| pass gate | drop-50 and last-25 raw/source-coordinate max split R-hat `<= 1.20` before any confirmatory B11 rung |
| nonclaim | post-hoc localization does not certify posterior validity, final defaults, active `lamb_cbl`, or full-54 truth |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B12_B11_MIXING_BLOCKED_BY_PERSISTENT_GEOMETRY` |
| drop50 raw max split R-hat | `1.8389359161261876` |
| drop50 source-coordinate max split R-hat | `1.813906935247213` |
| last25 raw max split R-hat | `2.603538956634216` |
| last25 source-coordinate max split R-hat | `2.390535663479582` |
| next frontier | `D115-B13` source-backed B11 interaction profile |

## D115-B13 B11 Interaction Source Profile Node

| field | value |
| --- | --- |
| node_id | `D115-B13` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B12 persistent-geometry offender set under B11 active-mode base |
| target block | `mean_l`, `rho_p`, `theta`, `rho_lk`, `LEV`, `i_w`, `rho_r`, `rootb2`, `zeta_p`, `kap_tau`, `sig_lk`, `phi_y`, `sig_r`, `sig_z`, `mean_Pi`, `sig_i`, `phiss`, `mu_p`, `sig_cbl`, `sig_qe_k`, `phi_sprd`, `pac`, `sig_u`, `phi_pi`, `sig_l` |
| source/code anchor | BGS YAML equation/calibration/prior rows for measurement means, Taylor/spread rule, shock covariances, liquidity/QE shocks, bank/portfolio rows, and nominal/price blocks |
| planned artifact | `run/d115_lane_b13_b11_interaction_profiles.py` |
| planned action | bounded one-parameter conditional profiles around the B11 active-mode base vector |
| pass gate | classify each target and nominate only source/profile-backed next candidate nodes |
| nonclaim | conditional profiles do not certify posterior validity, optimized mode, final defaults, active `lamb_cbl`, or full-54 truth |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B13_INTERACTION_PROFILE_NO_SCALAR_FIX_FOUND` |
| profile rows | `197` |
| B11-supported/nearly-supported rows | `24` |
| source-supported rows | `1` (`sig_z`) |
| update/refit nominations | none |
| next frontier | `D115-B14` backend geometry and best-point audit |

## D115-B14 Backend Geometry And Best-Point Audit Node

| field | value |
| --- | --- |
| node_id | `D115-B14` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B13 found no source-backed scalar offender profile fix around B11 despite persistent geometry |
| target backends | B8 and B11 completed DIME backends |
| planned artifact | `run/d115_lane_b14_backend_geometry_best_point_audit.py` |
| planned action | no-new-MCMC center-vs-best sampled point and log-prob trajectory audit |
| pass gate | classify whether recentered bounded diagnostic rung is justified by existing backend evidence |
| nonclaim | best sampled point is not an optimized mode, posterior validity, final default, active `lamb_cbl`, or full-54 truth |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B14_BACKEND_GEOMETRY_DOES_NOT_NOMINATE_SAFE_RECENTERING` |
| B8 best-minus-center target | `8.286354796828618` |
| B8 best-minus-center raw log probability | `8.923327936516444` |
| B11 best-minus-center target | `8.820248658955052` |
| B11 best-minus-center raw log probability | `9.040985353754309` |
| recenter gate | target delta `>=10.0` and raw log-prob delta `>=5.0` |
| next frontier | `D115-B15` chain geometry and drift audit |

## D115-B15 Chain Geometry And Drift Audit Node

| field | value |
| --- | --- |
| node_id | `D115-B15` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B14 found moderate uphill movement but no safe recenter gate pass |
| target backends | B8 and B11 completed DIME backends |
| planned artifact | `run/d115_lane_b15_chain_geometry_drift_audit.py` |
| planned action | no-new-MCMC per-chain drift, clustering, top-point dispersion, and log-prob trajectory audit |
| pass gate | classify the next method node as recenter-probe, sampler-geometry-probe, or phase-close method blocker |
| nonclaim | chain geometry audit does not certify posterior validity, optimized mode, final defaults, active `lamb_cbl`, or full-54 truth |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B15_CHAIN_GEOMETRY_METHOD_BLOCKER_WITHOUT_SAFE_NEXT_RUNTIME` |
| B8 geometry class | `local_persistent_mixing_without_clear_recenter` |
| B8 terminal-window improvement | `16.047387364276915` |
| B8 late-best fraction | `0.328125` |
| B11 geometry class | `local_persistent_mixing_without_clear_recenter` |
| B11 terminal-window improvement | `14.382015622359859` |
| B11 late-best fraction | `0.28125` |
| strict classifier next frontier | `D115_PHASE_CLOSE_METHOD_GEOMETRY_BLOCKER` |
| supervisor audit | B15 blocks promoted recentering, but does not forbid a diagnostic-only B11-best recenter sensitivity probe under the active 8-hour goal. |
| next frontier | `D115-B16` diagnostic-only B11 best-point recenter sensitivity probe |

## D115-B16 B11 Best-Point Recenter Sensitivity Probe

| field | value |
| --- | --- |
| node_id | `D115-B16` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B15 found persistent local mixing and B11's best sampled point dominates B8's best sampled point, but strict safe-recenter promotion gate did not pass |
| recenter source | full raw/coordinate vector reconstructed from `run/output/d115_lane_b11_phi0_rholk095_phiss8_dime_64w256.h5` |
| baseline/comparator | B8, B11, B14, B15 |
| planned artifact | `run/d115_lane_b16_b11_best_recenter_sensitivity_probe.py` |
| planned action | bounded author-style DIME mechanics centered at the B11 best sampled point |
| pass gate | finite/moving chain plus split R-hat/ESS diagnostics; compare directly to B8/B11 and classify accepted/improved-still-blocked/no-improvement |
| nonclaim | diagnostic-only recentering does not certify posterior validity, optimized mode, final defaults, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B16_RECENTER_PROBE_RUNNABLE_BUT_STILL_METHOD_GEOMETRY_BLOCKED` |
| finite log probabilities | `16384 / 16384` |
| accepted moves | `5789` |
| acceptance fraction | `0.35333251953125` |
| rough min ESS | `294.6652683117425` |
| max split R-hat | `1.4101998942246547` |
| B16 minus B11 max split R-hat | `-0.04749761839220157` |
| B16 minus B8 max split R-hat | `0.021971152484904` |
| best log probability | `-1029.8973765246585` |
| reconstructed B11 best-point round-trip gap | `0.1356152223745144` |
| next frontier | `D115-B17` sorted-root transform quotient audit |

## D115-B17 Sorted-Root Transform Quotient Audit

| field | value |
| --- | --- |
| node_id | `D115-B17` |
| lane | Lane B active `lamb_cbl` / full-54 repair |
| trigger | B16 remained mixing-blocked and exposed a nonzero best-point coordinate/raw/coordinate round-trip gap |
| target | D110 `DualSortedRootWrapper` root sorting and target accounting for B11/B16 backends |
| planned artifact | `run/d115_lane_b17_sorted_root_transform_quotient_audit.py` |
| planned action | no-new-MCMC audit of root-label swaps, prior symmetry, original-vs-canonical coordinates, target equality, and R-hat under canonical sorted coordinates |
| pass gate | classify as expected quotient geometry, transform-accounting bug, or insufficient evidence |
| nonclaim | transform audit does not certify posterior validity, optimized modes, final defaults, active `lamb_cbl`, full-54 truth, shock extraction, or counterfactual readiness |

Status after execution:

| field | value |
| --- | --- |
| verdict | `D115_B17_ROUNDTRIP_GAP_EXPECTED_SORTED_ROOT_QUOTIENT_GEOMETRY` |
| B11 max coordinate gap | `1.1144546850451558`, all in root slots |
| B16 max coordinate gap | `1.1278431907833917`, all in root slots |
| non-root max coordinate gap | `<= 7.993605777301127e-15` |
| bond-root swap fraction | `0.0` for B11 and B16 |
| capital-root swap fraction | `0.68353271484375` for B11; `0.8421630859375` for B16 |
| root prior symmetry | `rootb1/rootb2` and `rootk1/rootk2` have identical beta priors |
| target invariance | canonical-minus-original target differences are numerical noise, max about `3.115019353572279e-11` in sampled probes |
| transform/accounting disposition | no transform-accounting bug found; round-trip gap is expected sorted-root quotient geometry |
| next frontier | `D115_PHASE_CLOSE_METHOD_GEOMETRY_BLOCKER` |

## D115 Phase Close

| field | value |
| --- | --- |
| phase close verdict | `D115_DUAL_LANE_CLOSED_WITH_POSTERIOR_METHOD_GEOMETRY_BLOCKER` |
| Lane A status | restricted current-best candidate is finite/moving, but posterior gate fails: A1 max split R-hat `1.3949441646499776`; A2 shows persistent geometry, not burn-in-only |
| Lane B status | active/full-54 restoration remains unresolved; `lamb_cbl` is boundary/nonidentified, shock/active-block candidate updates are finite but mixing-blocked |
| best Lane B finite artifact | B16 recentered B11-best backend, log-prob max `-1029.8973765246585`, acceptance `0.35333251953125`, rough min ESS `294.6652683117425`, max split R-hat `1.4101998942246547` |
| current best code artifacts | `run/d115_lane_b16_b11_best_recenter_sensitivity_probe.py`; `run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5`; B8/B11 scripts and backends remain comparator artifacts |
| final-code gate | failed: no posterior-valid finite/PD/mixing-accepted model; full-54 active `lamb_cbl` not restored |
| final-doc gate | failed: no final resolved code candidate; report can document blocker only |
| remaining blocker | posterior/method geometry for a 45-dimensional restricted surface plus unresolved active/full-54 `lamb_cbl` design/nonidentification |
| senior-PI decision needed | choose whether the next phase is a sampler/method protocol, a return to Dynare/pydsge matching, or a model-design decision on active `lamb_cbl` |
| nonclaim | this phase close is not final BGS code, final BGS document, posterior validity, full-54 truth, shock extraction, or counterfactual readiness |
