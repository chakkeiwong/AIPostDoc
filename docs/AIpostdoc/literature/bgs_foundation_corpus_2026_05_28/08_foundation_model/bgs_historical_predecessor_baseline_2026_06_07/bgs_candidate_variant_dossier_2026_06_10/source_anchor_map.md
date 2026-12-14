# Source Anchor Map

Date: 2026-06-10

## Core Planning Anchors

| anchor_id | local artifact | dossier use |
| --- | --- | --- |
| `ROW-PLAN-V1` | `../bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md` | `NRP-*` row backbone and branch exposure gate |
| `PROTOCOL-R2` | `../bgs_no_run_candidate_authoring_protocol_2026_06_10.md`; `../bgs_no_run_candidate_authoring_protocol_close_record_2026_06_10.md` | candidate ID scheme, branch quarantine, and planning-only review boundary |
| `VAR-MATRIX` | `../bgs_candidate_variant_matrix_2026_06_10.md` | names `VAR-BASE-C`, `VAR-L64A`, and `VAR-L64B` as first dossier worlds |
| `QUARANTINE` | `../bgs_branch_quarantine_rules_2026_06_10.md` | branch-collapse rejection rules |
| `SPINE-V1` | `../bgs_candidate_model_spine_v1_branch_preserving_2026_06_10.md` | no-run branch-preserving model-spine context |

## Node Anchors

| node | local source-anchor artifact | source locations / row witnesses used |
| --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | `../node_derivations_2026_06_09/BGS-NODE-L64-C75-SIGN/source_anchor_card.md` | BGS C.24, C.34, C.37, C.75; YAML line 64; page-layout reinspection |
| `BGS-NODE-L68-C77-ASSET-BASE` | `../node_derivations_2026_06_09/BGS-NODE-L68-C77-ASSET-BASE/source_anchor_card.md` | BGS C.25, C.77; YAML line 68; market clearing rows 76-77 |
| `BGS-NODE-EQ8-CAPITAL-LAW` | `../node_derivations_2026_06_09/BGS-NODE-EQ8-CAPITAL-LAW/source_anchor_card.md` | BGS C.59; BGS YAML lines 45 and 104; SW/Pfeifer study-copy warning |

## Guard Anchors

| guard | local artifact | dossier use |
| --- | --- | --- |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | `../node_derivations_2026_06_09/demoted_blocks/CBL_EXECUTABLE_CONVENTION_FLAG_derivation.tex`; `../liquidity_cbl_scaling_source_static_note.md` | keep liquidity as source-static/executable convention flag |
| `OBC_ZLB_NO_RUN_GUARD` | `../bgs_annotation_to_node_crosswalk_2026_06_09.md`; `../bgs_typo_ambiguity_branch_ledger_2026_06_09.md` | keep constrained-rate/OBC as method-runtime guard |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | `../bgs_annotation_to_node_crosswalk_2026_06_09.md`; `../bgs_typo_ambiguity_branch_ledger_2026_06_09.md` | keep QE/observables as measurement layer |

## Source-Anchor Non-Claims

```text
SOURCE_ANCHORS_ARE_NOT_MODEL_CERTIFICATION
YAML_WITNESSES_ARE_NOT_SOURCE_ORACLES
PDF_LAYOUT_EVIDENCE_DOES_NOT_CERTIFY_C75_SIGN
PFEIFER_SW_CODE_IS_A_COMPARATOR_NOT_A_BGS_ORACLE
```
