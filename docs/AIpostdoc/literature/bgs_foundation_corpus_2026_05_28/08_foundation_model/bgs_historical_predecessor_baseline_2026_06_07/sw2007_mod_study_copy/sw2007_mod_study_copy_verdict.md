# SW2007 `.mod` Study Copy Verdict

Date: 2026-06-07

Block ID:

```text
MS00C3B_SW2007_MOD_STUDY_COPY_AND_CODE_ALIGNMENT
```

## Decision Table

| field | verdict |
| --- | --- |
| decision | accept local SW2007 `.mod` study-copy package as the macro-backbone prerequisite for the next BGS foundation step |
| primary criterion status | `PASS`: equation sequence, notation map, BGS macro alignment, and header discrepancy log are present |
| veto diagnostics | `PASS`: no Dynare run, no pydsge run, no BGS candidate generated, no thesis/PDF claim |
| main uncertainty | source-paper coefficient derivations and the SW equation (8) code/paper discrepancy still need source-led algebra before candidate code |
| next justified action | `MS00C3C_GK_BANK_QE_GRAFT_DERIVATION_PLAN`, followed by SW-GK interface contract |
| what is not concluded | no singleton BGS model, no corrected BGS model, no executable BGS `.mod`, no runtime validation, no empirical replication, no thesis progress |

## Gate Checks

| gate item | status | evidence |
| --- | --- | --- |
| stored SW2007 executable witness exists | `PASS` | `Smets_Wouters_2007_45.mod`, SHA-256 recorded in `03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/README.md` |
| SW equation sequence captured | `PASS` | `sw2007_mod_equation_sequence.md` |
| notation and variable hazards captured | `PASS` | `sw2007_mod_variable_notation_map.md` |
| BGS macro alignment captured without YAML promotion | `PASS` | `sw2007_mod_to_bgs_macro_alignment.md` |
| paper/code discrepancy warnings preserved | `PASS` | `sw2007_mod_header_discrepancy_log.md` |
| bank/QE mechanism solved | `FAIL_EXPECTED` | SW2007 has no GK/BGS bank intermediary; next package required |
| runtime validation | `NOT_AUTHORIZED` | Dynare and pydsge remain deferred |

## Main Findings

| finding_id | finding | consequence |
| --- | --- | --- |
| `SW-FIND-001` | Pfeifer's SW2007 `.mod` labels the main sticky-price/wage equations with SW equation numbers and includes the flexible economy needed for the output gap | it is a strong executable macro-backbone study-copy witness |
| `SW-FIND-002` | BGS YAML macro rows map closely to SW equation families for production, utilization, investment, consumption, resource, price/wage Phillips curves, capital law, shocks, output gap, and observables | SW2007 is the right starting macro spine before BGS deltas |
| `SW-FIND-003` | BGS adds household splitting, household direct holdings, bank balance sheet, fiscal/long-bond equations, QE/liquidity variables, spread-responsive policy, ZLB/OBC, and extra observables | SW cannot be the singleton BGS model |
| `SW-FIND-004` | the SW `.mod` header flags risk-premium scaling and equation (8) code/paper discrepancy | candidate search later must branch on named breaks, not ad hoc debugging |
| `SW-FIND-005` | BGS YAML line 45 and line 104 include the capital-law factor that the SW header says is absent from the SW code implementation | this is a high-value forensic test for the later BGS delta contract |

## Local Close Verdict

```text
MS00C3B_SW2007_MOD_STUDY_COPY_LOCAL_PASS
SW2007_MACRO_BACKBONE_STUDY_COPY_READY
GK_BANK_QE_GRAFT_DERIVATION_REQUIRED_NEXT
CANDIDATE_SEARCH_REMAINS_BLOCKED
PYDSGE_RUNTIME_REMAINS_DEFERRED
NO_THESIS_PROGRESS_OR_NEW_PDF
```

## Next Frontier

The next autonomous block should create the GK bank/QE graft package, using the existing GK2013
foundation and BGS extension package as inputs:

```text
MS00C3C_GK_BANK_QE_GRAFT_DERIVATION_PLAN
-> derive bank balance sheet, incentive constraint, leverage, shadow values, net worth, QE asset purchase and liquidity terms
-> map the derived bank/QE block to BGS YAML lines 50-78 and existing BGS extension sidecars
-> only then write an SW-GK interface contract for rates, q, capital, returns, resource terms, timing, and observables
```

Recommended immediate files:

```text
gk_bank_qe_graft_derivation/
  README.md
  gk_bank_equation_sequence_to_bgs_bank_rows.md
  bank_balance_sheet_and_incentive_constraint_derivation.md
  shadow_value_and_net_worth_derivation.md
  qe_liquidity_and_long_bond_delta_map.md
  sw_gk_interface_open_questions.md
  gk_bank_qe_graft_verdict.md
```
