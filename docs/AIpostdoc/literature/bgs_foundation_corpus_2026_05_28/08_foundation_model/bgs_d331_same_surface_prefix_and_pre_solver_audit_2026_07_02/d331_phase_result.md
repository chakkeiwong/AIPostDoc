# D331 Phase Result: Same-Surface Prefix And Pre-Solver Audit

Verdict: `D331_OCCBIN_PATH_BLOCKER_AT_FIRST_PERIOD` (posthoc corrected)

D331's pre-solver parameter audit is valid, but the prefix-ladder conclusion is overstrong. The driver changed `options_.occbin.simul.periods` without truncating `M_.surprise_shocks`, so the alleged short prefixes still carried the full 185-row surprise-shock sequence. Read D331 as `D331_PRE_SOLVER_PARAMETER_SURFACE_MATCHED` plus `D331_PREFIX_LADDER_INVALID_SHOCK_SEQUENCE_NOT_TRUNCATED`. D332 must rerun true shock-row truncation.

Primitive comparison: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/run/d331_pre_solver_primitive_parameter_comparison.tsv`.
Derived comparison: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/run/d331_pre_solver_derived_bank_constant_comparison.tsv`.
Decision-rule availability: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/run/d331_pre_solver_dr_availability.tsv`.
Prefix ladder: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/run/d331_prefix_ladder_summary.tsv`.
Prefix boundary: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/run/d331_prefix_boundary_summary.tsv`.
Classification: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/run/d331_classification.tsv`.
Correction note: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/d331_posthoc_prefix_correction.md`.

Nonclaims: no final BGS replication, no exact OBC validation, no paper-error claim, no posterior/convergence claim, and no structural QE/CBL effect-size validation.
