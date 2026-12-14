# D313 Phase Result: Appendix I/J/K Bounded Stationarity Repair

Date: 2026-07-02

Verdict: `D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_PARTIAL`

D313 responds to the D312 proposal-cloud stationarity warnings. It uses only
D312 finite improving directions, accepts only finite lprob-improving moves,
and reruns the deterministic cloud screen. This remains below posterior mode,
covariance, MCMC, and appendix replication.

## Seed Results

- `appendix_i_endogenous_qe_source_seed`: `stationarity_repair_partial_warning`, lprob gain `663.0535604825272`, accepted repairs `60`, post-cloud improving rate `0.48214285714285715`, post best gain `21.447032678046526`.
- `appendix_j_strict_1983q1_2008q2`: `stationarity_repair_partial_warning`, lprob gain `397.69841352292724`, accepted repairs `60`, post-cloud improving rate `0.5`, post best gain `16.375291358206596`.
- `appendix_j_strict_1983q1_2008q3`: `stationarity_repair_partial_warning`, lprob gain `492.7014175598856`, accepted repairs `58`, post-cloud improving rate `0.4888888888888889`, post best gain `24.463002862495614`.
- `appendix_k_extended_1983q1_2019q4`: `stationarity_repair_partial_warning`, lprob gain `812.526973064012`, accepted repairs `60`, post-cloud improving rate `0.5`, post best gain `33.882090984263414`.

## Route Matrix

| seed | status | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | stationarity_repair_partial_warning | gain=663.0535604825272 accepted=60 evals=61 post_finite=112/112 post_improve_rate=0.48214285714285715 post_best_gain=21.447032678046526 top_remaining=rootb1:plus:21.447033;rootb2:plus:21.447033;rootk1:plus:20.258667;rootk2:plus:20.258667;sig_l:minus:18.155112;zeta_w:plus:12.052595;sig_qe_b:plus:11.48938;sig_qe_k:plus:11.096592;mu_w:minus:8.3517485;rho_i:plus:8.1124971 | repair improves the candidate but preserves a pre-sampler stationarity warning | bounded stationarity repair only; not certified mode, covariance, sampler, table, or figure replication |
| appendix_j_strict_1983q1_2008q2 | stationarity_repair_partial_warning | gain=397.69841352292724 accepted=60 evals=61 post_finite=90/90 post_improve_rate=0.5 post_best_gain=16.375291358206596 top_remaining=zeta_w:plus:16.375291;rho_u:plus:11.101266;rho_w:plus:10.62155;mu_w:minus:9.5815312;sig_w:plus:8.1694137;rho_i:plus:6.7984343;sig_u:plus:6.4808336;h:minus:6.4529305;sig_i:plus:6.117948;rho_p:plus:5.5094581 | repair improves the candidate but preserves a pre-sampler stationarity warning | bounded stationarity repair only; not certified mode, covariance, sampler, table, or figure replication |
| appendix_j_strict_1983q1_2008q3 | stationarity_repair_partial_warning | gain=492.7014175598856 accepted=58 evals=61 post_finite=90/90 post_improve_rate=0.4888888888888889 post_best_gain=24.463002862495614 top_remaining=sig_l:minus:24.463003;rho_u:plus:21.029755;zeta_w:plus:15.407808;rho_w:plus:10.239992;mu_w:minus:9.3041486;sig_w:plus:7.966978;sig_u:plus:6.5774304;rho_i:plus:6.454584;h:minus:6.3038806;sig_i:plus:6.0488266 | repair improves the candidate but preserves a pre-sampler stationarity warning | bounded stationarity repair only; not certified mode, covariance, sampler, table, or figure replication |
| appendix_k_extended_1983q1_2019q4 | stationarity_repair_partial_warning | gain=812.526973064012 accepted=60 evals=61 post_finite=108/108 post_improve_rate=0.5 post_best_gain=33.882090984263414 top_remaining=sig_l:minus:33.882091;rootb1:plus:21.190661;rootb2:plus:21.190661;rootk1:plus:20.064627;rootk2:plus:20.064627;zeta_w:plus:19.577846;mu_w:minus:11.659879;sig_qe_b:plus:11.491673;rho_w:plus:11.296433;sig_qe_k:plus:11.084071 | repair improves the candidate but preserves a pre-sampler stationarity warning | bounded stationarity repair only; not certified mode, covariance, sampler, table, or figure replication |
