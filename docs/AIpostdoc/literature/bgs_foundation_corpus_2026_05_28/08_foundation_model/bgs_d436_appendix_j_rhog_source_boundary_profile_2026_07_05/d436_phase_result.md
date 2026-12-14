# D436 Phase Result: Appendix J Rho-G Source-Boundary Profile

Date: 2026-07-05 HKT

Verdict: `D436_APPENDIX_J_RHOG_PROFILE_BOUNDARY_BLOCKED`

D436 profiles the single D431 positive-curvature direction, `rho_g`, for both
strict Appendix J pre-crisis endpoints. It does not run MCMC, does not compute
a full Hessian or covariance matrix, and does not reproduce Tables J.4--J.5 or
Figures J.11--J.12.

## Endpoint Results

- `appendix_j_strict_1983q1_2008q2`: `appendix_j_rhog_improved_but_still_partial`, best `rho_g=0.95`, best lprob `-264.27343792361165`, gain versus D431 `6.759364074147527`, local-cloud best gain `0.2991516770321141`.
- `appendix_j_strict_1983q1_2008q3`: `appendix_j_rhog_profile_boundary_blocked`, best `rho_g=0.98`, best lprob `-278.36791438696275`, gain versus D431 `8.379818697205451`, local-cloud best gain `0.36865900811000074`.

## Route Matrix

| seed | classification | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
| appendix_j_strict_1983q1_2008q2 | appendix_j_rhog_improved_but_still_partial | best_rho_g=0.95 region=inside_upward_profile gain_vs_d431=6.759364074147527 cloud_gain=0.2991516770321141 cloud_top=rho_z:plus:0.29915168;phi_pi:plus:0.13613053;h:plus:0.11270803;rho_g:plus:0.076350358;sig_w:plus:0.075826261;alpha:plus:0.071122005;zeta_p:plus:0.068095822;mu_w:plus:0.059077536;rho_gz:plus:0.055232866;sig_i:plus:0.052402913;rho_u:minus:0.043755264;Phi_p:minus:0.042775783 error= | Appendix J improves after rho_g profiling but remains partial and not sampler-ready | not posterior, not covariance, not sampler, not Tables J.4-J.5, not Figures J.11-J.12 |
| appendix_j_strict_1983q1_2008q3 | appendix_j_rhog_profile_boundary_blocked | best_rho_g=0.98 region=near_upper_bound gain_vs_d431=8.379818697205451 cloud_gain=0.36865900811000074 cloud_top=rho_z:plus:0.36865901;sig_i:plus:0.18910365;mean_term_spread:plus:0.14491019;h:plus:0.14486338;phi_pi:plus:0.13804452;rho:plus:0.1184451;trend:plus:0.10154975;phi_y:minus:0.085912138;rho_gz:plus:0.080003233;alpha:plus:0.079190382;rho_u:minus:0.070340595;mean_spread:minus:0.064710269 error= | Appendix J remains posterior/covariance blocked by high-persistence profile pressure | not posterior, not covariance, not sampler, not Tables J.4-J.5, not Figures J.11-J.12 |

## Interpretation

Appendix J remains a constructible route, but D436 must be read only as a
source-boundary/profile diagnostic. A rising high-persistence profile is a
reason to keep the Appendix J posterior/output route blocked unless a
same-endpoint posterior or official output route explains the target object.

## Nonclaims

No Appendix J posterior mode, covariance matrix, MCMC convergence, Table
J.4--J.5 replication, Figure J.11--J.12 replication, paper-error claim, final
BGS truth claim, or overall committee-submission completion is certified.
