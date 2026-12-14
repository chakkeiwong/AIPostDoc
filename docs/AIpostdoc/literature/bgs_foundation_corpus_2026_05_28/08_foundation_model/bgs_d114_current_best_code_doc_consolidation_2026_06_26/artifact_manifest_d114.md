# BGS D114 Current-Best Artifact Manifest

Date: 2026-06-26

## Current-Best Restricted Candidate Spine

| role | artifact | status |
| --- | --- | --- |
| leading restricted Dynare candidate | `../bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod` | exists; D75-D leading restricted candidate |
| D75-D mode copy | `../bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint_mode.mat` | exists |
| restricted pydsge YAML | `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml` | exists; 45-row restricted surface |
| matched-H Dynare replay | `../bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/d76_d75d_matchedH_replay.mod` | exists; no-MCMC objective-accounting bridge |
| bounded MH200 readiness `.mod` | `../bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200.mod` | exists; bounded mechanics only |
| bounded MH200 chain | `../bgs_d77_leading_d75d_candidate_consolidation_and_posterior_preflight_2026_06_23/local_inputs/d77_d75d_mh200/metropolis/d77_d75d_mh200_mh1_blck1.mat` | exists; not convergence evidence |

## D110-D113 Current-Best Mechanics Evidence

| phase | role | artifact | hash/evidence |
| --- | --- | --- | --- |
| D110 | current-best pydsge longer smoke result | `../bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/run/d110_d107_confirmatory_longer_protocol_result.json` | sha256 `d6aab5b9e31414e3f06e942bc71c6f6085a70c5ee25a33d69c46322f1a965ea0` |
| D110 | current-best pydsge HDF backend | `../bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/run/output/d110_d107_confirmatory_longer_64w256.h5` | sha256 `8ee2170f7364f91c93a6a5c05222cfa9ab3f09146a5b0063721dc98be374796f` |
| D110 | local YAML copy | `../bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/local_inputs/bgs_rnk_exo_l68a_d75d_restricted_copy.yaml` | package-local copy; source hash preserved in D110 |
| D110 | local data copy | `../bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/local_inputs/BGS_est_data_d110_copy.csv` | package-local copy |
| D110 | local mode copy | `../bgs_d110_d107_confirmatory_longer_protocol_2026_06_26/local_inputs/d110_d75d_mode.mat` | package-local copy |
| D112 | `mean_l` preflight result | `../bgs_d112_current_best_consolidation_and_mean_l_normalization_preflight_2026_06_26/run/d112_current_best_consolidation_mean_l_preflight_result.json` | sha256 `7a6465f9b355e75e75724ba5a9aff96f7ed8a3407d003da7c0efa9f63509f854` |
| D113 | nominal-policy/labor scalar profile result | `../bgs_d113_nominal_policy_labor_profile_and_current_best_decision_2026_06_26/run/d113_nominal_policy_labor_profile_result.json` | sha256 `92b0f58e9558e18c763ed7a1471518e4ab2e064d3ae13f503ca79242510fc5fc` |

## Why These Artifacts Matter

The D75-D/D76/D77 artifacts establish the current restricted candidate spine:
45 active rows, fixed/deferred `lamb_cbl` and eight additional source rows, a
finite Dynare mode/covariance, a restricted pydsge mapping, and bounded finite
mechanics evidence.

The D110-D113 artifacts update the same candidate after later source-backed
debugging:

- D105/D107/D110 preserve dual-QE sorted-root handling and SW/Pfeifer
  executable capital-shock convention as the current-best package-local
  mechanics surface.
- D112 rejects a blind `mean_l=0` freeze.
- D113 rejects a cheap one-scalar repair for `rho_r`, `rho_p`, `rho`,
  `phi_pi`, and `sig_l`.

None of these artifacts by themselves establish posterior convergence, final
BGS truth, full 54-row active estimation, or shock/counterfactual readiness.
