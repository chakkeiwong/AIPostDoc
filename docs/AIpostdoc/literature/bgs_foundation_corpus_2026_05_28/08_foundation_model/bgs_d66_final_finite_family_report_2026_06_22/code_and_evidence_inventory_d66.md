# D66 Code And Evidence Inventory

Date: 2026-06-22

## Current Package-Local Code Candidates

| family | role | artifact |
| --- | --- | --- |
| D63 | active `phi_y`/`LEV` candidate `.mod` | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40.mod` |
| D63 | mode input | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mode.mat` |
| D63 | data copy | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/BGS_est_data_d63.csv` |
| D63 | 40-draw mechanics chain | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/local_inputs/d63_candidate_mh40/metropolis/d63_candidate_mh40_mh1_blck1.mat` |
| D63 | mechanics inspection | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/run/d63_mh40_inspection.tsv` |
| D64 | active `pac`/`theta` candidate `.mod` | `../bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40.mod` |
| D64 | finite/PD source mode | `../bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64h_pac_theta_phiy_levfix/Output/d64h_pac_theta_phiy_levfix_mode.mat` |
| D64 | mechanics mode input | `../bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mode.mat` |
| D64 | data copy | `../bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/BGS_est_data_d64.csv` |
| D64 | 40-draw mechanics chain | `../bgs_d64_remaining_active_support_debug_2026_06_22/local_inputs/d64i_integrated_candidate_mh40/metropolis/d64i_integrated_candidate_mh40_mh1_blck1.mat` |
| D64 | mechanics inspection | `../bgs_d64_remaining_active_support_debug_2026_06_22/run/d64i_integrated_candidate_mh40_mh40_inspection.tsv` |

## Candidate Treatments

| dimension | D63 treatment | D64 treatment | D66 status |
| --- | --- | --- | --- |
| `phi_y` | active | fixed at D63/D64 support | repaired in D63 family; conflicts with active `theta` in D64 source tree |
| `LEV` | active | fixed at D63/D64 support | repaired in D63 family; conflicts with active `pac` in D64 source tree |
| `pac` | fixed at source support `1` | active, mode about `0.00811` in D64-H | repaired only when `LEV` fixed |
| `theta` | fixed at source support `0.95` | active, mode about `0.81655` in D64-H | repaired only when `phi_y` fixed |
| `lamb_cbl` | fixed at source support `2` | fixed at source support `2` | active estimation remains source-backed boundary blocker |
| `zeta_w` | fixed at source support `0.7` | fixed at source support `0.7` | source support repair retained |
| `rho_i` | fixed at source support `0.5` | fixed at source support `0.5` | source support repair retained |
| `rho_w` | fixed at source support `0.7` | fixed at source support `0.7` | source support repair retained |
| `rho_z` | fixed at source support `0.7` | fixed at source support `0.7` | source support repair retained |

## Gate Evidence

| gate | D63 | D64 |
| --- | --- | --- |
| parser | pass | pass |
| Dynare bounded mechanics command | pass | pass |
| finite mode vector | `43/43` | `43/43` |
| finite Hessian/covariance | `1849/1849`, Cholesky pass | `1849/1849`, Cholesky pass |
| mechanics chain | `x2 1720/1720`, `logpo2 40/40` finite | `x2 1720/1720`, `logpo2 40/40` finite |
| posterior validity | not certified | not certified |
| pydsge-Dynare equivalence | not certified | not certified |

## Source/Decision Evidence

| topic | artifact |
| --- | --- |
| D63 final-or-blocked report | `../bgs_d63_final_candidate_mechanics_and_report_2026_06_22/final_or_blocked_bgs_report_d63.md` |
| D64 phase result | `../bgs_d64_remaining_active_support_debug_2026_06_22/d64_phase_result.md` |
| D64 gap ledger | `../bgs_d64_remaining_active_support_debug_2026_06_22/d64_gap_ledger.md` |
| D65 `lamb_cbl` source audit | `../bgs_d65_candidate_family_report_lamb_cbl_decision_2026_06_22/source_audit/lamb_cbl_identification_decision_audit.md` |
| D65 candidate-family report | `../bgs_d65_candidate_family_report_lamb_cbl_decision_2026_06_22/candidate_family_report_d65.md` |
| D65 decision record | `../bgs_d65_candidate_family_report_lamb_cbl_decision_2026_06_22/decision/lamb_cbl_next_decision_record_d65.md` |

## Nonclaims

```text
This inventory does not certify final BGS truth.
This inventory does not certify posterior validity or convergence.
This inventory does not certify pydsge-Dynare equivalence.
This inventory does not authorize shock extraction or counterfactuals.
```

