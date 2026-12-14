# D322 Phase Result: Observable Transform Alignment

Verdict: `D322_OBSERVABLE_TRANSFORM_ALIGNMENT_MATERIAL_MISMATCH`

D322 used pydsge's observable transform, but the transformed observable paths still do not match D319 Dynare/OccBin paths closely enough. The comparator blocker remains, now focused on source-object, shock-unit, or solver-timing alignment rather than the raw-state coordinate mistake alone.

Observable comparison: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d322_observable_transform_alignment_2026_07_02/run/d322_observable_path_comparison.tsv`.
Raw offset diagnostics: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d322_observable_transform_alignment_2026_07_02/run/d322_raw_variable_offset_diagnostics.tsv`.
Simulation summary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d322_observable_transform_alignment_2026_07_02/run/d322_simulation_and_observable_summary.tsv`.

Nonclaims: no final BGS replication, no paper-error claim, no structural QE/CBL effect-size validation, no proof of general pydsge-Dynare OBC equivalence, and no posterior/convergence claim.
