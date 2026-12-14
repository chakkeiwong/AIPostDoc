# D413 Appendix L Proposal-Failure Localization And Repair Result

Date: 2026-07-04 HKT

Verdict:

```text
D413_APPENDIX_L_CANDIDATE_IMPROVED_PROPOSAL_STILL_BLOCKED_D414_NOMINATED
```

D413 inspected the D412 proposal-cloud failures and ran a bounded deterministic
coordinate-repair pass only along D412-observed finite uphill directions. It did
not run an optimizer, MCMC, counterfactuals, shock extraction, or Appendix L
replication.

Primary numerical status:

```text
d411_lprob = -11192.523839860285
post_lprob = -11005.593512865174
post_lprob_gain_vs_d411 = 186.9303269951106
accepted_step_count = 12
failure_count = 20
nonfinite_failure_rows = theta:minus;theta:plus;chi:plus
diag_finite_count = 56/56
diag_negative_count = 51
diag_worst_positive = theta:92355.482;rho_p:139.2594;mean_term_spread:113.8941;LEV:67.716127;pac:19.621762
appendix_l_curvature = ppremium:negative:-3322.5212;chi:negative:-3732.5281
best_scale = 0.1
best_scale_finite_rate = 1.0
best_scale_improving_rate = 0.47619047619047616
best_scale_best_gain = 28.396699818120396
best_scale_nonfinite_rows = none
```

Route decision:

```text
route = candidate_improved_but_proposal_still_blocked
status = blocked_with_progress
next_action = patch D414 narrower mode/proposal repair around remaining D413 cloud offenders before sampler work
```

Primary artifacts:

```text
run/d413_d412_failure_table.tsv
run/d413_coordinate_repair_trace.tsv
run/d413_post_repair_diagonal_curvature.tsv
run/d413_scaled_proposal_cloud.tsv
run/d413_summary.tsv
run/d413_route_matrix.tsv
local_outputs/d413_appendix_l_repaired_candidate.json
```

Nonclaims: D413 is not posterior convergence, a certified mode, a posterior
covariance, Table L.8 replication, Figure L.16--L.17 replication, exact author
code, paper-error proof, or final BGS committee-submission completion.
