# Committee Code Evidence Index For D240 Limited-B16 Report

Date: 2026-06-30

Verdict: `D241_COMMITTEE_CODE_EVIDENCE_INDEX_BUILT_BLOCKERS_OPEN`

## Purpose

This index is the code-facing companion to the D240 limited-B16 committee
draft. It tells a fresh reader where the current computational evidence lives,
what each artifact supports, and what it explicitly does not support.

The current code surface is not final BGS. It is the restricted limited-B16
surface of record for bounded validation work.

## Claim-Class Map

| claim class | current evidence | allowed claim | forbidden claim |
| --- | --- | --- | --- |
| limited-B16 pydsge/Dynare same-surface likelihood bridge | D139A package-local YAML/data/Dynare replay, mapping table, objective-accounting table | pydsge and Dynare evaluate the same local state-space likelihood on the restricted B16 surface to about `0.0535` log units after prior accounting | final BGS code, posterior convergence, structural counterfactual validation, or synthetic known-truth validation |
| public author-output headline replay | D140 author-code witnesses and stored public result objects | the public author-output path reproduces the headline LSAP quantities from stored author outputs | independent structural validation of the official-mask counterfactual effects |
| exact OBC comparator / approximation boundary | D153-D157 official-mask OBC diagnostics and approximation-lane evidence | official masked paths are finite but remain in an approximation-only lane under current evidence | exact structural OBC validation of the official masks |
| independent regeneration | D199 fresh quantity regeneration and D236 claim ladder | a bounded fresh route can compute headline-style quantities from extracted B16 paths and official masks | committee-grade regeneration or structural effect-size validation while official-mask rows remain flagged |
| independent synthetic/known-truth validation | D238 synthetic-validation certificate | limited B16 has accepted-amplitude DGP evidence, selected-point pydsge/Dynare likelihood parity, and finite generated-data posterior mechanics | publication-grade synthetic known-truth validation |
| submission scope | D239 scope certificate and D240 report | current defensible report target is restricted limited-B16 reconstruction and validation draft | final BGS committee submission |

## Core Artifacts

| artifact_id | role | path | what it proves | nonclaim |
| --- | --- | --- | --- | --- |
| D240_PDF | current reader-facing report | `docs/AIpostdoc/thesis_snapshots/bgs_d240_limited_b16_committee_report_after_scope_certificate_2026_06_30/bgs_limited_b16_committee_report_d240.pdf` | 228-page limited-B16 committee draft exists | not final BGS submission |
| D240_TEX | current report source | `docs/AIpostdoc/thesis_snapshots/bgs_d240_limited_b16_committee_report_after_scope_certificate_2026_06_30/bgs_limited_b16_committee_report_d240.tex` | source for the D240 PDF | not a separate scientific gate |
| D139A_YAML | package-local pydsge surface | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/bgs_rnk_exo_l68a_d139a_b16_copy.yaml` | copied limited-B16 pydsge input surface is preserved | no source YAML edit; not final BGS |
| D139A_DATA | package-local data copy | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/BGS_est_data_d139a_b16.csv` | copied data used for the bridge is preserved | no data-source edit |
| D139A_MOD | package-local Dynare replay | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/d139a_m.mod` | Dynare side of the same-surface bridge is preserved | not an official author Dynare model |
| D139A_MODE | Dynare mode object | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/d139a_b16_dynare_mode.mat` | mode object for the Dynare replay is preserved | not posterior convergence |
| D139A_MAPPING | same-surface mapping table | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/same_surface_mapping_table.tsv` | observable/window/mode identity checks are preserved | not counterfactual validation |
| D139A_OBJECTIVE | objective-accounting table | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/objective_accounting.tsv` | pydsge likelihood `-952.7910998947327`, Dynare implied likelihood `-952.8445861069526`, residual `0.05348621221992289` | not final model selection |
| D140_RESULT | author-output replay result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/counterfactual_preflight_result.json` | public stored-output replay reproduces headline quantities | not independent structural validation |
| D157_RESULT | exact OBC / approximation result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/run/d157_exact_obc_comparator_or_approximation_lane_result.json` | no accepted exact BGS Dynare/OccBin comparator found; official-mask rows remain flagged under stronger horizon | not an accepted approximation standard |
| D199_RESULT | fresh quantity regeneration result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d199_independent_counterfactual_quantity_regeneration_2026_06_29/run/d199_independent_counterfactual_quantity_regeneration_result.json` | bounded fresh regeneration route exists for extracted paths/masks | not structural effect-size validation |
| D236_LADDER | counterfactual claim ladder | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d236_regeneration_effect_size_claim_ladder_2026_06_30/run/d236_counterfactual_claim_ladder.tsv` | stored-output replay, mechanical regeneration, and structural effect-size validation are separated | does not close OBC/effect-size blockers |
| D238_MATRIX | synthetic validation closure matrix | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d238_synthetic_validation_substitute_evidence_certificate_2026_06_30/run/d238_validation_closure_matrix.tsv` | synthetic/known-truth blocker is bounded but not closed | no publication-grade synthetic validation |
| D239_SCOPE | submission-scope certificate | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d239_final_surface_submission_scope_certificate_2026_06_30/d239_phase_result.md` | strongest near-term target is limited-surface-only | no final-BGS scope |

## Fresh-Student Reproduction Route

1. Start with the D240 PDF and the D240 source.
2. For the pydsge/Dynare bridge, inspect D139A YAML/data/MOD/mode files,
   then read `same_surface_mapping_table.tsv` and `objective_accounting.tsv`.
3. For the author headline replay, inspect D140's author-code witnesses,
   stored public outputs, and `counterfactual_preflight_result.json`.
4. For lower-bound regime status, inspect D157 and the D153-D157 readouts.
5. For fresh regeneration and effect-size claims, inspect D199 and D236.
6. For synthetic/known-truth status, inspect D238.
7. For report scope, inspect D239 and D240.

## Current Nonclaims

- No original source YAML/data/model edit.
- No unique corrected BGS model.
- No active-CBL/full-54 repair.
- No final BGS code.
- No exact structural OBC validation of official masks.
- No official QE/CBL structural effect-size validation.
- No committee-grade independent regeneration pipeline.
- No publication-grade synthetic known-truth validation.
- No justified paper-error accusation.

