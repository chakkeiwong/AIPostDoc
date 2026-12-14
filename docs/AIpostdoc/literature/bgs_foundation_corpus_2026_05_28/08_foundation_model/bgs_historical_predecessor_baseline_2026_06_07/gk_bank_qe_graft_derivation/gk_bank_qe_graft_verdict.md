# GK Bank/QE Graft Verdict

Date: 2026-06-07

Block ID:

```text
MS00C3C_GK_BANK_QE_GRAFT_DERIVATION_PLAN
```

## Decision Table

| field | verdict |
| --- | --- |
| decision | accept local GK bank/QE graft package as the next predecessor substrate after SW2007 macro study copy |
| primary criterion status | `PASS`: source hierarchy, GK-to-BGS sequence, BGS delta map, compact graft derivation, and interface blockers are present |
| veto diagnostic status | `PASS`: no BGS candidate, no pydsge/Dynare run, no YAML-as-truth claim, no thesis/PDF claim |
| main uncertainty | exact SW-GK interface conventions for q, capital, risky returns, rates, resource costs, output gap, observables, and two candidate breaks |
| next justified action | `MS00C3D_SW_GK_INTERFACE_CONTRACT` |
| what is not concluded | no singleton BGS model, no corrected BGS model, no executable BGS `.mod`, no runtime validation, no empirical replication, no thesis progress |

## Gate Checks

| gate item | status | evidence |
| --- | --- | --- |
| GK2013 bank/QE mechanism selected | `PASS` | `gk_to_bgs_bank_qe_equation_sequence.md` |
| GK2011 ancestry preserved | `PASS` | sequence rows and PI reading note reference |
| BGS deltas separated | `PASS` | `gk_bgs_bank_delta_map.md` |
| bank balance sheet / IC / shadow-value graft captured | `PASS` | `bank_balance_sheet_incentive_shadow_value_graft.md` |
| SW-GK interface blockers named | `PASS` | `sw_gk_interface_open_questions.md` |
| candidate BGS model authorized | `FAIL_EXPECTED` | interface contract missing |
| runtime validation authorized | `NOT_AUTHORIZED` | pydsge/Dynare deferred |

## Narrow Verdict

```text
MS00C3C_GK_BANK_QE_GRAFT_LOCAL_PASS
GK2013_BANK_QE_GRAFT_READY_FOR_INTERFACE_CONTRACT
GK2011_ANCESTRY_RECORDED_NOT_PRIMARY
BGS_LIQUIDITY_LINE68_QE_OBSERVABLE_DELTAS_CARRIED_FORWARD
SW_GK_INTERFACE_CONTRACT_REQUIRED_NEXT
CANDIDATE_SEARCH_REMAINS_BLOCKED
PYDSGE_RUNTIME_REMAINS_DEFERRED
NO_THESIS_PROGRESS_OR_NEW_PDF
```

## Next Frontier

Create:

```text
sw_gk_interface_contract/
  README.md
  q_and_capital_asset_price_contract.md
  rate_taxonomy_and_timing_contract.md
  capital_stock_holdings_services_contract.md
  resource_output_gap_observable_contract.md
  candidate_breaks_eq8_and_line68_contract.md
  interface_contract_verdict.md
```

This is the last predecessor-structure gate before controlled BGS candidate worlds can be opened.

