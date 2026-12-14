# D316 Phase Result: Appendix I/J/K Bounded Mode-Construction Viability

Date: 2026-07-02

Verdict: `D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_PARTIAL`

D316 starts from D315 refined candidates and runs a bounded deterministic
cloud/retry ladder. It does not use pydsge optimizers, MCMC, posterior
sampling, covariance estimation, counterfactuals, table reconstruction, or
figure reconstruction. A pass only nominates a later sampler-smoke plan; a
partial result preserves the pre-sampler blocker.

## Seed Results

- `appendix_i_endogenous_qe_source_seed`: `mode_construction_viability_partial_warning`, gain vs D315 `1029.4520388487817`, accepted moves `96`, final cloud improving rate `0.48214285714285715`, final best gain `18.416130387282465`.
- `appendix_j_strict_1983q1_2008q2`: `mode_construction_viability_partial_warning`, gain vs D315 `573.6134202654962`, accepted moves `96`, final cloud improving rate `0.4777777777777778`, final best gain `13.593894037499012`.
- `appendix_j_strict_1983q1_2008q3`: `mode_construction_viability_partial_warning`, gain vs D315 `668.7883751875238`, accepted moves `96`, final cloud improving rate `0.4888888888888889`, final best gain `16.847159129178635`.
- `appendix_k_extended_1983q1_2019q4`: `mode_construction_viability_partial_warning`, gain vs D315 `1253.4239979205286`, accepted moves `96`, final cloud improving rate `0.49074074074074076`, final best gain `25.82731885004432`.

## Route Matrix

| seed | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | mode_construction_viability_partial_warning | gain_vs_d315=1029.4520388487817 accepted=96 evals=97 rounds=6 stop=max_rounds_exhausted final_finite=112/112 final_improve_rate=0.48214285714285715 final_best_gain=18.416130387282465 top_remaining=28:rootb1:plus:18.41613;29:rootb2:plus:18.41613;30:rootk1:plus:17.308469;31:rootk2:plus:17.308469;1:sig_l:minus:13.497967;44:sig_qe_b:plus:9.2768095;45:sig_qe_k:plus:8.9255534;9:zeta_w:plus:8.6967397;21:rho_i:plus:8.3047254;41:sig_u:plus:7.2743981 | bounded ladder improves candidate but pre-sampler stationarity warning remains | bounded deterministic viability only; not certified mode, covariance, sampler, table, figure, or final BGS replication | preserve Appendix I/J/K pre-sampler blocker or design a stronger bounded mode protocol |
| appendix_j_strict_1983q1_2008q2 | mode_construction_viability_partial_warning | gain_vs_d315=573.6134202654962 accepted=96 evals=97 rounds=6 stop=max_rounds_exhausted final_finite=90/90 final_improve_rate=0.4777777777777778 final_best_gain=13.593894037499012 top_remaining=9:zeta_w:plus:13.593894;22:rho_w:plus:9.4495519;23:rho_u:plus:8.7445098;26:mu_w:minus:7.5690576;19:rho_i:plus:6.5679439;33:sig_w:plus:6.5065781;31:sig_i:plus:5.3270292;3:h:minus:4.5815259;34:sig_u:plus:4.5454806;40:mean_term_spread:plus:3.6254101 | bounded ladder improves candidate but pre-sampler stationarity warning remains | bounded deterministic viability only; not certified mode, covariance, sampler, table, figure, or final BGS replication | preserve Appendix I/J/K pre-sampler blocker or design a stronger bounded mode protocol |
| appendix_j_strict_1983q1_2008q3 | mode_construction_viability_partial_warning | gain_vs_d315=668.7883751875238 accepted=96 evals=97 rounds=6 stop=max_rounds_exhausted final_finite=90/90 final_improve_rate=0.4888888888888889 final_best_gain=16.847159129178635 top_remaining=1:sig_l:minus:16.847159;23:rho_u:plus:13.130335;9:zeta_w:plus:10.701238;22:rho_w:plus:7.8711473;19:rho_i:plus:6.6884152;26:mu_w:minus:6.3595114;33:sig_w:plus:5.6624669;31:sig_i:plus:5.4153957;3:h:minus:4.079476;34:sig_u:plus:3.5994298 | bounded ladder improves candidate but pre-sampler stationarity warning remains | bounded deterministic viability only; not certified mode, covariance, sampler, table, figure, or final BGS replication | preserve Appendix I/J/K pre-sampler blocker or design a stronger bounded mode protocol |
| appendix_k_extended_1983q1_2019q4 | mode_construction_viability_partial_warning | gain_vs_d315=1253.4239979205286 accepted=96 evals=97 rounds=6 stop=max_rounds_exhausted final_finite=108/108 final_improve_rate=0.49074074074074076 final_best_gain=25.82731885004432 top_remaining=1:sig_l:minus:25.827319;26:rootb1:plus:18.204802;27:rootb2:plus:18.204802;28:rootk1:plus:17.497814;29:rootk2:plus:17.497814;9:zeta_w:plus:14.559923;19:rho_i:plus:9.861533;42:sig_qe_b:plus:9.2946218;22:rho_w:plus:9.2122007;43:sig_qe_k:plus:9.2113049 | bounded ladder improves candidate but pre-sampler stationarity warning remains | bounded deterministic viability only; not certified mode, covariance, sampler, table, figure, or final BGS replication | preserve Appendix I/J/K pre-sampler blocker or design a stronger bounded mode protocol |
