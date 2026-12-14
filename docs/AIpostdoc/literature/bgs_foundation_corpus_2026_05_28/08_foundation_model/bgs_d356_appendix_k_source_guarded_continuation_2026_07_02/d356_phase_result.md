# D356 Phase Result: Appendix K Source-Guarded Continuation

Date: 2026-07-02

Verdict: `D356_APPENDIX_K_SOURCE_GUARDED_CONTINUATION_PARTIAL`

D356 ran bounded Appendix K-only continuation from D355 source-root projected
candidates while enforcing source-root anchor bands and positivity guards at
every trial. It did not edit source YAML/data/model files and did not run
covariance, posterior sampling, MCMC, counterfactuals, or Appendix-output
replication.

## Candidate Summary

| start | status | final lprob | improve rate | best gain | guard ok | top remaining directions |
| --- | --- | --- | --- | --- | --- | --- |
| published_named_roots_sigl_0.1 | source_guarded_continuation_partial | -1260.4264789751674 | 0.46078431372549017 | 2.159366051158486 | True | 41:sig_cbl:plus:2.1593661;23:rho_u:plus:0.5099008;20:rho_z:plus:0.40979349;49:mean_term_spread:plus:0.27852897;11:psi:plus:0.26998351;37:sig_p:minus:0.20082009;18:rho_g:plus:0.19507387;8:zeta_p:plus:0.17551351;51:trend:minus:0.15629326;38:sig_w:plus:0.15554849;34:sig_z:plus:0.12137428;46:LEV:minus:0.11665277 |
| published_named_roots_sigl_0.25 | source_guarded_continuation_partial | -1260.5573214318895 | 0.46078431372549017 | 2.1588084811207864 | True | 41:sig_cbl:plus:2.1588085;23:rho_u:plus:0.5020211;20:rho_z:plus:0.40784629;49:mean_term_spread:plus:0.28090761;11:psi:plus:0.27545969;18:rho_g:plus:0.1968234;8:zeta_p:plus:0.19390365;37:sig_p:minus:0.18764746;51:trend:minus:0.17045189;38:sig_w:plus:0.15555661;40:sig_lk:plus:0.15469349;34:sig_z:plus:0.1202178 |

## Route Decision

- Route: `appendix_k_source_guarded_continuation_partial_blocker`
- Status: `partial_blocked`
- Evidence: best_start=published_named_roots_sigl_0.25 final_lprob=-1260.5573214318895 gain=159.90876239051408 finite=102/102 improve_rate=0.46078431372549017 best_gain=2.1588084811207864 top=41:sig_cbl:plus:2.1588085;23:rho_u:plus:0.5020211;20:rho_z:plus:0.40784629;49:mean_term_spread:plus:0.28090761;11:psi:plus:0.27545969;18:rho_g:plus:0.1968234;8:zeta_p:plus:0.19390365;37:sig_p:minus:0.18764746;51:trend:minus:0.17045189;38:sig_w:plus:0.15555661;40:sig_lk:plus:0.15469349;34:sig_z:plus:0.1202178 guard=True:ok
- Next action: integrate as Appendix K source-guarded pre-sampler blocker unless a narrower source-backed CBL/persistence repair is found

## Artifacts

- Summary: `run/d356_summary.tsv`
- Start screen: `run/d356_start_screen.tsv`
- Trace: `run/d356_source_guarded_trace.tsv`
- Round summary: `run/d356_round_summary.tsv`
- Final cloud: `run/d356_final_cloud.tsv`
- Route matrix: `run/d356_route_matrix.tsv`
- JSON result: `run/d356_appendix_k_source_guarded_continuation_result.json`

## Nonclaims

- No Appendix K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error proof, or committee
  submission readiness is certified.
