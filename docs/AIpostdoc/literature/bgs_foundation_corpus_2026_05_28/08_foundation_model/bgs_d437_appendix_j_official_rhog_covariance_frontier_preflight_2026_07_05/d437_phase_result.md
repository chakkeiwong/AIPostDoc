# D437 Appendix J Official-rho_g Covariance-Frontier Preflight Result

Date: 2026-07-05 HKT

Verdict: `appendix_j_official_rhog_covariance_frontier_partial`

D437 tests the Appendix J centers nominated by D435: both strict pre-crisis
endpoint candidates with `rho_g` set to the official Table J.5 posterior mode
`0.976`. It does not run MCMC, does not claim posterior convergence, and does
not reproduce Tables J.4--J.5 or Figures J.11--J.12.

## Endpoint Results

- `appendix_j_strict_1983q1_2008q2`: `appendix_j_official_rhog_proposal_frontier_partial`. proposal cloud remains locally improvable lprob `-264.19800331501784`, diag positives `0`, precision min eigenvalue `67.92377740221788`, proposal best gain `0.8733814227224457`.
- `appendix_j_strict_1983q1_2008q3`: `appendix_j_official_rhog_proposal_frontier_partial`. proposal cloud remains locally improvable lprob `-278.3419094495245`, diag positives `0`, precision min eigenvalue `78.28653195583495`, proposal best gain `1.4082629950265755`.

## Nonclaims

No Appendix J posterior mode, covariance matrix for the full estimated
surface, MCMC convergence, Tables J.4--J.5 replication, Figures J.11--J.12
replication, paper-error claim, final BGS truth claim, or overall
committee-submission completion is certified.
