# D405 Appendix L Bounded Mode-Candidate Result

Date: 2026-07-04 HKT

Verdict:

```text
D405_APPENDIX_L_BOUNDED_MODE_CANDIDATE_PASS_D406_NOMINATED
```

D405 started from the D404 source-preferred Appendix L prior-mean vector and ran
a bounded coordinate search. The output is a candidate vector, not a posterior
mode.

Primary numerical status:

```text
candidate_status = improved_candidate
base_lprob = -31145.325070330906
candidate_lprob = -13426.715052880134
candidate_lprob_gain = 17718.610017450774
eval_count = 233
accepted_step_count = 109
moved_parameter_count = 55
nonfinite_proposal_count = 7
hit_eval_cap = False
appendix_l_moves = ppremium:0.1->0.06;chi:0.3->0.34
top_moved_parameters = phiss:0.1616;LEV:0.1212;lamb_cbl:0.1188;sig_l:0.0792;pac:0.0792;sig_c:0.0594;phi_pi:0.0594;Phi_p:0.0505;h:0.04;i_p:0.04;i_w:0.04;alpha:0.04;zeta_p:0.04;zeta_w:0.04;psi:0.04;rho:0.04;rho_r:0.04;rho_g:0.04;rho_i:0.04;rho_z:0.04
```

Primary diagnostics:

```text
run/d405_mode_candidate_summary.tsv
run/d405_coordinate_search_trace.tsv
run/d405_appendix_l_coordinate_trace.tsv
local_outputs/d405_appendix_l_bounded_mode_candidate.json
local_outputs/d405_appendix_l_bounded_mode_candidate.npz
run/d405_stop_audit.tsv
run/d405_appendix_l_bounded_mode_candidate_result.json
```

Next frontier: D406 Appendix L bounded curvature/proposal preflight from D405 candidate.

Stop audit: D405 is not overall BGS committee-submission completion. The active
goal final gates are not passed, and a safe next frontier is named.

Nonclaims: D405 does not establish posterior convergence, a true posterior
mode, Hessian/covariance validity, MCMC readiness, Table L.8 replication,
Figure L.16--L.17 replication, exact author code, paper error, or final BGS
committee-submission completion.
