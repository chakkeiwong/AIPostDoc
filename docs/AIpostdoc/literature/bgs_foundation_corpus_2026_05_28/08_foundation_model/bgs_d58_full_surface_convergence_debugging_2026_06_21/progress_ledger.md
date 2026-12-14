# D58 Progress Ledger

| time | event | artifact | status |
| --- | --- | --- | --- |
| 2026-06-21 start | Created D58 supervised full-surface convergence package and copied package-local D56H W48 base/data. | `work_order.md`, `local_inputs/d58_base_w48.mod`, `local_inputs/BGS_est_data_d58.csv` | in_progress |
| 2026-06-21 build | Built staged-unfreeze variant `d58_w49_unfreeze_phi_y_boundary_m4cov` restoring `phi_y` from D56H W48 base. | `run/d58_w49_unfreeze_phi_y_boundary_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w49_unfreeze_phi_y_boundary_m4cov` for `d58_w49_unfreeze_phi_y_boundary_m4cov.mod`. | `run/d58_w49_unfreeze_phi_y_boundary_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 build | Built staged-unfreeze variant `d58_w49_unfreeze_phi_y_interior_m4cov` restoring `phi_y` from D56H W48 base. | `run/d58_w49_unfreeze_phi_y_interior_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w49_unfreeze_phi_y_interior_m4cov` for `d58_w49_unfreeze_phi_y_interior_m4cov.mod`. | `run/d58_w49_unfreeze_phi_y_interior_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 build | Built staged-unfreeze variant `d58_w49_unfreeze_lev_m4cov` restoring `LEV` from D56H W48 base. | `run/d58_w49_unfreeze_lev_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w49_unfreeze_lev_m4cov` for `d58_w49_unfreeze_lev_m4cov.mod`. | `run/d58_w49_unfreeze_lev_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58_w49_unfreeze_lev_m4cov`. | `run/d58_w49_unfreeze_lev_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built staged-unfreeze variant `d58_w49_unfreeze_rho_g_m4cov` restoring `rho_g` from D56H W48 base. | `run/d58_w49_unfreeze_rho_g_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w49_unfreeze_rho_g_m4cov` for `d58_w49_unfreeze_rho_g_m4cov.mod`. | `run/d58_w49_unfreeze_rho_g_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58_w49_unfreeze_rho_g_m4cov`. | `run/d58_w49_unfreeze_rho_g_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built staged-unfreeze variant `d58_w49_unfreeze_lamb_cbl_m4cov` restoring `lamb_cbl` from D56H W48 base. | `run/d58_w49_unfreeze_lamb_cbl_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w49_unfreeze_lamb_cbl_m4cov` for `d58_w49_unfreeze_lamb_cbl_m4cov.mod`. | `run/d58_w49_unfreeze_lamb_cbl_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58_w49_unfreeze_lamb_cbl_m4cov`. | `run/d58_w49_unfreeze_lamb_cbl_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built staged-unfreeze variant `d58_w49_unfreeze_theta_m4cov` restoring `theta` from D56H W48 base. | `run/d58_w49_unfreeze_theta_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w49_unfreeze_theta_m4cov` for `d58_w49_unfreeze_theta_m4cov.mod`. | `run/d58_w49_unfreeze_theta_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58_w49_unfreeze_theta_m4cov`. | `run/d58_w49_unfreeze_theta_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built staged-unfreeze variant `d58_w49_unfreeze_pac_m4cov` restoring `pac` from D56H W48 base. | `run/d58_w49_unfreeze_pac_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w49_unfreeze_pac_m4cov` for `d58_w49_unfreeze_pac_m4cov.mod`. | `run/d58_w49_unfreeze_pac_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58_w49_unfreeze_pac_m4cov`. | `run/d58_w49_unfreeze_pac_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built reduced-boundary retune variant `d58_w48_reduced_retune_implied_fixed_m4cov` from one-by-one fixed values. | `run/d58_w48_reduced_retune_implied_fixed_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w48_reduced_retune_implied_fixed_m4cov` for `d58_w48_reduced_retune_implied_fixed_m4cov.mod`. | `run/d58_w48_reduced_retune_implied_fixed_m4cov_stage_summary.*` | rc=1 |
| 2026-06-21 build | Built reduced-boundary retune variant `d58_w48_retune_m4cov` from one-by-one fixed values. | `run/d58_w48_retune_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w48_retune_m4cov` for `d58_w48_retune_m4cov.mod`. | `run/d58_w48_retune_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58_w48_retune_m4cov`. | `run/d58_w48_retune_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built reduced-boundary retune variant `d58_w48_ablate_pac_m4cov` from one-by-one fixed values. | `run/d58_w48_ablate_pac_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w48_ablate_pac_m4cov` for `d58_w48_ablate_pac_m4cov.mod`. | `run/d58_w48_ablate_pac_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58_w48_ablate_pac_m4cov`. | `run/d58_w48_ablate_pac_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built reduced-boundary retune variant `d58_w48_ablate_lcbl_m4cov` from one-by-one fixed values. | `run/d58_w48_ablate_lcbl_m4cov_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w48_ablate_lcbl_m4cov` for `d58_w48_ablate_lcbl_m4cov.mod`. | `run/d58_w48_ablate_lcbl_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58_w48_ablate_lcbl_m4cov`. | `run/d58_w48_ablate_lcbl_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 build | Built MH40 mechanics variant `d58_w48_ablate_lcbl_mh40` from `d58_w48_ablate_lcbl_m4cov`. | `run/d58_w48_ablate_lcbl_mh40_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58_w48_ablate_lcbl_mh40` for `d58_w48_ablate_lcbl_mh40.mod`. | `run/d58_w48_ablate_lcbl_mh40_stage_summary.*` | rc=0 |
| 2026-06-21 build | Built D58-I pac source-backed repair/discriminator variants. | `d58_pac_source_repair_ledger.md`, `run/d58i_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58i_w48_pac_fixed025_m4cov` for `d58i_w48_pac_fixed025_m4cov.mod`. | `run/d58i_w48_pac_fixed025_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58i_w48_pac_fixed025_m4cov`. | `run/d58i_w48_pac_fixed025_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58i_w48_pac_fixed050_m4cov` for `d58i_w48_pac_fixed050_m4cov.mod`. | `run/d58i_w48_pac_fixed050_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58i_w48_pac_fixed050_m4cov`. | `run/d58i_w48_pac_fixed050_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 runtime | Ran stage `d58i_w48_pac_fixed200_m4cov` for `d58i_w48_pac_fixed200_m4cov.mod`. | `run/d58i_w48_pac_fixed200_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58i_w48_pac_fixed200_m4cov`. | `run/d58i_w48_pac_fixed200_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58i_w49_pac_lb050_m4cov` for `d58i_w49_pac_lb050_m4cov.mod`. | `run/d58i_w49_pac_lb050_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58i_w49_pac_lb050_m4cov`. | `run/d58i_w49_pac_lb050_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58i_w49_pac_lb075_m4cov` for `d58i_w49_pac_lb075_m4cov.mod`. | `run/d58i_w49_pac_lb075_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58i_w49_pac_lb075_m4cov`. | `run/d58i_w49_pac_lb075_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built MH40 mechanics variant `d58i_w48_pac_fixed050_mh40` from `d58i_w48_pac_fixed050_m4cov`. | `run/d58i_w48_pac_fixed050_mh40_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58i_w48_pac_fixed050_mh40` for `d58i_w48_pac_fixed050_mh40.mod`. | `run/d58i_w48_pac_fixed050_mh40_stage_summary.*` | rc=0 |
| 2026-06-21 build | Built D58-J LEV/spread source-backed variants. | `d58j_lev_spread_source_witness.md`, `run/d58j_*_manifest.*` | completed |
| 2026-06-21 build | Built D58-J LEV/spread source-backed variants. | `d58j_lev_spread_source_witness.md`, `run/d58j_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58j_w49_pac050_unfreeze_lev_m4cov` for `d58j_w49_pac050_unfreeze_lev_m4cov.mod`. | `run/d58j_w49_pac050_unfreeze_lev_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58j_w49_pac050_unfreeze_lev_m4cov`. | `run/d58j_w49_pac050_unfreeze_lev_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58j_w48_pac050_lev_source2_m4cov` for `d58j_w48_pac050_lev_source2_m4cov.mod`. | `run/d58j_w48_pac050_lev_source2_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58j_w48_pac050_lev_source2_m4cov`. | `run/d58j_w48_pac050_lev_source2_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58j_w48_pac050_term_source_m4cov` for `d58j_w48_pac050_term_source_m4cov.mod`. | `run/d58j_w48_pac050_term_source_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58j_w48_pac050_term_source_m4cov`. | `run/d58j_w48_pac050_term_source_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 build | Built MH40 mechanics variant `d58j_w48_pac050_term_source_mh40` from `d58j_w48_pac050_term_source_m4cov`. | `run/d58j_w48_pac050_term_source_mh40_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58j_w48_pac050_term_source_mh40` for `d58j_w48_pac050_term_source_mh40.mod`. | `run/d58j_w48_pac050_term_source_mh40_stage_summary.*` | rc=0 |
| 2026-06-21 runtime | Ran stage `d58j_w48_pac050_spreads_source_m4cov` for `d58j_w48_pac050_spreads_source_m4cov.mod`. | `run/d58j_w48_pac050_spreads_source_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58j_w48_pac050_spreads_source_m4cov`. | `run/d58j_w48_pac050_spreads_source_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 build | Built D58-K consolidation and active-financial retest variants. | `d58k_consolidation_variant_manifest.md`, `run/d58k_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58k_w48_lcbl_low_pac050_m4cov` for `d58k_w48_lcbl_low_pac050_m4cov.mod`. | `run/d58k_w48_lcbl_low_pac050_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58k_w48_lcbl_low_pac050_m4cov`. | `run/d58k_w48_lcbl_low_pac050_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 build | Built MH40 mechanics variant `d58k_w48_lcbl_low_pac050_mh40` from `d58k_w48_lcbl_low_pac050_m4cov`. | `run/d58k_w48_lcbl_low_pac050_mh40_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58k_w48_lcbl_low_pac050_mh40` for `d58k_w48_lcbl_low_pac050_mh40.mod`. | `run/d58k_w48_lcbl_low_pac050_mh40_stage_summary.*` | rc=0 |
| 2026-06-21 runtime | Ran stage `d58k_w49_lcbl_active_pac050_m4cov` for `d58k_w49_lcbl_active_pac050_m4cov.mod`. | `run/d58k_w49_lcbl_active_pac050_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58k_w49_lcbl_active_pac050_m4cov`. | `run/d58k_w49_lcbl_active_pac050_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58k_w49_lcbl_low_pac_active_m4cov` for `d58k_w49_lcbl_low_pac_active_m4cov.mod`. | `run/d58k_w49_lcbl_low_pac_active_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58k_w49_lcbl_low_pac_active_m4cov`. | `run/d58k_w49_lcbl_low_pac_active_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built D58-L consolidated-base one-at-a-time active retest variants. | `run/d58l_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58l_w49_phi_y_active_from_k_m4cov` for `d58l_w49_phi_y_active_from_k_m4cov.mod`. | `run/d58l_w49_phi_y_active_from_k_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58l_w49_phi_y_active_from_k_m4cov`. | `run/d58l_w49_phi_y_active_from_k_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58l_w49_LEV_active_from_k_m4cov` for `d58l_w49_LEV_active_from_k_m4cov.mod`. | `run/d58l_w49_LEV_active_from_k_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58l_w49_LEV_active_from_k_m4cov`. | `run/d58l_w49_LEV_active_from_k_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58l_w49_rho_g_active_from_k_m4cov` for `d58l_w49_rho_g_active_from_k_m4cov.mod`. | `run/d58l_w49_rho_g_active_from_k_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58l_w49_rho_g_active_from_k_m4cov`. | `run/d58l_w49_rho_g_active_from_k_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58l_w49_theta_active_from_k_m4cov` for `d58l_w49_theta_active_from_k_m4cov.mod`. | `run/d58l_w49_theta_active_from_k_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58l_w49_theta_active_from_k_m4cov`. | `run/d58l_w49_theta_active_from_k_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built D58-M fixed source-calibration replacement probes. | `d58m_source_calibration_probe_witness.md`, `run/d58m_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58m_w48_phi_y_source0125_m4cov` for `d58m_w48_phi_y_source0125_m4cov.mod`. | `run/d58m_w48_phi_y_source0125_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58m_w48_phi_y_source0125_m4cov`. | `run/d58m_w48_phi_y_source0125_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58m_w48_lev_source2_m4cov` for `d58m_w48_lev_source2_m4cov.mod`. | `run/d58m_w48_lev_source2_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58m_w48_lev_source2_m4cov`. | `run/d58m_w48_lev_source2_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58m_w48_lcbl_source2_m4cov` for `d58m_w48_lcbl_source2_m4cov.mod`. | `run/d58m_w48_lcbl_source2_m4cov_stage_summary.*` | rc=124 |
| 2026-06-21 runtime | Ran stage `d58m_w48_pac_source1_m4cov` for `d58m_w48_pac_source1_m4cov.mod`. | `run/d58m_w48_pac_source1_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58m_w48_pac_source1_m4cov`. | `run/d58m_w48_pac_source1_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 build | Built MH40 mechanics variant `d58m_w48_pac_source1_mh40` from `d58m_w48_pac_source1_m4cov`. | `run/d58m_w48_pac_source1_mh40_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58m_w48_pac_source1_mh40` for `d58m_w48_pac_source1_mh40.mod`. | `run/d58m_w48_pac_source1_mh40_stage_summary.*` | rc=0 |
| 2026-06-21 build | Built D58-N source-pac one-at-a-time active retest variants. | `run/d58n_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58n_w49_phi_y_active_from_source_pac_m4cov` for `d58n_w49_phi_y_active_from_source_pac_m4cov.mod`. | `run/d58n_w49_phi_y_active_from_source_pac_m4cov_stage_summary.*` | rc=1 |
| 2026-06-21 build | Built D58-N source-pac one-at-a-time active retest variants. | `run/d58n_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran stage `d58n_phiy_m4cov` for `d58n_phiy_m4cov.mod`. | `run/d58n_phiy_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58n_phiy_m4cov`. | `run/d58n_phiy_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58n_lev_m4cov` for `d58n_lev_m4cov.mod`. | `run/d58n_lev_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58n_lev_m4cov`. | `run/d58n_lev_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58n_rhog_m4cov` for `d58n_rhog_m4cov.mod`. | `run/d58n_rhog_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58n_rhog_m4cov`. | `run/d58n_rhog_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58n_theta_m4cov` for `d58n_theta_m4cov.mod`. | `run/d58n_theta_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58n_theta_m4cov`. | `run/d58n_theta_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58n_lcbl_m4cov` for `d58n_lcbl_m4cov.mod`. | `run/d58n_lcbl_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58n_lcbl_m4cov`. | `run/d58n_lcbl_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran stage `d58n_pac_m4cov` for `d58n_pac_m4cov.mod`. | `run/d58n_pac_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran Hessian eigen diagnostic for `d58n_pac_m4cov`. | `run/d58n_pac_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
