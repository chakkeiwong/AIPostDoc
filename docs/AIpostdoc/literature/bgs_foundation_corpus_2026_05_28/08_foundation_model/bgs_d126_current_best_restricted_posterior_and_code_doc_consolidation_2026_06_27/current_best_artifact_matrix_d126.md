# D126 Current-Best Artifact Matrix

Date: 2026-06-27

## Current Best Code

| artifact | status | role |
| --- | --- | --- |
| `../bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod` | runnable restricted candidate ancestor | leading restricted model with active `phi_y`, `LEV`, `pac`, and `theta`; fixed `lamb_cbl=0.149`. |
| `../bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint_mode.mat` | mode artifact | mode used by later restricted mapping and posterior diagnostics. |
| `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` | restricted pydsge surface | 45-dimensional package-local pydsge representation of D75-D. |
| `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod` | matched-H replay | Dynare/pydsge objective-accounting bridge for D75-D. |
| `../bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200.mod` | bounded Dynare mechanics check | finite bounded MH mechanics only; not posterior validity. |
| `../bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d63_matched_finite_family.mod` | matched finite-family Dynare code | D63 family: active `phi_y`/`LEV`, source-fixed `lamb_cbl`, `pac`, `theta`, `zeta_w`, `rho_i`, `rho_w`, and `rho_z`. |
| `../bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/local_inputs/d74_d64_matched_finite_family.mod` | matched finite-family Dynare code | D64 family: active `pac`/`theta`, fixed `phi_y`, `LEV`, `lamb_cbl`, `zeta_w`, `rho_i`, `rho_w`, and `rho_z`. |

## Current Posterior Evidence

| artifact | status | role |
| --- | --- | --- |
| `../bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27/run/output/d125_long_64w8192_4p_seed12511_64w8192_4p.h5` | completed long restricted posterior backend | seed `12511`, `8192/8192`, finite, acceptance `0.1910`, min `nsteps/(50*tau)=0.8125`. |
| `../bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27/run/output/d125_long2_64w8192_4p_seed12512_64w8192_4p.h5` | completed long restricted posterior backend | seed `12512`, `8192/8192`, finite, acceptance `0.1894`, min `nsteps/(50*tau)=0.5010`. |
| `../bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27/run/d125_two_long_replicate_comparison_result.json` | accepted restricted-lane report gate | finite, acceptance, tau-reportable, best-log-probability, and parameter-spread checks pass; tau-strong fails. |
| `../bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27/run/d125_two_long_parameter_spread_summary.tsv` | replicate compatibility table | worst median-spread/pooled-sd is `0.1277` for `phiss`. |

## Current Model-Design Evidence

| artifact | status | role |
| --- | --- | --- |
| `../bgs_d118_active_lamb_cbl_model_design_decision_package_2026_06_27/d118_phase_close_record.md` | accepted lane routing | rejects active `lamb_cbl` as next main posterior lane; accepts restricted/fixed-low lane with nonclaims. |
| `../bgs_d120_active_lambcbl_boundary_observation_state_derivation_2026_06_27/d120_phase_close_record.md` | source/model-design blocker | no new active-`lamb_cbl` runtime branch until the five-object CBL contract is specified. |
| `../bgs_d120_active_lambcbl_boundary_observation_state_derivation_2026_06_27/cbl_five_object_derivation_map.md` | active-CBL derivation map | states the five CBL objects that any active repair must handle. |
| `../bgs_d114_current_best_code_doc_consolidation_2026_06_26/blocker_table_d114.md` | pre-D125 blocker ledger | posterior-protocol blocker is now updated by D125; other blockers remain. |

## Current Reader-Facing Reports

| artifact | status | role |
| --- | --- | --- |
| `../bgs_d74_final_matched_finite_family_code_and_report_2026_06_22/final_matched_finite_family_report_d74.md` | finite-family endpoint report | two runnable matched Dynare candidate families with active `lamb_cbl`/full-54 blockers. |
| `../bgs_d114_current_best_code_doc_consolidation_2026_06_26/current_best_restricted_candidate_report_d114.md` | previous current-best restricted report | now superseded on posterior evidence by D125. |
| `../bgs_d125_thread_limited_runtime_acceleration_and_contract_decision_2026_06_27/senior_pi_readout_d125.md` | posterior evidence update | D125 restricted posterior pass summary. |
| `senior_pi_current_status_report_d126.md` | current D126 report | updates D114 with D125 posterior evidence and current blockers. |

## Matrix Verdict

```text
D126_CURRENT_BEST_ARTIFACT_MATRIX_COMPLETE
```

The runnable-code and posterior-evidence artifacts are sufficient for a
restricted-candidate current-status report. They are not sufficient for a
fully active BGS truth claim.
