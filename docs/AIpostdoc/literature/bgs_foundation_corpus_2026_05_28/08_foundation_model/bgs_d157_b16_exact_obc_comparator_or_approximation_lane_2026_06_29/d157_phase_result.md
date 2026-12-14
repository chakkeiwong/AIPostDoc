# D157 Phase Result: Exact OBC Validation Or Approximation-Only Lane

Verdict: `D157_EXACT_OBC_VALIDATION_BLOCKED_APPROXIMATION_ONLY_REPORT_LANE`

The official BGS-style counterfactual code path is runnable, but the counterfactual effect sizes should be reported only as author-code approximation outputs. They are not validated structural OBC counterfactual effects under the current evidence.

Main evidence:
- Horizon exactness summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_horizon_exactness_summary.tsv`.
- Flag-event tolerance ledger: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_flag_event_tolerance_ledger.tsv`.
- Source-vs-stronger-horizon path deltas: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_source_vs_stronger_horizon_path_delta.tsv`.
- Comparator asset status: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_comparator_asset_status.tsv`.

Nonclaims:
- no claim that the published paper is wrong
- no final committee-ready report
- no final counterfactual effect-size interpretation unless this phase explicitly passed exact validation
- no source YAML/data/model/package edits
