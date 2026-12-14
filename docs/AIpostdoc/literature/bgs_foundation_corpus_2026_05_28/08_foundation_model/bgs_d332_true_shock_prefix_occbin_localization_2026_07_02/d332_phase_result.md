# D332 Phase Result: True Shock-Prefix OccBin Localization

Verdict: `D332_TRUE_PREFIX_LOCALIZED_OCCBIN_PATH_BLOCKER`

D332 proves a true shock-prefix boundary: after repairing the one-period
`.mat` inspection bug, both zero-init and lag-aware same-surface Dynare/OccBin
branches pass horizons 1, 2, 4, 8, 16, 32, 64, and 96, and fail at horizons
128 and 185 with `PERIODIC_SOLUTION_NO_CONVERGENCE`.

Correction note: the original h=1 failures were local inspection errors caused
by one-period arrays loading as one-dimensional arrays. They are not Dynare
runtime failures.

Shock-retention audit: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d332_true_shock_prefix_occbin_localization_2026_07_02/run/d332_shock_retention_audit.tsv`.
Prefix ladder: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d332_true_shock_prefix_occbin_localization_2026_07_02/run/d332_prefix_ladder_summary.tsv`.
Prefix boundary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d332_true_shock_prefix_occbin_localization_2026_07_02/run/d332_prefix_boundary_summary.tsv`.
Classification: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d332_true_shock_prefix_occbin_localization_2026_07_02/run/d332_classification.tsv`.

Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no posterior/convergence claim, and no structural QE/CBL effect-size validation.
