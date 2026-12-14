# SW-GK Interface Delta Contract Update

Date: 2026-06-11

## Inputs

| input_id | path | role |
| --- | --- | --- |
| `INTERFACE-2026-06-07` | `../bgs_historical_predecessor_baseline_2026_06_07/sw_gk_interface_contract/` | existing interface contracts |
| `SW-REFRESH-2026-06-11` | `sw2007_pfeifer_equation_order_refresh.md` | refreshed SW macro-backbone status |
| `GK-REFRESH-2026-06-11` | `gk_bank_qe_graft_derivation_refresh.md` | refreshed source-led GK graft status |

## Updated Contract

The SW-GK interface remains accepted as local substrate, but candidate authoring still needs to
preserve three branch families:

```text
BREAK-EQ8-001
BREAK-L64-001
BREAK-L68-001
```

## Interface Families

| interface_id | existing contract file | refreshed decision |
| --- | --- | --- |
| `IFACE-Q-ASSET` | `q_and_capital_asset_price_contract.md` | keep separate SW `pk`, BGS/GK `q`, long-bond `qb`, and risky capital-claim returns; no token matching |
| `IFACE-RATES` | `rate_taxonomy_and_timing_contract.md` | separate policy rate, real safe/deposit rate, risky capital return, bond return, and spreads; line-64 branch must preserve timing uncertainty |
| `IFACE-CAPITAL` | `capital_stock_holdings_services_contract.md` | separate total capital, capital services, bank-held assets, household-held assets, and central-bank purchases; line-68 branch must preserve holder distinction |
| `IFACE-RESOURCE-OBS` | `resource_output_gap_observable_contract.md` | SW resource/output-gap and observables are macro carrier; BGS QE/spread/liquidity observables are target deltas |
| `IFACE-BREAKS` | `candidate_breaks_eq8_and_line68_contract.md` | retain EQ8, line64, and line68 as branch-preserving break records |

## Candidate-Authoring Preconditions

Before any no-run candidate authoring plan may create a model-shaped artifact, it must require each
candidate row to include:

| required field | purpose |
| --- | --- |
| `source_authority_id` | canonical SW/GK/BGS equation or source row |
| `interface_id` | q/rate/capital/resource/observable interface being used |
| `break_id` when applicable | EQ8, line64, line68 branch family |
| `target_witness_id` | BGS paper/YAML/code witness |
| `branch_status` | source-faithful, code-faithful, or unresolved placeholder |
| `diagnostic_later` | static residual, source derivation, or future runtime diagnostic |
| `non_claim` | no corrected/singleton/executable BGS model |

## Update Verdict

```text
SW_GK_INTERFACE_UPDATE_PASS
INTERFACE_CONTRACT_READY_FOR_BRANCH_PRESERVING_AUTHORING_PLAN
CANDIDATE_AUTHORING_REQUIRES_ROW_LEVEL_SOURCE_INTERFACE_BREAK_METADATA
RUNTIME_REMAINS_BLOCKED
```

