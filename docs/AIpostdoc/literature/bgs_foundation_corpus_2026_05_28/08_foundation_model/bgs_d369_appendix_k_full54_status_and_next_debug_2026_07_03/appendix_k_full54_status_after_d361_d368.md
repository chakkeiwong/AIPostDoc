# Appendix K Status After D361-D368

## What is now solved

- A finite, source-root-guarded Appendix K candidate exists at the D361 point.
- The candidate has lprob `-598.7725069859783` and no source-root violation.
- A selected 18-parameter posterior-mechanics dossier passed in D364.
- Naive full-54 random movement failed in D365 because root-pair gaps broke source guards.
- The root-pair failure was repaired in D366 by a guarded root-block proposal.
- Full-54 sequential sampler smoke passed in D367.
- D368 confirms full-54 chains are finite, moving, and source-root safe under the repaired proposal.

## What is not solved

- Full-54 split-chain coherence failed: only `8/54` dimensions passed the D368 R-hat proxy.
- Therefore Appendix K does not yet have a publication-grade full-54 posterior convergence certificate.
- D368 cannot be used to claim Appendix K posterior replication, table replication, figure replication, Dynare agreement, final BGS truth, or paper-error proof.

## Main failure families

- financial_cbl_boundary: 3/4 fail, 0 severe
- measurement_or_steady_state: 6/6 fail, 4 severe
- nominal_real_rigidity: 9/9 fail, 8 severe
- other: 3/3 fail, 3 severe
- persistence: 9/11 fail, 4 severe
- policy_or_spread_rule: 4/4 fail, 2 severe
- qe_root_pair: 4/4 fail, 4 severe
- shock_scale: 8/13 fail, 5 severe

## Worst R-hat proxy rows

- `rho_gz` (persistence): R-hat proxy `4.719`
- `phiss` (nominal_real_rigidity): R-hat proxy `3.734`
- `rho_p` (persistence): R-hat proxy `3.289`
- `i_w` (nominal_real_rigidity): R-hat proxy `3.214`
- `phi_pi` (policy_or_spread_rule): R-hat proxy `3.147`
- `rootb2` (qe_root_pair): R-hat proxy `3.119`
- `sig_c` (shock_scale): R-hat proxy `3.118`
- `rho_r` (persistence): R-hat proxy `3.051`
- `mean_l` (measurement_or_steady_state): R-hat proxy `3.028`
- `rootb1` (qe_root_pair): R-hat proxy `2.998`
- `Phi_p` (nominal_real_rigidity): R-hat proxy `2.935`
- `mean_Pi` (measurement_or_steady_state): R-hat proxy `2.774`
- `rho_cbl` (persistence): R-hat proxy `2.681`
- `rootk1` (qe_root_pair): R-hat proxy `2.608`
- `mu_w` (other): R-hat proxy `2.599`

## Watched cross-chain spread warnings

- `pac` median spread / pooled sd `2.223`
- `lamb_cbl` median spread / pooled sd `2.765`
- `rho_z` median spread / pooled sd `2.077`
- `rho` median spread / pooled sd `2.035`
- `LEV` median spread / pooled sd `2.089`
- `sig_c` median spread / pooled sd `5.783`

## Root-gap status

- Minimum stored root gap in D368: `0.0032657860076212852`. Root gaps remained above the source guard, so the current blocker is not root-guard collapse.
