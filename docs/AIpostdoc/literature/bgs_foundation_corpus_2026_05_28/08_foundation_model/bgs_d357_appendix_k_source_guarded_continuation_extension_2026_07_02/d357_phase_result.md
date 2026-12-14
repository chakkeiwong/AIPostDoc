# D357 Phase Result: Appendix K Source-Guarded Continuation Extension

Date: 2026-07-02

Verdict: `D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_PERSISTENT_BLOCKER`

D357 continued from the D356 source-guarded candidates under the same source
root and positivity guards. It did not edit source YAML/data/model files and
did not run covariance, posterior sampling, MCMC, counterfactuals, or Appendix
output replication.

## Candidate Summary

| start | status | final lprob | improve rate | best gain | guard ok | top remaining directions |
| --- | --- | --- | --- | --- | --- | --- |
| published_named_roots_sigl_0.1_d356 | source_guarded_continuation_partial | -1168.1961320082398 | 0.45098039215686275 | 1.9034092382980816 | True | 41:sig_cbl:plus:1.9034092;20:rho_z:plus:0.35445835;49:mean_term_spread:plus:0.18649829;8:zeta_p:plus:0.17373324;18:rho_g:plus:0.17341496;51:trend:minus:0.16609962;46:LEV:minus:0.14155672;37:sig_p:minus:0.13934654;3:h:plus:0.11668118;38:sig_w:plus:0.11297154;11:psi:plus:0.11241571;48:lamb_cbl:minus:0.1044528 |
| published_named_roots_sigl_0.25_d356 | source_guarded_continuation_partial | -1168.2320520126807 | 0.47058823529411764 | 1.9034593149158354 | True | 41:sig_cbl:plus:1.9034593;20:rho_z:plus:0.35239404;8:zeta_p:plus:0.18472052;49:mean_term_spread:plus:0.18274053;18:rho_g:plus:0.17285361;51:trend:minus:0.16830897;46:LEV:minus:0.14298688;37:sig_p:minus:0.13171339;3:h:plus:0.11935831;11:psi:plus:0.11456454;38:sig_w:plus:0.11202535;48:lamb_cbl:minus:0.10320947 |

## Slope Decay

| start | best-gain reduction vs D356 | improve-rate reduction vs D356 | sig-cbl-gain reduction vs D356 | D357 sig-cbl gain |
| --- | --- | --- | --- | --- |
| published_named_roots_sigl_0.1_d356 | 0.25595681286040417 | 0.009803921568627416 | 0.25595690000000015 | 1.9034092 |
| published_named_roots_sigl_0.25_d356 | 0.25534916620495096 | -0.009803921568627472 | 0.25534920000000016 | 1.9034593 |

## Route Decision

- Route: `appendix_k_persistent_cbl_persistence_blocker`
- Status: `persistent_blocker`
- Evidence: best_start=published_named_roots_sigl_0.1_d356 final_lprob=-1168.1961320082398 gain=92.23034696692753 finite=102/102 improve_rate=0.45098039215686275 best_gain=1.9034092382980816 top=41:sig_cbl:plus:1.9034092;20:rho_z:plus:0.35445835;49:mean_term_spread:plus:0.18649829;8:zeta_p:plus:0.17373324;18:rho_g:plus:0.17341496;51:trend:minus:0.16609962;46:LEV:minus:0.14155672;37:sig_p:minus:0.13934654;3:h:plus:0.11668118;38:sig_w:plus:0.11297154;11:psi:plus:0.11241571;48:lamb_cbl:minus:0.1044528 guard=True:ok
- Next action: integrate Appendix K as source-guarded pre-sampler blocker and document that CBL/persistence slopes persist under source-root guards

## Artifacts

- Summary: `run/d357_summary.tsv`
- Slope decay: `run/d357_slope_decay.tsv`
- Start screen: `run/d357_start_screen.tsv`
- Trace: `run/d357_source_guarded_trace.tsv`
- Round summary: `run/d357_round_summary.tsv`
- Final cloud: `run/d357_final_cloud.tsv`
- Route matrix: `run/d357_route_matrix.tsv`
- JSON result: `run/d357_appendix_k_source_guarded_extension_result.json`

## Nonclaims

- No Appendix K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error proof, or committee
  submission readiness is certified.
