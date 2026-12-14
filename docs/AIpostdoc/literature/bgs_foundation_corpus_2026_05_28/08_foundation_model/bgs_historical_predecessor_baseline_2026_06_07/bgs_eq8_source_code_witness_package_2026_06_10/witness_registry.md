# EQ8 Witness Registry

Date: 2026-06-10

Artifact class:

```text
eq8_source_code_witness_registry
```

## Witness Rows

| witness_id | source path | witness class | EQ8 content | branch implication | status |
| --- | --- | --- | --- | --- | --- |
| `EQ8W-BGS-C59` | `../node_derivations_2026_06_09/BGS-NODE-EQ8-CAPITAL-LAW/source_anchor_card.md`; `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/source_anchor_table.md` | BGS source witness | BGS capital accumulation includes the investment-shock factor | supports `EQ8-A_BGS_SOURCE_YAML_FACTOR` | active source witness |
| `EQ8W-BGS-YAML-L45` | same source anchor card and anchor table, citing `03_code_and_replication_sources/bgs_rnk_exo.yaml:45` | local YAML/code witness | sticky-price capital-law row includes `(1+betabar*gamma)` factor | supports `EQ8-A_BGS_SOURCE_YAML_FACTOR` | active BGS YAML witness |
| `EQ8W-BGS-YAML-L104` | same source anchor card and anchor table, citing `03_code_and_replication_sources/bgs_rnk_exo.yaml:104` | local YAML/code witness | flex-price capital-law row includes `(1+betabar*gamma)` factor | supports `EQ8-A_BGS_SOURCE_YAML_FACTOR` | active BGS YAML witness |
| `EQ8W-SW-HDR` | `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/source_anchor_table.md`; `../sw2007_mod_study_copy/sw2007_mod_to_bgs_macro_alignment.md` | SW/Pfeifer code-header witness | header says SW code omits `(1+cbetabar*cgamma)` relative to paper expression | supports retaining `EQ8-B_SW_PFEIFER_NO_FACTOR` as executable comparator | active comparator witness |
| `EQ8W-SW-CODE-STICKY` | same anchor table/alignment, SW `.mod` lines 312-313 as cited | SW/Pfeifer code witness | sticky capital law uses no-factor coefficient | supports `EQ8-B_SW_PFEIFER_NO_FACTOR` | active comparator witness, not BGS readiness |
| `EQ8W-SW-CODE-FLEX` | same anchor table/alignment, SW `.mod` lines 250-251 as cited | SW/Pfeifer code witness | flex capital law uses no-factor coefficient | supports `EQ8-B_SW_PFEIFER_NO_FACTOR` | active comparator witness, not BGS readiness |
| `EQ8W-STATIC-DIAG-001` | `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/diag_001_eq8_capital_law.md` | no-runtime static diagnostic | source-static branch matches BGS C.59/YAML; SW executable branch omits factor | favors `EQ8-A` for BGS source-static planning while retaining `EQ8-B` | diagnostic witness only |
| `EQ8W-STATIC-SUMMARY` | `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/static_residual_result_summary.md` | diagnostic summary witness | static pass favors EQ8 source-static branch and retains SW/Pfeifer comparator | branch prioritization only | diagnostic witness only |
| `EQ8W-SG300-SOURCE-MAP` | `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/REAL_SG300_087_c58_c59_shock_source_map.md` | historical real-side witness | YAML C.58/C.59 jointly place the investment shock; C.59 target coefficient recorded | supports local target-coefficient visibility | historical no-run witness |
| `EQ8W-SG300-ALGEBRA` | `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/REAL_SG300_088_c58_c59_shock_coefficient_algebra.md` | historical algebra witness | C.59 shock coefficient algebraically pinned down by YAML definitions | supports target-coefficient traceability, not primitive proof | historical no-run witness |
| `EQ8W-SG300-BADGE` | `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/REAL_SG300_244_real_side_mod_badge_boundary_v2.md` | historical boundary witness | real-side component evidence improves documentation but implementation-ready `.mod` remains blocked | preserves non-promotion boundary | governance witness |
| `EQ8W-AMB-LEDGER` | `../bgs_typo_ambiguity_branch_ledger_2026_06_09.md` | ambiguity ledger witness | records source-favored branch with SW/Pfeifer code warning retained | preserves branch flag and comparator | governance witness |

## Witness Classification

| class | authority | limit |
| --- | --- | --- |
| BGS source/YAML witness | strongest local evidence for BGS target coefficient | does not prove runtime correctness |
| SW/Pfeifer code witness | strong executable-comparator evidence for SW macro backbone | not BGS executable readiness or proof that BGS should omit the factor |
| no-runtime static diagnostic | explains coefficient branch difference symbolically | not numerical simulation or determinacy evidence |
| historical real-side witness | preserves prior coefficient/source/badge context | not current implementation promotion |

## Registry Verdict

```text
LOCAL_WITNESSES_FAVOR_EQ8_BGS_SOURCE_YAML_FACTOR_FOR_SOURCE_STATIC_PLANNING
SW_PFEIFER_NO_FACTOR_BRANCH_RETAINED_AS_EXECUTABLE_COMPARATOR
NO_EQ8_EXECUTABLE_CERTIFICATION
NO_CORRECTED_MODEL_CERTIFIED
```
