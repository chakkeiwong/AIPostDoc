# D436 Phase Result: Appendix J Rho-G Source Boundary

Date: 2026-07-05 HKT

D436 profiles the single D431 positive-curvature direction, `rho_g`, for both
strict Appendix J endpoint hypotheses. The source equation is the
government-spending law `g = rho_g*g(-1) + e_g + rho_gz*e_z`. The source YAML
calibrates `rho_g` at `0.8` and estimates it with a beta prior centered at
`0.5`.

## Endpoint Verdicts

- `appendix_j_strict_1983q1_2008q2`: `appendix_j_rhog_prior_boundary_tension`. appendix_j_strict_1983q1_2008q2: rho_g profile improves from center 0.77 to near-upper value 0.95, gaining 6.75936 log units.
- `appendix_j_strict_1983q1_2008q3`: `appendix_j_rhog_prior_boundary_tension`. appendix_j_strict_1983q1_2008q3: rho_g profile improves from center 0.79 to near-upper value 0.99, gaining 8.0256 log units.

## Profile Highlights

- `appendix_j_strict_1983q1_2008q2` `probe_0p950` rho_g `0.95` (inside_prior_support): lprob `-264.27343792361165`, gain `6.759364074147527`.
- `appendix_j_strict_1983q1_2008q2` `near_upper_0p990` rho_g `0.99` (inside_prior_support_near_upper): lprob `-264.84555784343934`, gain `6.187244154319842`.
- `appendix_j_strict_1983q1_2008q2` `probe_0p900` rho_g `0.9` (inside_prior_support): lprob `-265.8234049378926`, gain `5.209397059866603`.
- `appendix_j_strict_1983q1_2008q2` `near_upper_0p998` rho_g `0.998` (inside_prior_support_near_upper): lprob `-267.1095105450816`, gain `3.9232914526775744`.
- `appendix_j_strict_1983q1_2008q2` `probe_0p850` rho_g `0.85` (inside_prior_support): lprob `-267.8804890000615`, gain `3.1523129976976634`.
- `appendix_j_strict_1983q1_2008q2` `source_calibration_0p800` rho_g `0.8` (source_calibration): lprob `-269.8940219700691`, gain `1.1387800276900748`.
- `appendix_j_strict_1983q1_2008q2` `d431_center` rho_g `0.7699999999999951` (d431_center): lprob `-271.0328019977592`, gain `0.0`.
- `appendix_j_strict_1983q1_2008q2` `prior_mean_0p500` rho_g `0.5` (inside_prior_support): lprob `-280.67377252989724`, gain `-9.640970532138056`.
- `appendix_j_strict_1983q1_2008q3` `near_upper_0p990` rho_g `0.99` (inside_prior_support_near_upper): lprob `-278.72213795720967`, gain `8.025595126958535`.
- `appendix_j_strict_1983q1_2008q3` `probe_0p950` rho_g `0.95` (inside_prior_support): lprob `-278.83424051545416`, gain `7.913492568714048`.
- `appendix_j_strict_1983q1_2008q3` `near_upper_0p998` rho_g `0.998` (inside_prior_support_near_upper): lprob `-280.7428656767976`, gain `6.004867407370625`.
- `appendix_j_strict_1983q1_2008q3` `probe_0p900` rho_g `0.9` (inside_prior_support): lprob `-281.16474870856683`, gain `5.58298437560137`.
- `appendix_j_strict_1983q1_2008q3` `probe_0p850` rho_g `0.85` (inside_prior_support): lprob `-283.8421223146593`, gain `2.9056107695088826`.
- `appendix_j_strict_1983q1_2008q3` `source_calibration_0p800` rho_g `0.8` (source_calibration): lprob `-286.2936306374833`, gain `0.4541024466848853`.
- `appendix_j_strict_1983q1_2008q3` `d431_center` rho_g `0.7899999999999947` (d431_center): lprob `-286.7477330841682`, gain `0.0`.
- `appendix_j_strict_1983q1_2008q3` `prior_mean_0p500` rho_g `0.5` (inside_prior_support): lprob `-297.81505856287424`, gain `-11.067325478706039`.

## Final Clouds

- `appendix_j_strict_1983q1_2008q2` final cloud best gain `0.09686288581184499`; top `rho_z:plus:0.096862886;phi_pi:plus:0.044480031;h:plus:0.039817204;alpha:plus:0.037754238;sig_w:plus:0.03510045;zeta_p:plus:0.029028995;sig_i:plus:0.027050072;rho_g:plus:0.026830032;rho_u:minus:0.023735865;trend:plus:0.022103656;rho_w:plus:0.019659422;mu_w:plus:0.019442264`.
- `appendix_j_strict_1983q1_2008q3` final cloud best gain `0.1170926749768455`; top `rho_z:plus:0.11709267;rho_g:minus:0.10391537;sig_i:plus:0.06329845;h:plus:0.050669827;rho:plus:0.048476115;phi_pi:plus:0.045449712;mean_term_spread:plus:0.044308996;trend:plus:0.041988068;phi_y:minus:0.040919591;rho_u:minus:0.032749047;sig_w:plus:0.028195277;rho_gz:plus:0.028005704`.

## Nonclaims

No Appendix J posterior mode, covariance matrix, MCMC convergence, Tables
J.4--J.5 replication, Figures J.11--J.12 replication, paper-error claim, final
BGS truth claim, or overall committee-submission completion is certified.
