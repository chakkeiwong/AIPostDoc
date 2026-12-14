# D346 Phase Result: Appendix I/K Root-Repaired Continuation

Date: 2026-07-02

Verdict: `D346_ROOT_REPAIRED_CONTINUATION_PARTIAL`

D346 continued bounded deterministic mode search from D345 root-repaired warm
starts. It did not edit source YAML/data/model files and did not run covariance
construction, MCMC, posterior sampling, counterfactuals, or Appendix I/K
replication commands.

## Route Matrix

| seed | restart | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | yaml_calibration | root_repaired_continuation_partial_warning | gain_vs_base=518.645391042654 gain_vs_d341=4297.608846821209 accepted=160 evals=1393 final_finite=112/112 improve_rate=0.48214285714285715 best_gain=5.63824975750822 top_families=rho_i=persistence_or_nominal_shape;sig_cbl=shock_or_preference_scale;rho_cbl=persistence_or_nominal_shape;sig_u=shock_or_preference_scale;rho_u=persistence_or_nominal_shape;sig_l=shock_or_preference_scale;sig_i=shock_or_preference_scale;sig_w=shock_or_preference_scale;zeta_w=persistence_or_nominal_shape;h=other_structural;rootk1=duplicated_qe_ar_roots;sig_g=shock_or_preference_scale | candidate improved but remains pre-sampler | bounded deterministic continuation only; not posterior/covariance/MCMC/Appendix replication | classify remaining top families and continue bounded mode search or preserve blocker |
| appendix_k_extended_1983q1_2019q4 | hybrid_mid_high | root_repaired_continuation_partial_warning | gain_vs_base=814.5162300994662 gain_vs_d341=4152.80081419805 accepted=160 evals=1349 final_finite=108/108 improve_rate=0.5 best_gain=9.396582823344943 top_families=rho_i=persistence_or_nominal_shape;sig_l=shock_or_preference_scale;rho_u=persistence_or_nominal_shape;sig_cbl=shock_or_preference_scale;sig_i=shock_or_preference_scale;sig_u=shock_or_preference_scale;zeta_w=persistence_or_nominal_shape;rho_cbl=persistence_or_nominal_shape;sig_z=shock_or_preference_scale;h=other_structural;rootk1=duplicated_qe_ar_roots;rootb1=duplicated_qe_ar_roots | candidate improved but remains pre-sampler | bounded deterministic continuation only; not posterior/covariance/MCMC/Appendix replication | classify remaining top families and continue bounded mode search or preserve blocker |

## Artifacts

- Summary: `run/d346_root_repaired_continuation_summary.tsv`
- Trace: `run/d346_root_repaired_continuation_trace.tsv`
- Round summary: `run/d346_root_repaired_continuation_round_summary.tsv`
- Final cloud: `run/d346_root_repaired_final_cloud.tsv`
- Route matrix: `run/d346_root_repaired_route_matrix.tsv`

## Nonclaims

- No Appendix I/K posterior mode, covariance, or sampler readiness is
  certified.
- No Appendix I/K table/figure replication is certified.
- No source YAML edit or published-paper error claim is made.
