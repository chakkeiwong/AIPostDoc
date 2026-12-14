# D56H Node 001: Post-Optimizer Save/Covariance Timeout

| field | value |
| --- | --- |
| node id | `D56H-NODE-001` |
| node title | `phi_y`-freeze run reached final objective text but timed out before `_mode.mat` save/covariance artifact |
| class | `EXPAND_NOW` |
| artifact/source inspected | `run/d56h_w49_freeze_phi_y_m4cov_stage_summary.tsv`; `run/logs/d56h_w49_freeze_phi_y_m4cov_dynare_stdout.log`; `local_inputs/d56h_w49_freeze_phi_y_m4cov/` |
| current evidence | Parser exited 0. Dynare reached `Final value of minus the log posterior (or likelihood):1044.897332`, then the 900-second wrapper timeout expired. No `_mode.mat` was written; only `prior/definition.mat` exists under the model output directory. |
| why it matters | The first D56H run did not fail because of parser or parameter-count mismatch. The cap likely interrupted Dynare after optimizer termination but before results/covariance save/report completion. |
| smallest legitimate move | Rerun the same package-local variant with a longer bounded timeout, preserving the same evidence contract and no posterior/MCMC/shock/counterfactual claims. |
| boundary check | Package-local runtime only; no source edits, prior-policy changes, branch deletion, posterior run, shock extraction, or counterfactual. |
| disposition | Approved inside D56H work order as same-node runtime-bound expansion. |
