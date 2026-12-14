# D437 Phase Result: Appendix J Official-Anchor Covariance Preflight

Date: 2026-07-05 HKT

Verdict: `D437_APPENDIX_J_OFFICIAL_ANCHOR_DIAGNOSTIC_ONLY`

D437 starts from the official Appendix J Table J.5 \(\rho_g=0.976\) anchor
found in D435 and runs bounded diagonal-curvature and deterministic
proposal-cloud diagnostics for both strict pre-crisis endpoint hypotheses.
It does not compute a full Hessian, does not run MCMC, and does not reproduce
Tables J.4--J.5 or Figures J.11--J.12.

## Endpoint Results

- `appendix_j_strict_1983q1_2008q2`: `appendix_j_official_anchor_regularized_diagnostic_only`, lprob `-264.19800331501784`, gain versus D431 `6.8347986827413365`, negative curvature `45/45`, proposal best gain `0.14480155276032747`.
- `appendix_j_strict_1983q1_2008q3`: `appendix_j_official_anchor_regularized_diagnostic_only`, lprob `-278.3419094495245`, gain versus D431 `8.405823634643696`, negative curvature `45/45`, proposal best gain `0.18701084422986014`.

## Route Matrix

| seed | classification | evidence | committee effect | nonclaim |
| --- | --- | --- | --- | --- |
| appendix_j_strict_1983q1_2008q2 | appendix_j_official_anchor_regularized_diagnostic_only | lprob=-264.19800331501784 gain_vs_d431=6.8347986827413365 curv=45/45 negative positive=0 top_positive= proposal_finite=1.0 proposal_improve=0.45555555555555555 proposal_best=0.14480155276032747 top=rho_z:plus:0.14480155;h:plus:0.062608224;zeta_p:plus:0.042171902;rho_u:minus:0.039088046;rho_g:minus:0.037117793;alpha:plus:0.036675246;phi_pi:plus:0.035367094;rho_gz:plus:0.034219957;theta:minus:0.030012044;rho_w:plus:0.028559614;sig_w:plus:0.027957209;zeta_w:minus:0.025364317 error= | official anchor is useful but covariance-frontier claim remains too weak; report as diagnostic-only | not posterior mode, not publication covariance, not MCMC, not Tables J.4-J.5, not Figures J.11-J.12 |
| appendix_j_strict_1983q1_2008q3 | appendix_j_official_anchor_regularized_diagnostic_only | lprob=-278.3419094495245 gain_vs_d431=8.405823634643696 curv=45/45 negative positive=0 top_positive= proposal_finite=1.0 proposal_improve=0.43333333333333335 proposal_best=0.18701084422986014 top=rho_z:plus:0.18701084;h:plus:0.076212418;alpha:plus:0.067985904;sig_i:plus:0.058636962;rho_u:minus:0.045008327;rho_w:plus:0.040222694;rho_gz:plus:0.039230714;mean_term_spread:plus:0.038105828;phi_pi:plus:0.035030829;rho:plus:0.034672452;trend:plus:0.03184616;rho_lk:plus:0.025199128 error= | official anchor is useful but covariance-frontier claim remains too weak; report as diagnostic-only | not posterior mode, not publication covariance, not MCMC, not Tables J.4-J.5, not Figures J.11-J.12 |

## Interpretation

The official high-\(\rho_g\) region is a legitimate Appendix J source anchor,
but covariance/proposal mechanics still cannot be read as published Appendix J
replication. Same-object replication would still require the same endpoint,
posterior/draw object, and table/figure extraction route.

## Nonclaims

No Appendix J posterior mode, publication covariance, MCMC convergence,
Tables J.4--J.5 replication, Figures J.11--J.12 replication, paper-error
claim, final BGS truth claim, or overall committee-submission completion is
certified.
