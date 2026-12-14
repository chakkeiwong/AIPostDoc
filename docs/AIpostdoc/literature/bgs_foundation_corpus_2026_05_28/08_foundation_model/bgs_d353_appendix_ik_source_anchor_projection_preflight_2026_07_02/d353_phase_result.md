# D353 Phase Result: Appendix I/K Source-Anchor Projection Preflight

Date: 2026-07-02

Verdict: `D353_SOURCE_ANCHOR_PREFLIGHT_ACCEPTED`

D353 tested package-local source-anchored variants for Appendix I and Appendix
K using the same D309 pydsge setup and D349 deterministic-cloud machinery. It
did not edit source YAML/data/model files and did not run covariance, posterior
sampling, MCMC, counterfactuals, or Appendix-output replication.

## Route Matrix

| seed | route | status | evidence | next action |
| --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | source_anchor_projection_partial_but_still_blocked | partial_blocked | best_candidate=published_named_roots_sigl_0.1 finite_cloud=112/112 improve_rate=0.4375 best_gain=2.44051599080899 top=43:sig_cbl:plus:2.440516;25:rho_u:plus:0.4715381;29:rootb2:plus:0.30469293;30:rootk1:plus:0.29041586;28:rootb1:plus:0.26987498;22:rho_z:plus:0.26245896;31:rootk2:plus:0.26170691;21:rho_i:plus:0.25877448;48:LEV:minus:0.19221145;50:lamb_cbl:minus:0.17376427;53:trend:minus:0.15352382;0:sig_c:minus:0.15268316 | preserve blocker unless a narrower source-backed repair is planned |
| appendix_k_extended_1983q1_2019q4 | source_anchor_projection_blocked_no_finite_variant | blocked | no finite source-guard variant | preserve source/model blocker and integrate into committee report |

## Cloud Diagnostics

- `appendix_i_endogenous_qe_source_seed` `published_named_roots_sigl_0.075`: finite cloud `111/111`, improve rate `0.44144144144144143`, best gain `2.440530264077779`, top `43:sig_cbl:plus:2.4405303;25:rho_u:plus:0.45942402;29:rootb2:plus:0.30448618;30:rootk1:plus:0.29010865;28:rootb1:plus:0.26966881;31:rootk2:plus:0.26140523;22:rho_z:plus:0.26119665;21:rho_i:plus:0.25833866;48:LEV:minus:0.18633084;50:lamb_cbl:minus:0.17378902;53:trend:minus:0.15934421;0:sig_c:minus:0.15074245`.
- `appendix_i_endogenous_qe_source_seed` `published_swapped_roots_sigl_0.075`: finite cloud `111/111`, improve rate `0.44144144144144143`, best gain `2.440530264077779`, top `43:sig_cbl:plus:2.4405303;25:rho_u:plus:0.45942402;28:rootb1:plus:0.30448618;31:rootk2:plus:0.29010865;29:rootb2:plus:0.26966881;30:rootk1:plus:0.26140523;22:rho_z:plus:0.26119665;21:rho_i:plus:0.25833866;48:LEV:minus:0.18633084;50:lamb_cbl:minus:0.17378902;53:trend:minus:0.15934421;0:sig_c:minus:0.15074245`.
- `appendix_i_endogenous_qe_source_seed` `published_ordered_high_low_sigl_0.075`: finite cloud `111/111`, improve rate `0.44144144144144143`, best gain `2.440530264077779`, top `43:sig_cbl:plus:2.4405303;25:rho_u:plus:0.45942402;28:rootb1:plus:0.30448618;30:rootk1:plus:0.29010865;29:rootb2:plus:0.26966881;31:rootk2:plus:0.26140523;22:rho_z:plus:0.26119665;21:rho_i:plus:0.25833866;48:LEV:minus:0.18633084;50:lamb_cbl:minus:0.17378902;53:trend:minus:0.15934421;0:sig_c:minus:0.15074245`.
- `appendix_i_endogenous_qe_source_seed` `published_named_roots_sigl_0.1`: finite cloud `112/112`, improve rate `0.4375`, best gain `2.44051599080899`, top `43:sig_cbl:plus:2.440516;25:rho_u:plus:0.4715381;29:rootb2:plus:0.30469293;30:rootk1:plus:0.29041586;28:rootb1:plus:0.26987498;22:rho_z:plus:0.26245896;31:rootk2:plus:0.26170691;21:rho_i:plus:0.25877448;48:LEV:minus:0.19221145;50:lamb_cbl:minus:0.17376427;53:trend:minus:0.15352382;0:sig_c:minus:0.15268316`.
- `appendix_i_endogenous_qe_source_seed` `published_swapped_roots_sigl_0.1`: finite cloud `112/112`, improve rate `0.4375`, best gain `2.44051599080899`, top `43:sig_cbl:plus:2.440516;25:rho_u:plus:0.4715381;28:rootb1:plus:0.30469293;31:rootk2:plus:0.29041586;29:rootb2:plus:0.26987498;22:rho_z:plus:0.26245896;30:rootk1:plus:0.26170691;21:rho_i:plus:0.25877448;48:LEV:minus:0.19221145;50:lamb_cbl:minus:0.17376427;53:trend:minus:0.15352382;0:sig_c:minus:0.15268316`.

## Artifacts

- Variant screen: `run/d353_projection_variant_screen.tsv`
- Cloud summary: `run/d353_projection_cloud_summary.tsv`
- Cloud rows: `run/d353_projection_cloud.tsv`
- Route matrix: `run/d353_route_matrix.tsv`
- JSON result: `run/d353_appendix_ik_source_anchor_projection_result.json`

## Nonclaims

- No Appendix I/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error proof, or committee
  submission readiness is certified.
