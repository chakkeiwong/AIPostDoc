# D145 Node 001: Financial-Block Nonfinite Transition

Verdict: `D145_B16_EXTRACTED_TRANSITION_FAILURE_LOCALIZED_WITH_NEXT_REPAIR_NODE`

Evidence:
- First nonfinite replay state: `{'sample': 0, 'time_index': 141, 'state_index': 32, 'state_name': 'excess_return_b', 'value': 'nan'}`.
- One-step ablation table: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d145_b16_extracted_transition_financial_block_stability_repair_2026_06_29/run/d145_one_step_ablation.tsv`.
- Source equation witnesses: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d145_b16_extracted_transition_financial_block_stability_repair_2026_06_29/run/d145_source_equation_witness.tsv`.

Interpretation:
The saved D144 path is reproducible: state[139] plus resid[139] stays finite, while state[140] plus resid[140] fails. Zeroing all shocks, and zeroing only the e_u/e_lk/e_cbl episode, makes the one-step transition finite. This localizes the first failure to the large finite shock episode interacting with the already large time-140 financial/flexible-price state, not to a pure state-ordering mismatch.

Nonclaims:
- no independent counterfactual replication
- no counterfactual mask readiness
- no active lamb_cbl repair
- no source YAML/data/model edit
