# D347 Phase Result: Appendix I/J/K Family-Directed Continuation

Date: 2026-07-02

Verdict: `D347_APPENDIX_IJK_FAMILY_CONTINUATION_PARTIAL`

D347 ran a bounded family-directed deterministic continuation from the current
best Appendix I/J/K candidates. It did not edit source YAML/data/model files
and did not run covariance construction, MCMC, posterior sampling,
counterfactuals, or Appendix replication commands.

## Route Matrix

| seed | restart | status | evidence | committee effect | nonclaim | next action |
| --- | --- | --- | --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | d346_best | root_repaired_continuation_partial_warning | gain_vs_base=705.4589467936441 gain_vs_comparator=705.4589467936441 accepted=384 evals=2289 final_finite=112/112 improve_rate=0.48214285714285715 best_gain=4.264824238404117 family_counts=shock_or_preference_scale:6;persistence_or_nominal_shape:3;other_structural:2;duplicated_qe_ar_roots:1 | candidate improved but remains pre-sampler | bounded deterministic local continuation only; not posterior/covariance/MCMC/Appendix replication | continue only if family ledger shows finite source-backed slope; otherwise preserve blocker |
| appendix_k_extended_1983q1_2019q4 | d346_best | root_repaired_continuation_partial_warning | gain_vs_base=1160.3596348081787 gain_vs_comparator=1160.3596348081787 accepted=384 evals=2221 final_finite=108/108 improve_rate=0.5 best_gain=8.31625377324417 family_counts=duplicated_qe_ar_roots:4;persistence_or_nominal_shape:3;shock_or_preference_scale:3;other_structural:2 | candidate improved but remains pre-sampler | bounded deterministic local continuation only; not posterior/covariance/MCMC/Appendix replication | continue only if family ledger shows finite source-backed slope; otherwise preserve blocker |
| appendix_j_strict_1983q1_2008q2 | d341_best | root_repaired_continuation_partial_warning | gain_vs_base=715.9583361720449 gain_vs_comparator=715.9583361720449 accepted=384 evals=1916 final_finite=90/90 improve_rate=0.4888888888888889 best_gain=5.366459098792575 family_counts=persistence_or_nominal_shape:5;shock_or_preference_scale:4;other_structural:2;financial_or_measurement_level:1 | candidate improved but remains pre-sampler | bounded deterministic local continuation only; not posterior/covariance/MCMC/Appendix replication | continue only if family ledger shows finite source-backed slope; otherwise preserve blocker |
| appendix_j_strict_1983q1_2008q3 | d341_best | root_repaired_continuation_partial_warning | gain_vs_base=555.971218868985 gain_vs_comparator=555.971218868985 accepted=384 evals=1915 final_finite=90/90 improve_rate=0.4777777777777778 best_gain=5.188000623591847 family_counts=persistence_or_nominal_shape:5;shock_or_preference_scale:5;other_structural:2 | candidate improved but remains pre-sampler | bounded deterministic local continuation only; not posterior/covariance/MCMC/Appendix replication | continue only if family ledger shows finite source-backed slope; otherwise preserve blocker |

## Artifacts

- Summary: `run/d347_family_directed_continuation_summary.tsv`
- Trace: `run/d347_family_directed_continuation_trace.tsv`
- Round summary: `run/d347_family_directed_continuation_round_summary.tsv`
- Final cloud: `run/d347_family_directed_final_cloud.tsv`
- Route matrix: `run/d347_family_directed_route_matrix.tsv`

## Nonclaims

- No Appendix I/J/K posterior mode, covariance, or sampler readiness is
  certified.
- No Appendix I/J/K table/figure replication is certified.
- No source YAML edit or published-paper error claim is made.
