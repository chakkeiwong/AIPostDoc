# D85 Node: d85h2exact

Candidate: `H2_total_incentive_zero`

Purpose: rerun D84 H2 replay under D85 process ledger

Replay-save hypothesis:

- source style: `d84_exact`
- `cova_compute=1`
- `lik_init=1`
- marker/manual saves enabled: `False`

CBL boundary:

- lamb_cbl=0 and NU_CBL=0, retaining lagged CBL bank net-worth cashflow
- Source YAML/data/model files are not edited.
- This node can only certify replay artifact mechanics, not posterior validity or final BGS truth.

Generated artifacts:

- `.mod`: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/local_inputs/d85h2exact.mod`
- mode file: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/local_inputs/d85h2exact_mode.mat`
- data file: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d85_replay_results_mat_save_exit_minus11_repair_2026_06_24/local_inputs/BGS_est_data_d85h2.csv`
