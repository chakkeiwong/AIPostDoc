# D411 Appendix L Residual Mode Construction Or Blocker Result

Date: 2026-07-04 HKT

Verdict:

```text
D411_APPENDIX_L_PROPOSAL_FEASIBLE_D412_NOMINATED
```

D411 ran one bounded residual construction pass from the D409 candidate and
then recomputed full diagonal curvature. It is designed to stop the local
repair ladder if readiness remains blocked.

Primary numerical status:

```text
route_decision = proposal_feasible_candidate
d409_lprob = -11667.954461065436
constructed_lprob = -11192.523839860285
constructed_lprob_gain = 475.4306212051506
accepted_step_count = 5
post_curvature_status = proposal_feasible_candidate
negative_curvature_count = 52/56
finite_curvature_count = 56/56
nonfinite_or_nonsymmetric_count = 0
worst_positive_parameters = theta:79789.432;mean_term_spread:122.4155;LEV:79.679252;pac:18.365401
appendix_l_curvature = ppremium:negative:-3663.1523;chi:negative:-3608.3586
```

Primary diagnostics:

```text
run/d411_residual_construction_summary.tsv
run/d411_residual_construction_trace.tsv
run/d411_post_construction_curvature_table.tsv
run/d411_appendix_l_post_construction_slice.tsv
d411_stationarity_support_blocker_certificate.md
run/d411_stop_audit.tsv
run/d411_appendix_l_residual_mode_construction_or_blocker_result.json
```

Next frontier: D412 bounded Appendix L proposal/covariance preflight from D411 candidate.

Nonclaims: D411 does not establish posterior convergence, a true posterior
mode, positive-definite covariance, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
