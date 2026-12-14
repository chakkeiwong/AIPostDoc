# D408 Appendix L Stationarity Profile Classifier Result

Date: 2026-07-04 HKT

Verdict:

```text
D408_APPENDIX_L_PROFILE_CLASSIFIER_CANDIDATE_REPAIR_INSUFFICIENCY_D409_NOMINATED
```

D408 classified the persistent post-D407 Appendix L stationarity/curvature
warning using bounded one-dimensional full/half-scale profiles and bounded
pair profiles. It does not optimize, run MCMC, estimate covariance, or
replicate Appendix L tables or figures.

Primary classification:

```text
classification = candidate_repair_insufficiency
evidence = material_profiles=6 climbs=6 half_persistent=5 nonfinite_profiles=6 clipping_profiles=0 two_sided=0 best_pair_gain=56.08719143871349 chi=one_dimensional_climb_continues:115.22210493777129
center_lprob = -13258.512701846248
target_parameters = chi,alpha,LEV,theta,mean_term_spread,mean_spread,phi_y,rho_lk,rho_z,rho_g
max_full_profile_gain = 1175.6578357305243
max_half_profile_gain = 56.08719143871349
top_profiles = theta:plus:1175.6578@2.0;chi:plus:115.2221@2.0;rho_lk:plus:61.464267@2.0;rho_z:plus:45.284168@2.0;rho_g:plus:28.369449@2.0;phi_y:plus:19.806443@2.0;alpha:center:0@0.0;LEV:center:0@0.0;mean_term_spread:center:0@0.0;mean_spread:center:0@0.0
eval_count = 145
hit_eval_cap = False
```

Primary diagnostics:

```text
run/d408_profile_targets.tsv
run/d408_profile_1d_table.tsv
run/d408_profile_half_scale_table.tsv
run/d408_pair_profile_table.tsv
run/d408_route_matrix.tsv
run/d408_stop_audit.tsv
run/d408_appendix_l_stationarity_profile_classifier_result.json
```

Next frontier: D409 bounded larger-scale/source-backed mode construction using persistent profile directions.

Stop audit: D408 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D408 does not establish posterior convergence, a true posterior
mode, positive-definite covariance, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
