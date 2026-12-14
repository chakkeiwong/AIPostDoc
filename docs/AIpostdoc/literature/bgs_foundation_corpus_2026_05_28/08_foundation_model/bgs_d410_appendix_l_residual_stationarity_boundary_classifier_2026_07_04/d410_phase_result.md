# D410 Appendix L Residual Stationarity/Boundary Classifier Result

Date: 2026-07-04 HKT

Verdict:

```text
D410_APPENDIX_L_RESIDUAL_REPAIR_INSUFFICIENCY_D411_NOMINATED
```

D410 classified the residual post-D409 curvature rows using bounded
one-dimensional profiles. It does not optimize, run MCMC, estimate covariance,
or replicate Appendix L tables or figures.

Primary classification:

```text
classification = residual_candidate_repair_insufficiency
evidence = climbs=4 boundary=4 interior=1 flat=0 targets=sig_l:one_dimensional_climb_continues;alpha:mixed_nonfinite_frontier;rho_g:interior_improvement;rho_w:one_dimensional_climb_continues;pac:one_dimensional_climb_continues;LEV:one_dimensional_climb_continues;theta:mixed_nonfinite_frontier;mean_term_spread:plus_boundary_or_support_frontier;mean_spread:mixed_nonfinite_frontier
center_lprob = -11667.954461065436
target_parameters = sig_l,alpha,rho_g,rho_w,pac,LEV,theta,mean_term_spread,mean_spread
eval_count = 91
hit_eval_cap = False
```

Primary diagnostics:

```text
run/d410_residual_targets.tsv
run/d410_residual_profile_table.tsv
run/d410_route_matrix.tsv
run/d410_stop_audit.tsv
run/d410_appendix_l_residual_stationarity_boundary_classifier_result.json
```

Next frontier: D411 continue bounded mode construction on residual climb directions or formal mode protocol.

Stop audit: D410 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D410 does not establish posterior convergence, a true posterior
mode, positive-definite covariance, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
