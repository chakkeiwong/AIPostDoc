# D328 Phase Result: Solution State-Partition Semantics

Verdict: `D328_STATE_PARTITION_NOT_SUFFICIENT_NEXT_SOLUTION_MATRIX_COMPARISON`

D328 finds that pydsge's live state partition is internally reproducible and D325's main driver columns are covered after generated-state equivalence mapping. The remaining mismatch should be pursued by comparing the actual pydsge `PU/MU/omg/lam/precalc_mat` solution matrices with Dynare `ghx/ghu` construction.

Classification: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d328_solution_state_partition_semantics_2026_07_02/run/d328_solution_state_partition_classification.tsv`.
pydsge partition reconstruction: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d328_solution_state_partition_semantics_2026_07_02/run/d328_pydsge_partition_reconstruction.tsv`.
Dynare state vectors: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d328_solution_state_partition_semantics_2026_07_02/run/d328_dynare_state_vector.tsv`.
Transition-input coverage: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d328_solution_state_partition_semantics_2026_07_02/run/d328_transition_input_coverage.tsv`.
D325 top-driver coverage: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d328_solution_state_partition_semantics_2026_07_02/run/d328_d325_top_driver_state_coverage.tsv`.
Solution object summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d328_solution_state_partition_semantics_2026_07_02/run/d328_solution_object_summary.tsv`.

Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no source-code edit, no structural effect-size validation, and no posterior/convergence claim.
