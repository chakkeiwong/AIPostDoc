# D56H Node 002: LEV-Dominated Negative Hessian Direction

| field | value |
| --- | --- |
| node id | `D56H-NODE-002` |
| node title | `phi_y` freeze repairs nonfinite Hessian entries, but one negative Hessian direction remains dominated by `LEV` |
| class | `EXPAND_NOW` |
| artifact/source inspected | `run/d56h_w49_freeze_phi_y_m4cov_rerun2400_mode_inspection.*`; `run/d56h_w49_freeze_phi_y_m4cov_rerun2400_hessian_eigen_diagnostic.*`; BGS YAML rows for `LEV`, `mean_term_spread`, and `mean_spread` |
| current evidence | D56H `phi_y`-freeze rerun exited 0 and wrote `_mode.mat`; `xparam1=49/49` finite; `hh=2401/2401` finite; Cholesky fails because one eigenvalue is negative (`-415.9715886876581`). The negative eigenvector loads mainly on `LEV` (`abs=0.8868`) and `mean_term_spread` (`abs=0.4406`). Principal-submatrix checks show dropping `LEV` alone gives min eigenvalue `0.67256` and Cholesky pass; dropping `mean_term_spread` alone also passes, but `LEV` has the dominant loading. |
| why it matters | The D56G blocker has moved from nonfinite `phi_y` row/column to a finite but non-PD Hessian. The next smallest diagnostic is to remove the dominant negative-curvature parameter, not to redesign priors or rewrite equations. |
| closest known-answer delta | `LEV` is a calibration/steady-state leverage object in the BGS YAML (`LEV : 2.00` calibration; `LEV : [normal,3.0,1.]` prior), used in steady-state ratios and the leverage identity. Freezing it is a diagnostic covariance-localization move only. |
| smallest legitimate move | Build a package-local `phi_y+LEV` freeze variant from the D56H saved mode, freeze `LEV` at its D56H mode value, project the mode vector from 49 to 48 active parameters, and rerun the bounded covariance gate. |
| boundary check | Package-local runtime only; no source edits, prior-policy change, branch deletion/demotion, posterior/MCMC, shock extraction, counterfactual, or final truth claim. |
| disposition | Approved inside D56H work order as same-evidence-contract Hessian localization expansion. |
