# D409 Appendix L Larger-Scale Bounded Mode-Construction Result

Date: 2026-07-04 HKT

Verdict:

```text
D409_APPENDIX_L_LARGER_SCALE_CONSTRUCTION_IMPROVED_D410_NOMINATED
```

D409 used D408 persistent profile directions for a larger-scale bounded
candidate-construction pass and recomputed full diagonal curvature.

Primary numerical status:

```text
construction_status = lprob_and_curvature_improved
target_parameters = chi,rho_lk,rho_z,rho_g,phi_y
d407_lprob = -13258.512701846248
constructed_lprob = -11667.954461065436
constructed_lprob_gain = 1590.5582407808124
accepted_step_count = 9
eval_count = 46
post_curvature_status = curvature_partial
d407_negative_curvature_count = 41
post_negative_curvature_count = 47
d407_nonfinite_or_nonsymmetric_count = 5
post_nonfinite_or_nonsymmetric_count = 5
worst_positive_parameters = rho_g:66920.241;rho_w:4226.7875;sig_l:24.902215;pac:11.890516
appendix_l_curvature = ppremium:negative:-3778.4209;chi:negative:-5862.3858
```

Primary diagnostics:

```text
run/d409_direction_targets.tsv
run/d409_larger_scale_trace.tsv
run/d409_post_construction_curvature_table.tsv
run/d409_appendix_l_post_construction_slice.tsv
local_outputs/d409_appendix_l_larger_scale_candidate.json
local_outputs/d409_appendix_l_larger_scale_candidate.npz
run/d409_stop_audit.tsv
run/d409_appendix_l_larger_scale_mode_construction_result.json
```

Next frontier: D410 rerun profile/curvature readiness or continue bounded mode protocol from D409 candidate.

Stop audit: D409 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D409 does not establish posterior convergence, a true posterior
mode, positive-definite covariance, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
