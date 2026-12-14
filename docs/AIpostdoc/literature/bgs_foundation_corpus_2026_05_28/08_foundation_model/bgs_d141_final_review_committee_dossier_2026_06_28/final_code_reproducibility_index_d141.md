# Final Code And Reproducibility Index For BGS Dossier

Date: 2026-06-28

This index separates original author/source artifacts from package-local
reconstruction and diagnostic artifacts. It is the code-facing companion to the
D141 review-committee report.

## Claim Classes

| claim class | status | primary evidence |
| --- | --- | --- |
| public author-output headline counterfactual | replicated with limits | D140 author-output run |
| pydsge-Dynare same-surface B16 likelihood bridge | passed with limits | D139A same-surface replay |
| strong-tau B16 posterior-diagnostic endpoint | passed with limits | D136/D137/D138 |
| detailed source/derivation/ambiguity record | documented, not singleton-resolved | baseline atlas, typo ledger, node derivations |
| independent full BGS/full-54/active-CBL Dynare counterfactual | not certified | remaining blocker table |

## Original Or Public Author Artifacts

| role | path | use |
| --- | --- | --- |
| BGS paper text extract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/bgs_qe_primary_pdftotext.txt` | source anchors for headline claims and paper wording |
| public author counterfactual script | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/author_code_witnesses/counterfactuals.py` | computational specification for D140 |
| public author model metadata | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/output/bgs_final0_meta.npz` | loaded by `DSGE.load(..., force_parse=False)` |
| public author stored result dictionary | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/output/bgs_final0_res.npz` | 2000 stored draws, initial states, and residual shocks |
| public author YAML witness | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/author_code_witnesses/bgs_rnk_exo_author_raw.yaml` | source/code witness for equations and conventions |

The large author sampler `bgs_final0_sampler.h5` was not downloaded for D140
because the public counterfactual script uses the stored result dictionary,
not the sampler file, for the tested path.

## Package-Local Code And Runtime Artifacts

| role | path | expected result |
| --- | --- | --- |
| D139A pydsge-Dynare same-surface runner | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/d139a_same_surface_replication_gate.py` | `D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS` |
| D139A result JSON | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/d139a_same_surface_replication_gate_result.json` | likelihood residual `0.05348621221992289` |
| D139A package-local Dynare mode replay | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/d139a_m.mod` | Dynare objective/accounting bridge |
| D139A package-local pydsge YAML copy | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/bgs_rnk_exo_l68a_d139a_b16_copy.yaml` | B16 pydsge input surface |
| D140 author-path preflight runner | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/d140_counterfactual_author_path_preflight.py` | `D140_COUNTERFACTUAL_TARGET_REPRODUCTION_PREFLIGHT_READY` in JSON |
| D140 result JSON | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/counterfactual_preflight_result.json` | inflation `-0.89652922667113`, investment `7.944702638945252`, consumption `-1.1551950065782763` |
| D140 summary table | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/counterfactual_summary_stats.tsv` | all-LSAP state/observable rows |

## Environments And Commands

### D139A

D139A used package-local copies and generated a package-local Dynare replay.
The authoritative run result is preserved in the D139A JSON and tables. Rerun
only under a separate checked runtime plan because the local Dynare environment
and generated files must be preserved.

### D140

The exact full-draw D140 command was:

```bash
timeout 7200 /home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/d140_counterfactual_author_path_preflight.py --sample-cap 0
```

Expected headline rows:

| target | expected value |
| --- | ---: |
| annualized inflation trough | `-0.89652922667113` |
| investment peak | `7.944702638945252` |
| consumption trough | `-1.1551950065782763` |

## Code Modification And Source-Edit Boundary

No original source YAML/data/model file was edited for D139A or D140. The code
used for local diagnostics is package-local:

- copied YAML/data/model inputs live under D139A `local_inputs/`;
- D139A generated package-local Dynare `.mod` files for same-surface replay;
- D140 uses public author outputs copied into the D140 package;
- D140 installs runtime compatibility shims in process for historical pydsge
  import compatibility, not as source modifications.

## Derivation, Typo, And Ambiguity Evidence

| evidence role | path |
| --- | --- |
| baseline/delta atlas | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_source_math_baseline_delta_atlas_2026_06_14/bgs_source_math_baseline_delta_atlas.md` |
| baseline/delta atlas PDF | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_source_math_baseline_delta_atlas_2026_06_14/bgs_source_math_baseline_delta_atlas.pdf` |
| typo/ambiguity branch ledger | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_typo_ambiguity_branch_ledger_2026_06_09.md` |
| per-node derivation package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/node_derivations_2026_06_09/master_node_derivations.pdf` |
| CBL derivation note | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d83_d86_cbl_zero_effect_repair_and_final_audit_2026_06_23/d83_cbl_derivation_note.md` |

## Final Nonclaims

This code index does not claim:

- a source YAML/data/model edit;
- a unique corrected BGS model;
- active `lamb_cbl` repair;
- full Section 5/full-54 truth;
- independent Dynare replication of the author counterfactual;
- that every BGS modeling choice is correct;
- a justified accusation that the published paper is wrong.
