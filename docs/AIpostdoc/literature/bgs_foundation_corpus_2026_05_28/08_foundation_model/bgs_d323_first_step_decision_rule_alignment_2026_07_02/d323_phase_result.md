# D323 Phase Result: First-Step Decision-Rule Alignment

Verdict: `D323_FIRST_STEP_CROSS_ENGINE_OBJECT_MISMATCH`

D323 shows Dynare is internally consistent with its first-step decision-rule reconstruction after adding `oo_.dr.ys`/observable constants, but pydsge and Dynare disagree materially already at the first step. The remaining comparator blocker is therefore a same-object/state-shock-unit/timing mismatch, not a long-horizon accumulation artifact.

Dynare internal reconstruction: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d323_first_step_decision_rule_alignment_2026_07_02/run/d323_dynare_internal_first_step_reconstruction.tsv`.
Raw first-step comparison: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d323_first_step_decision_rule_alignment_2026_07_02/run/d323_pydsge_dynare_first_step_raw_comparison.tsv`.
Observable first-step comparison: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d323_first_step_decision_rule_alignment_2026_07_02/run/d323_pydsge_dynare_first_step_observable_comparison.tsv`.

Nonclaims: no final BGS replication, no paper-error claim, no structural QE/CBL effect-size validation, and no posterior/convergence claim.
