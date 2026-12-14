# D355 Phase Result: Appendix K Gap Default-Argument Repair

Date: 2026-07-02

Verdict: `D355_APPENDIX_K_GAP_DEFAULT_REPAIR_ACCEPTED`

D355 explicitly repairs the Python default-argument problem in D354. The active
Appendix K root-gap guard is `0.003` and the old
`rootb1_rootb2_gap_below_0.01` string is present in the D355 variant screen:
`False`.

## Route Matrix

| seed | route | status | evidence | next action |
| --- | --- | --- | --- | --- |
| appendix_k_extended_1983q1_2019q4 | source_anchor_projection_partial_but_still_blocked | partial_blocked | best_candidate=published_named_roots_sigl_0.25 finite_cloud=106/106 improve_rate=0.49056603773584906 best_gain=2.473511592056866 top=41:sig_cbl:plus:2.4735116;19:rho_i:plus:2.3497191;23:rho_u:plus:1.4697251;20:rho_z:plus:0.48274726;0:sig_c:minus:0.48160028;1:sig_l:minus:0.46917513;36:sig_i:plus:0.45704508;39:sig_u:plus:0.38798422;8:zeta_p:plus:0.30907724;9:zeta_w:plus:0.29549108;46:LEV:minus:0.29510321;49:mean_term_spread:plus:0.29492107 | preserve blocker unless a narrower source-backed repair is planned |

## Cloud Diagnostics

- `published_named_roots_sigl_0.1`: finite cloud `106/106`, improve rate `0.5`, best gain `2.4735663245605792`, top `41:sig_cbl:plus:2.4735663;19:rho_i:plus:2.3190447;23:rho_u:plus:1.2449917;0:sig_c:minus:0.47950827;20:rho_z:plus:0.45632639;36:sig_i:plus:0.44758782;39:sig_u:plus:0.37831297;8:zeta_p:plus:0.34150618;49:mean_term_spread:plus:0.33030472;7:alpha:minus:0.28396592;9:zeta_w:plus:0.27839274;18:rho_g:plus:0.25833318`.
- `published_swapped_roots_sigl_0.1`: finite cloud `106/106`, improve rate `0.5`, best gain `2.4735663245605792`, top `41:sig_cbl:plus:2.4735663;19:rho_i:plus:2.3190447;23:rho_u:plus:1.2449917;0:sig_c:minus:0.47950827;20:rho_z:plus:0.45632639;36:sig_i:plus:0.44758782;39:sig_u:plus:0.37831297;8:zeta_p:plus:0.34150618;49:mean_term_spread:plus:0.33030472;7:alpha:minus:0.28396592;9:zeta_w:plus:0.27839274;18:rho_g:plus:0.25833318`.
- `published_named_roots_sigl_0.088416`: finite cloud `105/105`, improve rate `0.5047619047619047`, best gain `2.4735705507853254`, top `41:sig_cbl:plus:2.4735706;19:rho_i:plus:2.3168063;23:rho_u:plus:1.2273291;0:sig_c:minus:0.47728301;20:rho_z:plus:0.45429436;36:sig_i:plus:0.44667729;39:sig_u:plus:0.37778864;8:zeta_p:plus:0.34435983;49:mean_term_spread:plus:0.33384962;7:alpha:minus:0.28590835;9:zeta_w:plus:0.27732857;18:rho_g:plus:0.25765042`.
- `published_swapped_roots_sigl_0.088416`: finite cloud `105/105`, improve rate `0.5047619047619047`, best gain `2.4735705507853254`, top `41:sig_cbl:plus:2.4735706;19:rho_i:plus:2.3168063;23:rho_u:plus:1.2273291;0:sig_c:minus:0.47728301;20:rho_z:plus:0.45429436;36:sig_i:plus:0.44667729;39:sig_u:plus:0.37778864;8:zeta_p:plus:0.34435983;49:mean_term_spread:plus:0.33384962;7:alpha:minus:0.28590835;9:zeta_w:plus:0.27732857;18:rho_g:plus:0.25765042`.
- `published_named_roots_sigl_0.25`: finite cloud `106/106`, improve rate `0.49056603773584906`, best gain `2.473511592056866`, top `41:sig_cbl:plus:2.4735116;19:rho_i:plus:2.3497191;23:rho_u:plus:1.4697251;20:rho_z:plus:0.48274726;0:sig_c:minus:0.48160028;1:sig_l:minus:0.46917513;36:sig_i:plus:0.45704508;39:sig_u:plus:0.38798422;8:zeta_p:plus:0.30907724;9:zeta_w:plus:0.29549108;46:LEV:minus:0.29510321;49:mean_term_spread:plus:0.29492107`.

## Artifacts

- Variant screen: `run/d355_k_projection_variant_screen.tsv`
- Cloud summary: `run/d355_k_projection_cloud_summary.tsv`
- Cloud rows: `run/d355_k_projection_cloud.tsv`
- Route matrix: `run/d355_k_route_matrix.tsv`
- JSON result: `run/d355_appendix_k_gap_default_argument_repair_result.json`

## Nonclaims

- No Appendix K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, paper-error proof, or committee
  submission readiness is certified.
