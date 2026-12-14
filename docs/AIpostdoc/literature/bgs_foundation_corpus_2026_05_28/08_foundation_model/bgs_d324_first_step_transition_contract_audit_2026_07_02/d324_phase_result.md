# D324 Phase Result: First-Step Transition Contract Audit

Verdict: `D324_FIRST_STEP_TRANSITION_CONTRACT_BLOCKED`

D324 did not find any tested level/deviation, timing, linear/nonlinear, or filter-sigma shock-unit transform that aligns the pydsge and Dynare first step. The exact-OBC frontier remains blocked at the first-step transition-contract layer.

Best candidate: `pyd_shock_divide_filter_sigma` on branch `dynare_nonzero_lag_aware`; observable max abs residual `1.6333425647733049`; raw max abs residual `209.54065939501834`.

Transform residual matrix: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d324_first_step_transition_contract_audit_2026_07_02/run/d324_first_step_transform_residual_matrix.tsv`.
Hypothesis status: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d324_first_step_transition_contract_audit_2026_07_02/run/d324_hypothesis_status.tsv`.
State contract: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d324_first_step_transition_contract_audit_2026_07_02/run/d324_state_contract.tsv`.
Shock contract: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d324_first_step_transition_contract_audit_2026_07_02/run/d324_shock_contract.tsv`.

Nonclaims: no final BGS replication, no paper-error claim, no exact OBC validation, no structural QE/CBL effect-size validation, and no posterior/convergence claim.
