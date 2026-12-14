# D368 Phase Result: Appendix K Full-54 Posterior-Mechanics Dossier

Date: 2026-07-03 HKT

Verdict: `D368_APPENDIX_K_FULL54_POSTERIOR_MECHANICS_WEAK_INCOHERENT_PARTIAL`

D368 ran bounded full-54 posterior-mechanics chains using the D366 root-block proposal. It is not a publication-grade convergence run.

## Chain Summary

- seed `36801`: acceptance `0.52`, finite proposal `0.9111111111111111`, guard reject `0.0`, best gain `0.0`
- seed `36802`: acceptance `0.5288888888888889`, finite proposal `0.9244444444444444`, guard reject `0.0044444444444444444`, best gain `0.0`
- seed `36803`: acceptance `0.5433333333333333`, finite proposal `0.9544444444444444`, guard reject `0.0`, best gain `0.0`
- seed `36804`: acceptance `0.5533333333333333`, finite proposal `0.9666666666666667`, guard reject `0.0`, best gain `0.0`

## Split-Chain Proxy

- pass fraction at R-hat proxy <= 1.35: `0.14814814814814814`
- worst proxy rows:
  - `rho_gz`: `4.718949320371402`
  - `phiss`: `3.733614791434696`
  - `rho_p`: `3.289278751470913`
  - `i_w`: `3.2138037878527697`
  - `phi_pi`: `3.146690319389046`
  - `rootb2`: `3.118560991232801`
  - `sig_c`: `3.117608904756108`
  - `rho_r`: `3.0513896976779034`

## Route Decision

- Route: `appendix_k_full54_posterior_mechanics_weak_incoherent_partial`
- Status: `weak_incoherent_partial`
- Evidence: chains=4 finite=True moving=True acceptance=[0.52, 0.5289, 0.5433, 0.5533] finite_prop=[0.9111, 0.9244, 0.9544, 0.9667] guard=[0.0, 0.0044, 0.0, 0.0] best_gain=0.0 root_ok=True support_collapse=False rhat_pass_fraction=0.14814814814814814 worst_rhat=4.718949320371402
- Next action: diagnose failing R-hat/watched dimensions or report full54 mixing/nonidentification blocker

## Nonclaims

D368 is bounded posterior-mechanics evidence only. It is not publication-grade convergence, production MCMC, Appendix K replication, Dynare agreement, final BGS truth, paper-error proof, or committee readiness.
