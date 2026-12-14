# Line-68/C.77 Witness Registry

Date: 2026-06-10

Artifact class:

```text
line68_c77_source_code_witness_registry
```

## Witness Rows

| witness_id | source path | witness class | line-68/C.77 content | branch implication | status |
| --- | --- | --- | --- | --- | --- |
| `L68W-BGS-C25` | `../node_derivations_2026_06_09/BGS-NODE-L68-C77-ASSET-BASE/source_anchor_card.md`; `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/source_anchor_table.md` | BGS source witness | new bankers start from prior banking-sector asset holdings | supports `L68-A_BANK_HELD_KB_BB` | active source witness |
| `L68W-BGS-C77` | same source anchor card and anchor table | BGS source witness | C.77 uses `Kb` and `Qb Bb` bank-held asset bases | supports `L68-A_BANK_HELD_KB_BB` | active source witness |
| `L68W-YAML-L66` | source anchor card and anchor table, citing `03_code_and_replication_sources/bgs_rnk_exo.yaml:66` | adjacent YAML timing/domain witness | old-bank net-worth row uses bank-held `kb(-1)` and `bb(-1)` | supports bank-held convention context, not a full correction | active contextual code witness |
| `L68W-YAML-L68` | source anchor card and anchor table, citing `03_code_and_replication_sources/bgs_rnk_exo.yaml:68` | local YAML/code witness | new-bankers row uses total `k(-1)` and `b(-1)` | supports `L68-B_YAML_TOTAL_K_B` | active code witness, not oracle |
| `L68W-YAML-L76-L77` | source anchor card and anchor table, citing `03_code_and_replication_sources/bgs_rnk_exo.yaml:76-77` | market-clearing code witness | total `k,b` are separated from `kh,bh,kb,bb` and QE shocks | shows total and bank-held quantities are not generic aliases | active contextual code witness |
| `L68W-STATIC-DIAG-003` | `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/diag_003_line68_new_banker_holdings.md` | no-runtime static diagnostic | source-static branch uses `kb,bb`; YAML-faithful branch uses `k,b`; difference generally nonzero | favors `L68-A` for source-static planning while retaining `L68-B` | diagnostic witness only |
| `L68W-STATIC-SUMMARY` | `../bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/static_residual_result_summary.md` | diagnostic summary witness | static pass favors line 68 source-static branch and retains YAML-faithful comparator | branch prioritization only | diagnostic witness only |
| `L68W-DIRECT-HOLDINGS` | `../household_direct_holdings_market_clearing_mini_derivation.md` | mechanism/context witness | market clearing separates total, bank-held, household-held, and QE quantities | supports non-alias reading of `k` versus `kb` and `b` versus `bb` | contextual derivation witness |
| `L68W-SG300-C77-MAP` | `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/BANK_SG300_189_c77_source_witness_map_v4.md` | historical witness map | paper/rendered and diagnostic branch use bank-held entry assets; projectlib YAML uses aggregate stocks | preserves two-witness fork without bug claim | historical no-run witness |
| `L68W-AMB-LEDGER` | `../bgs_typo_ambiguity_branch_ledger_2026_06_09.md` | ambiguity ledger witness | records active source-favored comparator-retained status for C.25/C.77 and YAML line 68 | preserves branch flag and blocks YAML edit | governance witness |

## Witness Classification

| class | authority | limit |
| --- | --- | --- |
| BGS source witness | strongest local evidence for paper equation/domain language | does not prove runtime implementation choice |
| YAML/code witness | strong evidence for local implementation row | not a source oracle or bug certificate |
| market-clearing context | shows why total and bank-held symbols are not interchangeable generically | special-case restrictions remain possible |
| no-runtime static diagnostic | explains branch difference symbolically without running pydsge/Dynare | not executable validation |
| historical witness map | preserves prior source/runtime dossier context | not current runtime evidence |

## Registry Verdict

```text
LOCAL_WITNESSES_FAVOR_LINE68_BANK_HELD_BRANCH_FOR_SOURCE_STATIC_PLANNING
YAML_TOTAL_BRANCH_RETAINED_AS_COMPARATOR
NO_YAML_BUG_OR_CORRECTED_MODEL_CERTIFIED
```
