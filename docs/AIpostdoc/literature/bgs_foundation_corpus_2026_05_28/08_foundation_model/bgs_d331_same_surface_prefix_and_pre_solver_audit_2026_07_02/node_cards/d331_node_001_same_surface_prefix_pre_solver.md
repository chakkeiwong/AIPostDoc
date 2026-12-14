# D331 Node 001: Same-Surface Prefix/Pre-Solver

Verdict: `D331_OCCBIN_PATH_BLOCKER_AT_FIRST_PERIOD`, posthoc corrected.

Correction: D331 did not truly truncate `M_.surprise_shocks`; short-prefix rows still used the full 185-row shock sequence. Valid evidence is same-surface pre-solver parameter matching. D332 is required for true shock-prefix localization.

Evidence: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/run/d331_same_surface_prefix_and_pre_solver_audit_result.json`.
