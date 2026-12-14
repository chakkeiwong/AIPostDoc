# D406 Appendix L Bounded Curvature/Proposal Preflight Result

Date: 2026-07-04 HKT

Verdict:

```text
D406_APPENDIX_L_CURVATURE_PARTIAL_D407_REPAIR_NOMINATED
```

D406 reloaded the D405 Appendix L bounded candidate and ran symmetric
one-dimensional finite-difference curvature checks. This is a proposal
feasibility screen, not a Hessian or covariance certificate.

Primary numerical status:

```text
curvature_status = curvature_partial
base_lprob = -13426.715052880134
recorded_d405_lprob = -13426.715052880134
candidate_lprob_residual_abs = 0.0
finite_curvature_count = 52/56
negative_curvature_count = 42
positive_curvature_count = 10
near_flat_curvature_count = 0
worst_positive_parameters = phi_y:11522.833;chi:6327.2861;rho_lk:3726.1927;rho_z:3480.9195;rho_g:2847.1227;phi_pi:2086.298;rho_w:1552.8009;sig_l:103.72943;rho_gz:65.882804;pac:16.578047
most_negative_parameters = sig_qe_b:-961246.11;sig_qe_k:-912984.73;sig_cbl:-389038.25;sig_i:-127932.18;sig_w:-125248.69;sig_u:-116281.44;sig_p:-60013.514;sig_lk:-47680.686;trend:-46769.199;rootb1:-25017.869;rootb2:-25017.869;rootk1:-24003.656;rootk2:-24003.656;sig_g:-23328.685;rho:-21972.805
flattest_parameters = none
appendix_l_curvature = ppremium:negative:-2702.9843;chi:positive:6327.2861
```

Primary diagnostics:

```text
run/d406_curvature_summary.tsv
run/d406_diagonal_curvature_table.tsv
run/d406_appendix_l_curvature_slice.tsv
run/d406_stop_audit.tsv
run/d406_appendix_l_bounded_curvature_proposal_preflight_result.json
```

Next frontier: D407 repair nonfinite or nonsymmetric curvature dimensions before proposal work.

Stop audit: D406 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D406 does not establish a true posterior mode, Hessian matrix,
positive-definite covariance, MCMC readiness, posterior convergence, Table L.8
replication, Figure L.16--L.17 replication, exact author code, paper error, or
final BGS committee-submission completion.
