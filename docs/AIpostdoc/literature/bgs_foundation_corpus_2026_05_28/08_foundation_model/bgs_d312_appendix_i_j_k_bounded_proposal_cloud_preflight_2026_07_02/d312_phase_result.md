# D312 Phase Result: Appendix I/J/K Proposal-Cloud Preflight

Date: 2026-07-02

Verdict: `D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_PARTIAL`

D312 converts the D311 diagonal curvature screen into conservative proposal
scale artifacts and tests deterministic plus/minus one-scale local clouds
around the D310 candidates. This is a pre-sampler artifact and stationarity
screen. It is not MCMC, posterior convergence, a mode certificate, or a
covariance certificate.

## Seed Results

- `appendix_i_endogenous_qe_source_seed`: `proposal_cloud_finite_but_stationarity_warning`, finite cloud `112/112`, improving points `54`, best gain `22.252199469867264`, fallback scales `6`.
- `appendix_j_strict_1983q1_2008q2`: `proposal_cloud_finite_but_stationarity_warning`, finite cloud `90/90`, improving points `44`, best gain `17.476268607021666`, fallback scales `7`.
- `appendix_j_strict_1983q1_2008q3`: `proposal_cloud_finite_but_stationarity_warning`, finite cloud `90/90`, improving points `45`, best gain `27.56438600086858`, fallback scales `7`.
- `appendix_k_extended_1983q1_2019q4`: `proposal_cloud_finite_but_stationarity_warning`, finite cloud `108/108`, improving points `53`, best gain `35.95612761594202`, fallback scales `6`.

## Route Matrix

| seed | status | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | proposal_cloud_finite_but_stationarity_warning | finite=112/112 improving=54 improve_rate=0.48214285714285715 best_gain=22.252199469867264 fallback_scales=6 top_improvers=rootb1:plus:22.252199;rootb2:plus:22.252199;rootk1:plus:21.040987;rootk2:plus:21.040987;sig_l:minus:19.894492;zeta_w:plus:13.128137;sig_qe_b:plus:12.105237;sig_qe_k:plus:11.703204;mu_w:minus:9.1316135;sig_u:plus:8.2875898 | proposal cloud is finite but candidate is locally improvable; use as warm start, not mode | proposal-cloud diagnostic only; not certified covariance, posterior mode, sampler, table, or figure replication |
| appendix_j_strict_1983q1_2008q2 | proposal_cloud_finite_but_stationarity_warning | finite=90/90 improving=44 improve_rate=0.4888888888888889 best_gain=17.476268607021666 fallback_scales=7 top_improvers=zeta_w:plus:17.476269;rho_u:plus:11.918367;rho_w:plus:11.127541;mu_w:minus:10.308181;sig_w:plus:8.7176979;rho_p:plus:7.3188754;h:minus:7.2657008;sig_u:plus:7.1270359;rho_i:plus:6.9643383;sig_i:plus:6.4828385 | proposal cloud is finite but candidate is locally improvable; use as warm start, not mode | proposal-cloud diagnostic only; not certified covariance, posterior mode, sampler, table, or figure replication |
| appendix_j_strict_1983q1_2008q3 | proposal_cloud_finite_but_stationarity_warning | finite=90/90 improving=45 improve_rate=0.5 best_gain=27.56438600086858 fallback_scales=7 top_improvers=sig_l:minus:27.564386;rho_u:plus:24.043383;zeta_w:plus:17.140438;theta:minus:12.78877;rho_w:plus:11.008819;mu_w:minus:10.274174;sig_w:plus:8.6825276;rho_p:plus:7.4893801;sig_u:plus:7.4716177;h:minus:7.4343121 | proposal cloud is finite but candidate is locally improvable; use as warm start, not mode | proposal-cloud diagnostic only; not certified covariance, posterior mode, sampler, table, or figure replication |
| appendix_k_extended_1983q1_2019q4 | proposal_cloud_finite_but_stationarity_warning | finite=108/108 improving=53 improve_rate=0.49074074074074076 best_gain=35.95612761594202 fallback_scales=6 top_improvers=sig_l:minus:35.956128;rootb1:plus:21.981635;rootb2:plus:21.981635;zeta_w:plus:20.861771;rootk1:plus:20.832793;rootk2:plus:20.832793;mu_w:minus:12.359432;sig_qe_b:plus:12.104004;sig_qe_k:plus:11.688182;rho_w:plus:11.615013 | proposal cloud is finite but candidate is locally improvable; use as warm start, not mode | proposal-cloud diagnostic only; not certified covariance, posterior mode, sampler, table, or figure replication |
