# D165 Phase Result

Verdict: `D165_EVENT_BINDING_AND_NO_EXACT_CANDIDATE_ACCEPTED_WITH_NONBINDING_VECTOR_MISMATCH_NOTE`

D165 reconciled the D164 self-check failure. The full five-family margin-vector equality check remains false, but the mismatch is not decision-relevant for the event-level exact-candidate claim.

Self-check:
- events checked: `74`
- events with any margin-vector mismatch: `2`
- mismatch rows: `3`
- events with active-condition mismatch: `0`
- max active margin error: `0.0`
- max binding margin error: `0.0`
- events with exact candidates: `0`
- accepted narrow event-level claim: `True`

Interpretation:

For all 74 official-mask binding events, the family-4 binding margin and sign agree, the independently scanned best pair agrees, and no exact `(l,k)` candidate exists. The `3` full-vector mismatches occur only in family 1 at `l=0`, where the selector guard does not apply family 1 and the preprocessing leaves that diagnostic entry unfilled.

Artifacts:
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/run/d165_event_level_reconciliation_summary.tsv`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/run/d165_margin_vector_mismatch_rows.tsv`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/run/d165_margin_family_mismatch_summary.tsv`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/run/d165_event_margin_vector_mismatch_reconciliation_selfcheck.json`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/node_cards/d165_node_001_inactive_margin_vector_mismatch.md`

Nonclaims:
- no full-path Dynare/OccBin validation
- no validation of official counterfactual effect sizes
- no final committee-ready report
- no paper-error accusation
