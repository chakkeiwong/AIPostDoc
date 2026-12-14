# D336 Phase Result: Full-Path OBC Semantic Boundary Audit

Verdict: `D336_FULL_PATH_EXACT_OBC_ROUTE_BLOCKED_PREFIX_ALIGNMENT_ACCEPTED`

D336 keeps the full-path exact-OBC gate blocked. The last standard non-periodic prefix remains usable as numerical-alignment evidence, but the full h185 route is not a promoted pydsge-Dynare match: Dynare's finite h185 path relies on `periodic_solution=true`, differs materially from pydsge, and overlaps the window where stronger pydsge exactness diagnostics find no exact candidate / material violations.

Source semantics: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d336_full_path_obc_semantic_boundary_audit_2026_07_02/run/d336_obc_algorithm_source_semantics.tsv`.
OBC timeline: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d336_full_path_obc_semantic_boundary_audit_2026_07_02/run/d336_obc_boundary_timeline.tsv`.
Periodic-true path comparisons: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d336_full_path_obc_semantic_boundary_audit_2026_07_02/run/d336_periodic_true_path_comparison.tsv`.
Event-window alignment: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d336_full_path_obc_semantic_boundary_audit_2026_07_02/run/d336_event_window_alignment.tsv`.
Gate classification: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d336_full_path_obc_semantic_boundary_audit_2026_07_02/run/d336_gate_classification.tsv`.

Committee report wording: prefix numerical alignment may be cited. Full-path exact OBC validation remains blocked unless a later phase supplies a same-object solver route. `periodic_solution=true` is diagnostic evidence, not final implementation authority.

Nonclaims: no final BGS replication, no exact full-path OBC validation, no acceptance of `periodic_solution=true` as final implementation, no posterior/convergence claim, no structural QE/CBL effect-size validation, and no published-paper error accusation.
