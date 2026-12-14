# D56H Progress Ledger

| time | event | artifact | status |
| --- | --- | --- | --- |
| 2026-06-21 start | Created D56H plan/work-order package for `phi_y` covariance localization. | `work_order.md`, `closest_known_answer_delta_record.md` | in_progress |
| 2026-06-21 build | Built package-local phi_y-freeze variant and projected 49-parameter start mode. | `run/d56h_variant_manifest.*` | completed |
| 2026-06-21 build | Built package-local phi_y-freeze variant and projected 49-parameter start mode. | `run/d56h_variant_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d56h_w49_freeze_phi_y_m4cov` for `d56h_w49_freeze_phi_y_m4cov.mod`. | `run/d56h_w49_freeze_phi_y_m4cov_stage_summary.*` | rc=124 |
| 2026-06-21 node | First D56H run reached final objective text but timed out before `_mode.mat` save/covariance artifact; approved same-variant longer bounded rerun. | `node_cards/d56h_node_001_post_optimizer_save_timeout.md` | EXPAND_NOW |
| 2026-06-21 runtime | Ran stage `d56h_w49_freeze_phi_y_m4cov_rerun2400` for `d56h_w49_freeze_phi_y_m4cov.mod`. | `run/d56h_w49_freeze_phi_y_m4cov_rerun2400_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Inspected mode artifact for `d56h_w49_freeze_phi_y_m4cov_rerun2400`. | `run/d56h_w49_freeze_phi_y_m4cov_rerun2400_mode_inspection.*` | pass=False |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d56h_w49_freeze_phi_y_m4cov_rerun2400`. | `run/d56h_w49_freeze_phi_y_m4cov_rerun2400_hessian_eigen_diagnostic.*` | min_eig=-415.9715886876581 |
| 2026-06-21 node | `phi_y` freeze repaired nonfinite Hessian entries; one negative direction remains, dominated by `LEV`; approved package-local `LEV` freeze diagnostic. | `node_cards/d56h_node_002_lev_negative_hessian_direction.md` | EXPAND_NOW |
| 2026-06-21 build | Built package-local freeze successor `d56h_w48_freeze_phi_y_lev_m4cov` dropping `LEV`. | `run/d56h_w48_freeze_phi_y_lev_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d56h_w48_freeze_phi_y_lev_m4cov` for `d56h_w48_freeze_phi_y_lev_m4cov.mod`. | `run/d56h_w48_freeze_phi_y_lev_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Inspected mode artifact for `d56h_w48_freeze_phi_y_lev_m4cov`. | `run/d56h_w48_freeze_phi_y_lev_m4cov_mode_inspection.*` | finite/PD covariance pass |
| 2026-06-21 node | Freezing `LEV` after `phi_y` repaired the D56G/D56H covariance blocker on a 48-parameter diagnostic surface. | `node_cards/d56h_node_003_w48_covariance_pass.md` | PASS_WITH_LIMITS |
| 2026-06-21 build | Built tiny mechanics variants consuming the finite/PD W48 mode. | `run/d56h_w48_freeze_phi_y_lev_mh40_manifest.tsv` | completed |
| 2026-06-21 runtime | Ran cova0 tiny mechanics variant; parser passed but Dynare refused MCMC because no Hessian/proposal was computed. | `node_cards/d56h_node_004_mh40_cova0_option_blocker.md` | FIXED_BY_COVA1 |
| 2026-06-21 runtime | Ran cova1 tiny mechanics variant consuming the finite/PD W48 mode. | `run/d56h_w48_freeze_phi_y_lev_mh40_cova1_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Inspected cova1 tiny mechanics artifacts. | `run/d56h_w48_freeze_phi_y_lev_mh40_cova1_inspection.*` | finite chain pass; posterior nonclaim |
| 2026-06-21 match | Refreshed D57 matching/gap evidence against the D56H W48 Dynare surface. | `run/d56h_d57_matching_refresh_*`, `run/d56h_d57_final_gap_ledger.tsv` | final equivalence blocked |
| 2026-06-21 runtime | Ran stage `d56h_w48_freeze_phi_y_lev_m4cov` for `d56h_w48_freeze_phi_y_lev_m4cov.mod`. | `run/d56h_w48_freeze_phi_y_lev_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Inspected mode artifact for `d56h_w48_freeze_phi_y_lev_m4cov`. | `run/d56h_w48_freeze_phi_y_lev_m4cov_mode_inspection.*` | pass=True |
| 2026-06-21 inspect | Inspected mode artifact for `d56h_w48_pre_mh40_recheck`. | `run/d56h_w48_pre_mh40_recheck_mode_inspection.*` | pass=True |
| 2026-06-21 runtime | Ran stage `d56h_w48_freeze_phi_y_lev_mh40` for `d56h_w48_freeze_phi_y_lev_mh40.mod`. | `run/d56h_w48_freeze_phi_y_lev_mh40_stage_summary.*` | rc=1 |
| 2026-06-21 runtime | Ran stage `d56h_w48_freeze_phi_y_lev_mh40_cova1` for `d56h_w48_freeze_phi_y_lev_mh40_cova1.mod`. | `run/d56h_w48_freeze_phi_y_lev_mh40_cova1_stage_summary.*` | rc=0 |
