# Committee Code-Surface And Artifact Map

Decision: `limited_b16_code_surface_real_but_not_final_bgs_model`

The current code endpoint is a limited B16 package-local surface. It is real code evidence, not merely a prose reconstruction. It includes a pydsge YAML/data/mode surface, a package-local Dynare replay, mapping and objective-accounting tables, and a refreshed report.

The strongest cross-software statement is the D139A same-surface likelihood bridge: pydsge and Dynare agree on the B16 raw/mode likelihood to about 0.0535 log units after prior accounting. This supports internal code consistency on that declared surface.

The current code endpoint is not the final BGS model. It does not certify active-liquidity repair, full-54/full-section truth, posterior convergence, exact structural counterfactual validation, publication-grade synthetic recovery, or a paper-error claim.

Artifact map:

| role | path | exists | supports | nonclaim |
| --- | --- | --- | --- | --- |
| same-surface mapping table | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/same_surface_mapping_table.tsv` | True | maps pydsge-Dynare surface and local copies | not source YAML edit |
| pydsge copied YAML | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/bgs_rnk_exo_l68a_d139a_b16_copy.yaml` | True | package-local B16 pydsge surface | not final BGS truth |
| B16 data CSV | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/BGS_est_data_d139a_b16.csv` | True | declared data window for D139A | not posterior validity |
| Dynare mode MAT | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/d139a_b16_dynare_mode.mat` | True | mode input for Dynare replay | not posterior convergence |
| Dynare replay mod | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/d139a_m.mod` | True | runnable package-local Dynare replay | not final model |
| objective accounting | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/objective_accounting.tsv` | True | same-surface likelihood/prior accounting | not transformed posterior target match |
| D134 report PDF | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d134_refreshed_final_b16_report_and_package_validation_2026_06_28/refreshed_final_b16_report_d134.pdf` | True | limited B16 report with limits | not committee-ready final report |
| D202 OBC decision | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d202_committee_obc_approximation_boundary_decision_2026_06_29/committee_obc_approximation_boundary_decision.md` | True | counterfactual approximation boundary | not exact structural effect-size validation |
| D203 synthetic decision | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d203_committee_synthetic_validation_boundary_decision_2026_06_29/committee_synthetic_validation_boundary_decision.md` | True | synthetic validation boundary | not publication-grade synthetic recovery |

Committee wording:

- Say: limited B16 pydsge/Dynare same-surface code bridge exists.
- Say: current code artifacts are package-local and tracked in the evidence corpus.
- Say: final-candidate status remains blocked by active-liquidity/full-54/posterior/counterfactual/synthetic gates.
- Do not say: final BGS code is complete or publication-grade posterior replication is done.
