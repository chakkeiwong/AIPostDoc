# D163 Next Event Comparator Contract

The next comparator can now read the full vector payload:

- index: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d163_binding_event_full_vector_export_2026_06_29/run/d163_binding_event_full_vector_index.tsv`
- arrays: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d163_binding_event_full_vector_export_2026_06_29/run/d163_binding_event_full_vectors.npz`

Comparator requirement:

For each `payload_event_id`, evaluate the same family-4 lower-bound binding inequality from the exported `q` vector, `x_bar`, and candidate `(best_l,best_k)` or an independent equivalent representation.

Pass condition for the event-level comparator:

1. It reads all exported events.
2. It reproduces the sign of `recomputed_best_binding_margin_f4` for every event.
3. It explains any difference in timing convention before a full-path Dynare/OccBin counterfactual is attempted.

Nonclaim: a matching event-level sign check still would not by itself validate effect sizes; it would only make the full comparator well-posed.
