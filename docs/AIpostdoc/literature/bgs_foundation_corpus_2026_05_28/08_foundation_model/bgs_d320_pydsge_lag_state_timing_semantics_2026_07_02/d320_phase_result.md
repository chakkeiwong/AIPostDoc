# D320 Phase Result: pydsge Lag-State Timing Semantics

Verdict: `D320_PYDSGE_LAG_STATE_SEMANTICS_DEEPER_HARNESS_REQUIRED`

D320 classifies the six unresolved D319 `_lag` states as pydsge-generated state-space memory for variables that appear with both leads and lags. They live in `svv` and the transition input slice, so a one-vector Dynare `endo_init` injection is not an accepted same-object mapping. The exact-OBC gate remains blocked pending a deeper state-space/history matching harness.

State semantics: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d320_pydsge_lag_state_timing_semantics_2026_07_02/run/d320_pydsge_state_semantics.tsv`.
Parent equations: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d320_pydsge_lag_state_timing_semantics_2026_07_02/run/d320_lag_parent_equation_sources.tsv`.
OccBin source semantics: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d320_pydsge_lag_state_timing_semantics_2026_07_02/run/d320_occbin_state_init_semantics.tsv`.
One-step transition probe: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d320_pydsge_lag_state_timing_semantics_2026_07_02/run/d320_one_step_transition_probe.tsv`.

Nonclaims: no final BGS replication, no paper-error claim, no structural QE/CBL effect-size validation, no proof of pydsge-Dynare exact OBC equivalence, and no posterior/convergence claim.
