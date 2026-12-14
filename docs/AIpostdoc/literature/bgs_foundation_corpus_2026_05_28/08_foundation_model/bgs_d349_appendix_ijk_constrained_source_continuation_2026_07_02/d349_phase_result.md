# D349 Phase Result: Appendix I/J/K Constrained Source-Consistent Continuation

Date: 2026-07-02

Verdict: `D349_CONSTRAINED_CONTINUATION_PARTIAL`

D349 ran bounded pre-sampler continuation from D347 candidates while enforcing
source-consistency guards from D348. It did not edit source YAML/data/model files
and did not run covariance construction, MCMC, posterior sampling,
counterfactuals, or Appendix output replication.

## Route Matrix

| seed | status | evidence | committee effect | next action |
| --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | constrained_continuation_partial_warning | warm=sig_l_0.05 warm_gain_vs_d347=-5.294334208935197 final_gain_vs_d347=570.3441327030228 accepted=576 constraint_ok=True sig_l=0.05 root_gap=0.41602920978799096 finite=110/110 improve_rate=0.4727272727272727 best_gain=3.2210310350512827 top=43:sig_cbl:plus:3.221031;21:rho_i:plus:2.130991;27:rho_cbl:plus:1.2734042;25:rho_u:plus:1.1843288;7:alpha:minus:0.7915771;41:sig_u:plus:0.67547175;9:zeta_w:plus:0.63567112;40:sig_w:plus:0.60722973;0:sig_c:minus:0.54883467;38:sig_i:plus:0.47854441;36:sig_z:plus:0.44795128;23:rho_p:plus:0.44262934 | source-consistent candidate improved or remained finite but still pre-sampler | classify remaining constrained directions; continue or preserve Appendix blocker |
| appendix_j_strict_1983q1_2008q2 | constrained_continuation_partial_warning | warm=d347_candidate warm_gain_vs_d347=0.0 final_gain_vs_d347=523.0146000789922 accepted=576 constraint_ok=True sig_l=1.6518880000000016 root_gap=nan finite=90/90 improve_rate=0.4666666666666667 best_gain=3.336522730217382 top=19:rho_i:plus:3.3365227;9:zeta_w:plus:2.0704947;22:rho_w:plus:1.9100361;31:sig_i:plus:0.92982842;33:sig_w:plus:0.88776673;26:mu_w:minus:0.80485712;29:sig_z:plus:0.4447369;20:rho_z:plus:0.40255531;4:phiss:plus:0.32569404;40:mean_term_spread:plus:0.30475074;0:sig_c:minus:0.28541923;32:sig_p:minus:0.23390091 | source-consistent candidate improved or remained finite but still pre-sampler | classify remaining constrained directions; continue or preserve Appendix blocker |
| appendix_j_strict_1983q1_2008q3 | constrained_continuation_partial_warning | warm=d347_candidate warm_gain_vs_d347=0.0 final_gain_vs_d347=406.48520230141105 accepted=572 constraint_ok=True sig_l=0.07683199999999979 root_gap=nan finite=89/89 improve_rate=0.4606741573033708 best_gain=3.7324571089584424 top=19:rho_i:plus:3.7324571;31:sig_i:plus:1.1453869;22:rho_w:plus:1.0997883;9:zeta_w:plus:1.0890734;33:sig_w:plus:0.56844281;26:mu_w:minus:0.4564627;29:sig_z:plus:0.37034978;20:rho_z:plus:0.36048108;4:phiss:plus:0.35796582;0:sig_c:minus:0.28748947;8:zeta_p:plus:0.25168101;32:sig_p:minus:0.19676499 | source-consistent candidate improved or remained finite but still pre-sampler | classify remaining constrained directions; continue or preserve Appendix blocker |
| appendix_k_extended_1983q1_2019q4 | constrained_continuation_partial_warning | warm=sig_l_0.05 warm_gain_vs_d347=-14.108712863487199 final_gain_vs_d347=1115.6807362865898 accepted=576 constraint_ok=True sig_l=0.05 root_gap=0.0035303628158617206 finite=107/107 improve_rate=0.4672897196261682 best_gain=5.746066849537783 top=19:rho_i:plus:5.7460668;41:sig_cbl:plus:3.3409139;23:rho_u:plus:2.7225838;36:sig_i:plus:1.9397016;39:sig_u:plus:1.602311;25:rho_cbl:plus:1.5655165;26:rootb1:plus:1.4463801;27:rootb2:plus:1.421681;28:rootk1:plus:1.4128493;0:sig_c:minus:1.3896454;29:rootk2:plus:1.3388936;7:alpha:minus:1.270821 | source-consistent candidate improved or remained finite but still pre-sampler | classify remaining constrained directions; continue or preserve Appendix blocker |

## Key Boundary

Any D349 candidate is a constrained diagnostic candidate only. It cannot be
used as posterior, covariance, sampler, Appendix table/figure replication, or
final BGS evidence until a later gate passes.

## Artifacts

- Warm-start screen: `run/d349_warm_start_screen.tsv`
- Summary: `run/d349_constrained_continuation_summary.tsv`
- Trace: `run/d349_constrained_continuation_trace.tsv`
- Round summary: `run/d349_constrained_round_summary.tsv`
- Final cloud: `run/d349_constrained_final_cloud.tsv`
- Route matrix: `run/d349_route_matrix.tsv`

## Nonclaims

- No Appendix I/J/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, or paper-error claim is certified.
