# D84 Node: H3_full_bank_dynamics_zero

Status: preflight_pass

Interpretation: set lamb_cbl=0 and NU_CBL=0, and remove lagged CBL bank net-worth cashflow

Source-backed delta:

- `lamb_cbl = 0`
- `NU_CBL = 0`
- lagged CBL net-worth cashflow removed: `True`

Evidence boundary:

- This is package-local code generated from D75-D/D76/D77.
- Source YAML/data/model files are not edited.
- Passing this node can only promote a code/mechanics frontier, not final BGS truth.

Generated artifacts:

- mode `.mod`: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24/local_inputs/d84h3zfullm.mod`
- replay `.mod`: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24/local_inputs/d84h3zfullr.mod`
- MH `.mod`: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d84_process_safe_paper_zero_cbl_repair_2026_06_24/local_inputs/d84h3zfullmh.mod`
