# D199 Phase Result: Independent Counterfactual Quantity Regeneration

Verdict: `D199_INDEPENDENT_QUANTITY_PIPELINE_MECHANICALLY_RUNS_BUT_OBC_FLAGS_VETO_STRUCTURAL_EFFECT_CLAIM`

D199 produced a fresh D151/D152-based author-headline-style quantity table without using the stored public author result dictionary. This narrows the independent-regeneration blocker from 'no pipeline' to 'mechanical pipeline exists for a bounded sample'. However, official-mask simulations still carry OBC transition flags, so D199 does not validate the headline QE/CBL effects as exact structural OBC counterfactuals.

Evidence:
- Quantity summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_independent_quantity_summary.tsv`.
- Draw-level headline summaries: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_independent_draw_level_headlines.tsv`.
- OBC flag veto ledger: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_obc_flag_veto_ledger.tsv`.
- D140 comparison table: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_d140_comparison.tsv`.

Nonclaims:
- no committee readiness
- no final structural counterfactual replication
- no paper-error claim
- no posterior convergence or economic-moment claim
- no full active-CBL/full-54 BGS truth
- no source YAML/data/model edits

Next nodes:
- continue exact OBC/timing comparator work for the flagged official-mask paths
- expand independent quantity regeneration only after the flag veto is resolved or an accepted approximation defense is written
- integrate D199 as mechanical regeneration evidence with clear structural nonclaims
