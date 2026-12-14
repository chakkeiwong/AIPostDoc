# D407 Appendix L Targeted Stationarity/Curvature Repair Result

Date: 2026-07-04 HKT

Verdict:

```text
D407_APPENDIX_L_REPAIR_LPROB_IMPROVED_CURVATURE_NOT_IMPROVED_D408_NOMINATED
```

D407 used the D406 non-negative/nonfinite curvature rows as the target set and
ran a bounded focused coordinate repair. It then recomputed the full diagonal
curvature table on the repaired candidate.

Primary numerical status:

```text
repair_status = repair_improved_curvature_not_improved
target_count = 14
target_parameters = sig_l,phi_pi,phi_y,rho_g,rho_z,rho_w,rho_lk,rho_gz,pac,LEV,theta,mean_term_spread,mean_spread,chi
d405_lprob = -13426.715052880134
repaired_lprob = -13258.512701846248
repaired_lprob_gain = 168.20235103388586
accepted_step_count = 20
eval_count = 180
post_curvature_status = curvature_partial
d406_negative_curvature_count = 42
post_negative_curvature_count = 41
d406_nonfinite_or_nonsymmetric_count = 4
post_nonfinite_or_nonsymmetric_count = 5
worst_positive_parameters = phi_y:8548.0752;chi:7257.6884;rho_lk:4037.9974;rho_z:3508.2321;rho_g:2986.3355;phi_pi:1741.7915;rho_w:1371.3692;sig_l:72.659731;rho_gz:25.813289;pac:16.486709
appendix_l_curvature = ppremium:negative:-2645.7856;chi:positive:7257.6884
```

Primary diagnostics:

```text
run/d407_target_dimensions.tsv
run/d407_targeted_repair_trace.tsv
run/d407_post_repair_curvature_table.tsv
run/d407_appendix_l_post_repair_slice.tsv
local_outputs/d407_appendix_l_repaired_candidate.json
local_outputs/d407_appendix_l_repaired_candidate.npz
run/d407_stop_audit.tsv
run/d407_appendix_l_targeted_stationarity_repair_result.json
```

Next frontier: D408 classify persistent positive/nonfinite curvature as stationarity blocker.

Stop audit: D407 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D407 does not establish posterior convergence, a true posterior
mode, positive-definite covariance, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
