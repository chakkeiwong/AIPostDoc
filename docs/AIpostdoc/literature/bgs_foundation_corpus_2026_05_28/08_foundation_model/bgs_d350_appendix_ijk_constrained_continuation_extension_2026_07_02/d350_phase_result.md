# D350 Phase Result: Appendix I/J/K Constrained Continuation Extension

Date: 2026-07-02

Verdict: `D350_CONSTRAINED_EXTENSION_PARTIAL`

D350 continued from D349 constrained candidates with the same source-consistency
guards. It did not edit source YAML/data/model files and did not run covariance,
posterior sampling, MCMC, counterfactuals, or Appendix output replication.

## Route Matrix

| seed | status | evidence | remaining top directions |
| --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | constrained_continuation_partial_warning | final gain vs D349 `337.39600752216506`; best gain `2.4404928345657027` vs D349 `3.2210310350512827`; improve rate `0.42342342342342343` | `43:sig_cbl:plus:2.4404928;25:rho_u:plus:0.40782079;31:rootk2:plus:0.25873226;22:rho_z:plus:0.25400306;48:LEV:minus:0.25109031;45:sig_qe_k:plus:0.19026048;50:lamb_cbl:minus:0.18558536;29:rootb2:plus:0.16212428;53:trend:minus:0.15954227;40:sig_w:plus:0.13076738;20:rho_g:plus:0.12347583;8:zeta_p:plus:0.1216569` |
| appendix_j_strict_1983q1_2008q2 | constrained_continuation_partial_warning | final gain vs D349 `215.19763076076498`; best gain `0.2767961931209584` vs D349 `3.336522730217382`; improve rate `0.3111111111111111` | `20:rho_z:plus:0.27679619;38:LEV:minus:0.11027438;8:zeta_p:plus:0.10914396;18:rho_g:plus:0.10750804;29:sig_z:plus:0.10047816;4:phiss:minus:0.091545478;12:phi_pi:plus:0.076833696;39:theta:plus:0.069052437;22:rho_w:plus:0.061264096;3:h:plus:0.050873103;42:trend:minus:0.048487629;31:sig_i:plus:0.040691795` |
| appendix_j_strict_1983q1_2008q3 | constrained_continuation_partial_warning | final gain vs D349 `210.14043379708767`; best gain `0.31472868404040355` vs D349 `3.7324571089584424`; improve rate `0.3333333333333333` | `20:rho_z:plus:0.31472868;4:phiss:minus:0.16420955;40:mean_term_spread:plus:0.14595828;11:psi:plus:0.13980297;18:rho_g:plus:0.11655536;29:sig_z:plus:0.11064883;22:rho_w:plus:0.10677925;8:zeta_p:plus:0.081302851;1:sig_l:plus:0.079748705;12:phi_pi:plus:0.073493514;0:sig_c:plus:0.065616594;3:h:plus:0.065059824` |
| appendix_k_extended_1983q1_2019q4 | constrained_continuation_partial_warning | final gain vs D349 `843.2358145351668`; best gain `2.473508425157206` vs D349 `5.746066849537783`; improve rate `0.5046728971962616` | `41:sig_cbl:plus:2.4735084;19:rho_i:plus:2.2895231;23:rho_u:plus:1.2649119;0:sig_c:minus:0.47312829;26:rootb1:plus:0.47269888;27:rootb2:plus:0.46161238;20:rho_z:plus:0.45433031;36:sig_i:plus:0.44854127;28:rootk1:plus:0.40346173;39:sig_u:plus:0.38774092;29:rootk2:plus:0.37786724;49:mean_term_spread:plus:0.36258234` |

## Artifacts

- Summary: `run/d350_constrained_extension_summary.tsv`
- Trace: `run/d350_constrained_extension_trace.tsv`
- Round summary: `run/d350_constrained_extension_round_summary.tsv`
- Final cloud: `run/d350_constrained_extension_final_cloud.tsv`
- Route matrix: `run/d350_route_matrix.tsv`

## Nonclaims

- No Appendix I/J/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, or paper-error claim is certified.
