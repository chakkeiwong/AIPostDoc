# D75 Run Manifest

Date: 2026-06-23

| field | value |
| --- | --- |
| git commit | `91d1bdc4a8289fe93caf7c66d44e01d5812d04c9` |
| plan file | `docs/plans/bgs_d75_remaining_blocker_resolution_plan_2026_06_23.md` |
| result file | `d75_phase_result.md` |
| gap ledger | `d75_gap_ledger.md` |
| senior-PI readout | `senior_pi_readout_d75.md` |
| environment | GNU Octave 6.4.0; Dynare runtime reports version 5.0 |
| CPU/GPU | CPU-only Dynare/Octave diagnostics; GPU not applicable |
| data version | package-local copies hash-identical to D74 inputs where recorded in manifests |
| random seeds | not explicitly set; D75 mode diagnostics deterministic conditional on Dynare optimizer, MH40 is mechanics-only and not posterior evidence |
| source edits | none to source YAML/data/model; package-local `.mod` copies only |

## Commands

| step | command | artifact |
| --- | --- | --- |
| D75 active `lamb_cbl` retest | `python3 .../run/d75_build_and_run_lamb_cbl_retest.py` | `run/d75a_calibrated_h_lcbl_active_summary.*` |
| D75 fixed-low sensitivity ladder | `python3 .../run/d75_fixed_low_lamb_cbl_sensitivity_ladder.py` | `run/d75_fixed_low_lamb_cbl_sensitivity_summary.*` |
| D75-D short-name package repair parser | `/usr/bin/dynare-preprocessor d75d_joint.mod onlyjson json=parse notime` | `local_inputs/d75d_joint/model/json/modfile.json` |
| D75-D short-name mode/covariance run | `/usr/bin/octave --no-gui --quiet --eval "... dynare d75d_joint.mod ..."` | `local_inputs/d75d_joint/Output/d75d_joint_mode.mat` |
| D75-D direct mode inspection | Python/Scipy inspection command | `run/d75d_joint_shortname_mode_inspection.*` |
| D75-D MH40 mechanics run | `/usr/bin/octave --no-gui --quiet --eval "... dynare d75d_mh40.mod ..."` | `local_inputs/d75d_mh40/metropolis/d75d_mh40_mh1_blck1.mat` |
| D75-D mechanics inspection | Python/Scipy inspection command | `run/d75d_mh40_mechanics_inspection.*` |

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | nonclaim |
| --- | --- | --- | --- | --- | --- |
| active `lamb_cbl` repair | failed | Hessian row/column localizes to `lamb_cbl`; mode at lower support | whether a different source-derived parameterization can identify it | no more blind active-`lamb_cbl`; require source/code derivation | no active `lamb_cbl` repair |
| fixed-low D75-D sensitivity | passed with limits | finite/PD mode and MH40 mechanics pass | pydsge/Dynare mapping and posterior convergence not checked | D76 mapping/objective-accounting package | no final 54-row truth |
| posterior/shock work | blocked | not authorized and not established | whether D75-D should become leading candidate | request/run separate posterior protocol only after D76 | no posterior/counterfactual claim |

