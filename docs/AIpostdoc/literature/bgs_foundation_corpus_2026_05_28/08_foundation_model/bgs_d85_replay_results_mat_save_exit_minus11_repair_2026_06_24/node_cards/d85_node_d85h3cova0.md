# D85 Node: d85h3cova0

Candidate: `H3_full_bank_dynamics_zero`

Purpose: test whether cova/Laplace finalization triggers the crash

Replay-save hypothesis:

- source style: `d76_rebuild`
- `cova_compute=0`
- `lik_init=1`
- marker/manual saves enabled: `False`

CBL boundary:

- lamb_cbl=0 and NU_CBL=0, removing lagged CBL bank net-worth cashflow
- Source YAML/data/model files are not edited.
- This node can only certify replay artifact mechanics, not posterior validity or final BGS truth.

Generated artifacts:

- `.mod`: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/local_inputs/d85h3cova0.mod`
- mode file: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/local_inputs/d85h3cova0_mode.mat`
- data file: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/local_inputs/BGS_est_data_d85h3.csv`
