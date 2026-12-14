# D56E Mode Artifact Save Repair Progress Ledger

Date: 2026-06-20

| phase | action | artifact | status |
| --- | --- | --- | --- |
| plan | Created and revised narrow mode-artifact-save repair plan after inspecting Dynare save path and projected reduced-surface repair. | `docs/plans/bgs_d56e_mode_artifact_save_repair_plan_2026_06_20.md` | completed |
| direct mode-save diagnostic | Generated package-local `cova_compute=0` D56D `freeze_rho_g` variant; parser passed but bounded Dynare timed out and wrote no `_mode.mat`. | `run/d56e_mode_file_inspection.tsv`, `run/logs/d56e_mode_save_dynare_stdout.log`, `run/logs/d56e_mode_save_dynare_stderr.log` | blocked with useful diagnosis |
| reduced mode projection | Projected D56-C real mode onto the D56D `freeze_both` surface by removing `rho_g` and `lamb_cbl`; projected mode has finite `xparam1`, finite `hh`, and Cholesky pass. | `local_inputs/d56e_freeze_both_projected_mode/Output/d56e_freeze_both_projected_mode_mode.mat`, `run/d56e_projected_mode_inspection.tsv` | passed with limits |
| cova=1 mechanics confirmation | Dynare consumed the projected mode and ran 40 MH mechanics draws with finite chain/log posterior values and 24/40 accepted draws; the emitted `_mh_mode.mat` covariance is not usable. | `local_inputs/d56e_projected_mode_mh40/`, `run/d56e_projected_mh40_inspection.tsv` | mechanics pass, covariance non-pass |
| cova=0 confirmation probe | Parser passed, but Dynare refused to start MCMC without Hessian/covariance or previous MCMC; confirms `cova_compute=0` is not a consumption fix for MCMC. | `run/d56e_projected_cova0_confirmation_summary.tsv`, `run/logs/d56e_projected_cova0_dynare_stdout.log`, `run/logs/d56e_projected_cova0_dynare_stderr.log` | blocked with useful diagnosis |
| close | Wrote honest result note: reduced-surface usable `_mode.mat` fixed with limits; full 52-parameter covariance and dynamic `parafunc` bridge remain blocked. | `d56e_mode_artifact_repair_result.md` | completed |
