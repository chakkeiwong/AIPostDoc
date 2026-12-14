# D56G Optimizer Geometry Triage Progress Ledger

Date: 2026-06-20

| phase | action | artifact | status |
| --- | --- | --- | --- |
| plan | Created D56G optimizer-geometry triage plan with evidence contract and skeptical audit. | `docs/plans/bgs_d56g_optimizer_geometry_triage_plan_2026_06_20.md` | completed |
| D56G-A | Generated package-local reduced dynamic mode4/cova0 diagnostic from D56F warm-start surface. | `run/d56g_variant_manifest.tsv`, `local_inputs/d56g_w50_m4c0.mod` | completed |
| D56G-B | Ran `mode_compute=4, cova_compute=0`; Dynare exited 0 in `24.87` seconds and wrote a reduced dynamic mode file. | `run/d56g_w50_m4c0_stage_summary.tsv`, `local_inputs/d56g_w50_m4c0/Output/d56g_w50_m4c0_mode.mat` | reduced mode saved |
| D56G-C | Inspected saved mode; `xparam1` is `50/50` finite, `fval=1067.6169532433007`, no `hh` present because cova0. | `run/d56g_w50_m4c0_mode_inspection.tsv` | mode-save pass with limits |
| D56G-D | Tried `mode_compute=0, cova_compute=1` from no-`hh` mode; Dynare failed immediately with a display/covariance shape error. | `run/d56g_w50_cov_stage_summary.tsv`, `run/logs/d56g_w50_cov_dynare_stderr.log` | mechanical boundary classified |
| D56G-E | Ran corrected `mode_compute=4, cova_compute=1` from saved reduced mode; Dynare exited 0 and wrote a mode file with `hh`. | `run/d56g_w50_m4cov_stage_summary.tsv`, `local_inputs/d56g_w50_m4cov/Output/d56g_w50_m4cov_mode.mat` | covariance artifact produced but failed gate |
| D56G-F | Inspected covariance artifact; `xparam1` is `50/50` finite, but `hh` is only `2401/2500` finite with `99` nonfinite entries touching all rows/columns; finite covariance gate fails. | `run/d56g_w50_m4cov_mode_inspection.tsv` | blocked: no usable covariance |
| D56G-G | Localized the 99 nonfinite Hessian entries to one full row/column pattern: `phi_y` is at its lower bound `0.001` and its Hessian row/column is nonfinite. | local inspection of `local_inputs/d56g_w50_m4cov/Output/d56g_w50_m4cov_mode.mat`, `d56g_optimizer_geometry_result.md` | next blocker localized |
