# Source Anchor Card: BGS-NODE-L68-C77-ASSET-BASE

Date: 2026-06-09

## Node Question

Should BGS line 68/C.77 use bank-held asset bases or total asset bases for new bankers' starting
net worth?

## Anchors

| anchor_id | local source | inspected content | branch role |
| --- | --- | --- | --- |
| `BGS-C25` | `04_text_extracts/bgs_qe_primary_pdftotext.txt:2728-2735` | new bankers start from prior banking-sector asset holdings | favors bank-held branch |
| `BGS-C77` | same file, `3218-3224` | linearized new-bankers equation uses `Kb` and `Qb Bb` | favors bank-held branch |
| `YAML-L68` | `03_code_and_replication_sources/bgs_rnk_exo.yaml:68` | local row uses `k(-1)` and `b(-1)` | total-asset comparator |
| `YAML-MC` | same file, `76-77` | market clearing separates total, bank-held, household-held, and QE quantities | shows why total and bank-held are not aliases |
| `STATIC-DIAG-003` | `bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/diag_003_line68_new_banker_holdings.md` | static residual diagnostic for total-versus-bank branch | prior local diagnostic |

## Branch Verdict

```text
NODE_DERIVATION_STATUS: SOURCE_FAVORED_WITH_YAML_COMPARATOR_RETAINED
LEADING_BRANCH: BANK_HELD_KB_BB
RETAINED_COMPARATOR: YAML_TOTAL_K_B
NO_YAML_EDIT_AUTHORIZED
```

## Misuse Guard

This card cannot be used to claim an executable corrected BGS model. It only records that the
source-static branch using bank-held quantities is better grounded in BGS C.25/C.77 than the local
YAML line-68 total-asset row.
