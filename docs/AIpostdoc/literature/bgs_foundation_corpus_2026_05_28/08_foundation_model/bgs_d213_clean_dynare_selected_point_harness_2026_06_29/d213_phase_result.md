# D213 Phase Result: Clean Dynare Selected-Point Harness

Verdict: `D213_CLEAN_DYNARE_SELECTED_POINT_HARNESS_PASS_LIMITED_B16`

D213 cleanly replayed all twelve D198 selected points through the lower-level Dynare objective path. Every row returned code 0, had Dynare info0=0, matched the old printed objective within tolerance, and kept the pydsge-Dynare likelihood residual below 1e-3. Worst objective residual: 4.89347e-05; worst clean Dynare minus pydsge likelihood residual: 0.00010993.

Selected-point matrix:

| seed | point | return code | objective residual | likelihood residual vs pydsge | classification |
| --- | --- | ---: | ---: | ---: | --- |
| 19601 | full_sigma_truth | 0 | 2.2117201012861187e-05 | 1.5234036254696548e-11 | clean_replay_pass |
| 19601 | scale_consistent_truth | 0 | -1.815845007513417e-05 | 2.7284841053187847e-12 | clean_replay_pass |
| 19601 | d196_local_best | 0 | 2.7807662036138936e-05 | -1.554099071654491e-10 | clean_replay_pass |
| 19601 | d197_joint_endpoint | 0 | 3.4646702999907575e-05 | 2.100364326906856e-11 | clean_replay_pass |
| 19602 | full_sigma_truth | 0 | -2.375249499664278e-05 | 1.6086687537608668e-11 | clean_replay_pass |
| 19602 | scale_consistent_truth | 0 | 4.093744973943103e-05 | 2.2737367544323206e-12 | clean_replay_pass |
| 19602 | d196_local_best | 0 | 4.893466899602572e-05 | -1.5688783605583012e-10 | clean_replay_pass |
| 19602 | d197_joint_endpoint | 0 | -9.743318003074819e-06 | 2.1600499167107046e-11 | clean_replay_pass |
| 19603 | full_sigma_truth | 0 | -8.604812023804698e-06 | 2.944489096989855e-11 | clean_replay_pass |
| 19603 | scale_consistent_truth | 0 | 1.3732496881857514e-06 | 0.00010992994339176221 | clean_replay_pass |
| 19603 | d196_local_best | 0 | -3.137112707918277e-05 | -2.979732016683556e-10 | clean_replay_pass |
| 19603 | d197_joint_endpoint | 0 | 7.369057016148872e-06 | 3.9108272176235914e-11 | clean_replay_pass |

Nonclaims: no posterior validity, no final BGS candidate selection, no committee readiness, no publication-grade synthetic recovery.

Plan: `docs/plans/bgs_d213_clean_dynare_selected_point_harness_plan_2026_06_29.md`.
Matrix: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d213_clean_dynare_selected_point_harness_2026_06_29/run/d213_clean_dynare_selected_point_matrix.tsv`.
Result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d213_clean_dynare_selected_point_harness_2026_06_29/run/d213_clean_dynare_selected_point_harness_result.json`.
