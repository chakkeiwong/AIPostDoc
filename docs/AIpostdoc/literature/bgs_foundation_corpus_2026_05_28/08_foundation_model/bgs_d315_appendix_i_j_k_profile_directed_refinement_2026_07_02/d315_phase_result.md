# D315 Phase Result: Appendix I/J/K Profile-Directed Refinement

Date: 2026-07-02

Verdict: `D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_PARTIAL`

D315 responds to D314's candidate-repair-insufficiency classification. It uses
only D314 top one-dimensional climb directions, accepts only finite
posterior-kernel-improving moves, and reruns the deterministic cloud screen.
It does not optimize, estimate a covariance matrix, run MCMC, certify a mode,
or replicate appendix tables or figures.

## Seed Results

- `appendix_i_endogenous_qe_source_seed`: `profile_directed_refinement_partial_warning`, lprob gain `782.6447640618644`, accepted moves `24`, post-cloud improving rate `0.4732142857142857`, post best gain `19.88295328395543`.
- `appendix_j_strict_1983q1_2008q2`: `profile_directed_refinement_partial_warning`, lprob gain `438.48244075425373`, accepted moves `24`, post-cloud improving rate `0.4888888888888889`, post best gain `15.393892268383297`.
- `appendix_j_strict_1983q1_2008q3`: `profile_directed_refinement_partial_warning`, lprob gain `571.6171603487228`, accepted moves `24`, post-cloud improving rate `0.5`, post best gain `21.07334240893988`.
- `appendix_k_extended_1983q1_2019q4`: `profile_directed_refinement_partial_warning`, lprob gain `916.192047905548`, accepted moves `24`, post-cloud improving rate `0.5`, post best gain `30.560197245729796`.

## Route Matrix

| seed | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | profile_directed_refinement_partial_warning | gain=782.6447640618644 accepted=24 evals=25 post_finite=112/112 post_improve_rate=0.4732142857142857 post_best_gain=19.88295328395543 top_remaining=rootb1:plus:19.882953;rootb2:plus:19.882953;rootk1:plus:18.725665;rootk2:plus:18.725665;sig_l:minus:16.239298;zeta_w:plus:10.411098;sig_qe_b:plus:10.333865;sig_qe_k:plus:9.9613582;rho_i:plus:8.6884496;sig_u:plus:7.9640595 | candidate improved but pre-sampler stationarity warning remains | bounded profile-directed refinement only; not certified mode, covariance, sampler, table, figure, or final BGS replication | continue bounded mode construction or record Appendix I/J/K pre-sampler blocker |
| appendix_j_strict_1983q1_2008q2 | profile_directed_refinement_partial_warning | gain=438.48244075425373 accepted=24 evals=25 post_finite=90/90 post_improve_rate=0.4888888888888889 post_best_gain=15.393892268383297 top_remaining=zeta_w:plus:15.393892;rho_w:plus:10.384779;rho_u:plus:9.949805;mu_w:minus:8.8203363;sig_w:plus:7.48491;rho_i:plus:6.7700896;sig_i:plus:5.9375477;h:minus:5.6399163;sig_u:plus:5.5197762;sig_z:plus:4.5915068 | candidate improved but pre-sampler stationarity warning remains | bounded profile-directed refinement only; not certified mode, covariance, sampler, table, figure, or final BGS replication | continue bounded mode construction or record Appendix I/J/K pre-sampler blocker |
| appendix_j_strict_1983q1_2008q3 | profile_directed_refinement_partial_warning | gain=571.6171603487228 accepted=24 evals=25 post_finite=90/90 post_improve_rate=0.5 post_best_gain=21.07334240893988 top_remaining=sig_l:minus:21.073342;rho_u:plus:17.297955;zeta_w:plus:13.312278;rho_w:plus:9.3663871;mu_w:minus:8.0175995;theta:plus:7.5883416;sig_w:plus:6.9293822;rho_i:plus:6.6407653;sig_i:plus:5.9141495;h:minus:5.44723 | candidate improved but pre-sampler stationarity warning remains | bounded profile-directed refinement only; not certified mode, covariance, sampler, table, figure, or final BGS replication | continue bounded mode construction or record Appendix I/J/K pre-sampler blocker |
| appendix_k_extended_1983q1_2019q4 | profile_directed_refinement_partial_warning | gain=916.192047905548 accepted=24 evals=25 post_finite=108/108 post_improve_rate=0.5 post_best_gain=30.560197245729796 top_remaining=sig_l:minus:30.560197;rootb1:plus:19.648632;rootb2:plus:19.648632;rootk1:plus:18.932989;rootk2:plus:18.932989;zeta_w:plus:17.243177;sig_qe_b:plus:10.344;rho_w:plus:10.282515;sig_qe_k:plus:10.276386;mu_w:minus:10.261463 | candidate improved but pre-sampler stationarity warning remains | bounded profile-directed refinement only; not certified mode, covariance, sampler, table, figure, or final BGS replication | continue bounded mode construction or record Appendix I/J/K pre-sampler blocker |
