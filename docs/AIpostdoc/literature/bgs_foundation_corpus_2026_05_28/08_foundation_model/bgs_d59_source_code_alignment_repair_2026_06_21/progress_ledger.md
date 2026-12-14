# D59 Progress Ledger

| time | action | artifact | status |
| --- | --- | --- | --- |
| 2026-06-21 setup | Created D59 package scaffold and plan with source-first evidence contract. | `README.md`, `work_order.md`, plan file | completed |

| 2026-06-21 build | Built D59 Node 001 true source-spread freeze variants for `LEV` and `rho_g`. | `run/d59a_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran D59 stage `d59a_lev_spr2_m4cov` for `d59a_lev_spr2_m4cov.mod`. | `run/d59a_lev_spr2_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59a_lev_spr2_m4cov`. | `run/d59a_lev_spr2_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59a_lev_spr3_m4cov` for `d59a_lev_spr3_m4cov.mod`. | `run/d59a_lev_spr3_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59a_lev_spr3_m4cov`. | `run/d59a_lev_spr3_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59a_rhog_spr08_m4cov` for `d59a_rhog_spr08_m4cov.mod`. | `run/d59a_rhog_spr08_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59a_rhog_spr08_m4cov`. | `run/d59a_rhog_spr08_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59a_rhog_spr05_m4cov` for `d59a_rhog_spr05_m4cov.mod`. | `run/d59a_rhog_spr05_m4cov_stage_summary.*` | rc=-11 |
| 2026-06-21 build | Built D59 Node 004 source-coupled `rho_g`/`rho_gz` variants. | `run/d59b_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran D59 stage `d59b_rg08_gz01_spr_m4cov` for `d59b_rg08_gz01_spr_m4cov.mod`. | `run/d59b_rg08_gz01_spr_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59b_rg08_gz01_spr_m4cov`. | `run/d59b_rg08_gz01_spr_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59b_rg05_gz01_spr_m4cov` for `d59b_rg05_gz01_spr_m4cov.mod`. | `run/d59b_rg05_gz01_spr_m4cov_stage_summary.*` | rc=124 |
| 2026-06-21 build | Built D59 Node 005 corrected source-coupled surface variants. | `run/d59c_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran D59 stage `d59c_bridge45_gzspr_m4cov` for `d59c_bridge45_gzspr_m4cov.mod`. | `run/d59c_bridge45_gzspr_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59c_bridge45_gzspr_m4cov`. | `run/d59c_bridge45_gzspr_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59c_srcfix45_gzspr_m4cov` for `d59c_srcfix45_gzspr_m4cov.mod`. | `run/d59c_srcfix45_gzspr_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59c_srcfix45_gzspr_m4cov`. | `run/d59c_srcfix45_gzspr_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built D59 Node 006 source-coupled failure-localization variants. | `run/d59d_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran D59 stage `d59d_gzonly47_m4cov` for `d59d_gzonly47_m4cov.mod`. | `run/d59d_gzonly47_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59d_gzonly47_m4cov`. | `run/d59d_gzonly47_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 runtime | Ran D59 stage `d59d_spronly46_m4cov` for `d59d_spronly46_m4cov.mod`. | `run/d59d_spronly46_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59d_spronly46_m4cov`. | `run/d59d_spronly46_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59d_termonly47_m4cov` for `d59d_termonly47_m4cov.mod`. | `run/d59d_termonly47_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59d_termonly47_m4cov`. | `run/d59d_termonly47_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59d_spreadonly47_m4cov` for `d59d_spreadonly47_m4cov.mod`. | `run/d59d_spreadonly47_m4cov_stage_summary.*` | rc=1 |
| 2026-06-21 build | Built D59 Node 007 spread-start localization variants. | `run/d59e_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran D59 stage `d59e_spreadonly_termsrc47_m4cov` for `d59e_spreadonly_termsrc47_m4cov.mod`. | `run/d59e_spreadonly_termsrc47_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59e_spreadonly_termsrc47_m4cov`. | `run/d59e_spreadonly_termsrc47_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 runtime | Ran D59 stage `d59e_spreadonly_termprior47_m4cov` for `d59e_spreadonly_termprior47_m4cov.mod`. | `run/d59e_spreadonly_termprior47_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59e_spreadonly_termprior47_m4cov`. | `run/d59e_spreadonly_termprior47_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 runtime | Ran D59 stage `d59e_termonly_spreadprior47_m4cov` for `d59e_termonly_spreadprior47_m4cov.mod`. | `run/d59e_termonly_spreadprior47_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59e_termonly_spreadprior47_m4cov`. | `run/d59e_termonly_spreadprior47_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59e_termonly_spreadsrc47_m4cov` for `d59e_termonly_spreadsrc47_m4cov.mod`. | `run/d59e_termonly_spreadsrc47_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59e_termonly_spreadsrc47_m4cov`. | `run/d59e_termonly_spreadsrc47_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 build | Built D59 Node 008 source mean-spread plus source-rho_gz combination variants. | `run/d59f_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran D59 stage `d59f_spreadgz_termsrc46_m4cov` for `d59f_spreadgz_termsrc46_m4cov.mod`. | `run/d59f_spreadgz_termsrc46_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59f_spreadgz_termsrc46_m4cov`. | `run/d59f_spreadgz_termsrc46_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 runtime | Ran D59 stage `d59f_spreadgz_termprior46_m4cov` for `d59f_spreadgz_termprior46_m4cov.mod`. | `run/d59f_spreadgz_termprior46_m4cov_stage_summary.*` | rc=-11 |
| 2026-06-21 build | Built D59 Node 009 one-at-a-time six-blocker retests from D59F finite base. | `run/d59g_*_manifest.*` | completed |
| 2026-06-21 runtime | Ran D59 stage `d59g_lev_from_f46_m4cov` for `d59g_lev_from_f46_m4cov.mod`. | `run/d59g_lev_from_f46_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59g_lev_from_f46_m4cov`. | `run/d59g_lev_from_f46_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59g_rhog_from_f46_m4cov` for `d59g_rhog_from_f46_m4cov.mod`. | `run/d59g_rhog_from_f46_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59g_rhog_from_f46_m4cov`. | `run/d59g_rhog_from_f46_m4cov_hessian_eigen_diagnostic.*` | finite_pd=True |
| 2026-06-21 runtime | Ran D59 stage `d59g_pac_from_f46_m4cov` for `d59g_pac_from_f46_m4cov.mod`. | `run/d59g_pac_from_f46_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59g_pac_from_f46_m4cov`. | `run/d59g_pac_from_f46_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59g_lcbl_from_f46_m4cov` for `d59g_lcbl_from_f46_m4cov.mod`. | `run/d59g_lcbl_from_f46_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59g_lcbl_from_f46_m4cov`. | `run/d59g_lcbl_from_f46_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59g_theta_from_f46_m4cov` for `d59g_theta_from_f46_m4cov.mod`. | `run/d59g_theta_from_f46_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59g_theta_from_f46_m4cov`. | `run/d59g_theta_from_f46_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
| 2026-06-21 runtime | Ran D59 stage `d59g_phiy_from_f46_m4cov` for `d59g_phiy_from_f46_m4cov.mod`. | `run/d59g_phiy_from_f46_m4cov_stage_summary.*` | rc=0 |
| 2026-06-21 inspect | Ran D59 Hessian eigen diagnostic for `d59g_phiy_from_f46_m4cov`. | `run/d59g_phiy_from_f46_m4cov_hessian_eigen_diagnostic.*` | finite_pd=False |
