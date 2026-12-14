# Source Anchor Card: BGS-NODE-EQ8-CAPITAL-LAW

Date: 2026-06-09

## Node Question

Should the capital-law investment-shock coefficient include the BGS/SW source factor, or follow the
Pfeifer SW executable witness that omits it?

## Anchors

| anchor_id | local source | inspected content | branch role |
| --- | --- | --- | --- |
| `BGS-C59` | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3055-3060` | BGS capital-accumulation source row | favors BGS source factor |
| `BGS-YAML-L45` | `03_code_and_replication_sources/bgs_rnk_exo.yaml:45` | sticky-price capital-law row includes the factor | BGS YAML witness |
| `BGS-YAML-L104` | same file, `104` | flex-price capital-law row includes the factor | BGS YAML witness |
| `SW-STUDY-COPY` | `sw2007_mod_study_copy/sw2007_mod_to_bgs_macro_alignment.md` | SW/Pfeifer code warning and executable comparator | keeps code comparator alive |
| `STATIC-DIAG-001` | `bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/diag_001_eq8_capital_law.md` | source-static residual calculation | prior local diagnostic |

## Branch Verdict

```text
NODE_DERIVATION_STATUS: SOURCE_FAVORED_WITH_SW_EXECUTABLE_COMPARATOR_RETAINED
LEADING_BRANCH: BGS_SOURCE_AND_BGS_YAML_FACTOR
RETAINED_COMPARATOR: SW_PFEIFER_EXECUTABLE_WITNESS_NO_FACTOR
CURRENT_PRIORITY: DORMANT_MACRO_BACKBONE_BRANCH
```

## Misuse Guard

This card cannot be used to claim the full BGS macro block is correct. It only records the narrow
capital-law coefficient branch and preserves the SW executable warning.
