# D412 Appendix L Proposal/Covariance Preflight Result

Date: 2026-07-04 HKT

Verdict:

```text
D412_APPENDIX_L_PROPOSAL_COVARIANCE_PREFLIGHT_BLOCKED
```

D412 continued after the false phase-final stop. The controller goal status had
been marked blocked, but D411 explicitly named this D412 proposal/covariance
preflight as a safe next frontier. Under the master-program recovery rule, that
status was treated as a controller-state error rather than a project blocker.

D412 loaded the D411 Appendix L source-preferred candidate, recomputed full
diagonal curvature, constructed a selected finite-difference Hessian/precision
matrix, and attempted either a raw positive-definite covariance or a weaker
labeled regularized SVD proposal. It did not run MCMC, optimization,
counterfactuals, shock extraction, or paper-result replication.

Primary numerical status:

```text
baseline_lprob = -11192.523839860285
diag_finite_count = 56/56
diag_negative_count = 52
diag_positive_count = 4
selected_hessian_finite_rate = 0.9954648526077098
selected_covariance_status = regularized_svd_proposal
precision_min_eigenvalue = -254972.61838689444
precision_max_eigenvalue = 1017460.9013431784
regularization_floor = 101.74609013431784
proposal_finite_rate = 0.9285714285714286
proposal_improving_rate = 0.4358974358974359
proposal_best_gain = 34.20045658329764
appendix_l_curvature = ppremium:negative:-3663.1523;chi:negative:-3608.3586
diag_worst_positive = theta:79789.432;mean_term_spread:122.4155;LEV:79.679252;pac:18.365401
```

Route decision:

```text
route = curvature_or_proposal_blocker
status = blocked
next_action = write exact D412 proposal blocker and inspect curvature/proposal failures before sampler work
```

Primary artifacts:

```text
run/d412_baseline_screen.tsv
run/d412_diagonal_curvature.tsv
run/d412_selected_hessian_matrix.tsv
run/d412_selected_precision_eigen.tsv
run/d412_proposal_cloud.tsv
run/d412_summary.tsv
run/d412_route_matrix.tsv
run/d412_stop_audit.tsv
local_outputs/appendix_l_d411_d412_proposal_covariance_preflight.json
```

Stop audit: D412 is not overall BGS committee-submission completion. The route is locally blocked as a sampler-proposal preflight, but it names a safe repair frontier: inspect the proposal failures and try a bounded source-scoped proposal repair before sampler work.

Nonclaims: D412 does not establish posterior convergence, a true posterior
mode, an exact posterior covariance, Table L.8 replication, Figure L.16--L.17
replication, exact author code, paper error, or final BGS committee-submission
completion.
