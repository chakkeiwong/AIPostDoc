# SW2007/Pfeifer Equation-Order Refresh

Date: 2026-06-11

## Inputs

| input_id | path | role |
| --- | --- | --- |
| `SW-STUDY-COPY-2026-06-07` | `../bgs_historical_predecessor_baseline_2026_06_07/sw2007_mod_study_copy/sw2007_mod_equation_sequence.md` | detailed SW/Pfeifer equation order |
| `SW-PUBLIC-WITNESS-2026-06-11` | `../bgs_public_foundation_code_discovery_2026_06_11/public_witness_registry.md` | public confirmation of Pfeifer SW2007 `.mod` witness |
| `SW-HASH-2026-06-11` | `../bgs_public_foundation_code_discovery_2026_06_11/download_hash_manifest.md` | confirms fresh SW `.mod` hash equals stored prior hash |

## Refreshed Decision

```text
SW2007_PFEIFER_REMAINS_CLOSEST_EXECUTABLE_MACRO_BACKBONE
PFEIFER_MOD_WITNESS_PUBLICLY_CONFIRMED_AND_HASH_MATCHED
SW_MACRO_BACKBONE_NOT_BANK_QE_FOUNDATION
```

The source-led equation order remains the existing `SWMOD-SEQ-001` through `SWMOD-SEQ-034`.
This package does not duplicate the full sequence. It refreshes the status of the sequence after
public-source discovery.

## Macro-Backbone Families Preserved

| family_id | controlling study rows | BGS role | refreshed status |
| --- | --- | --- | --- |
| `SW-FLEX` | `SWMOD-SEQ-002` through `SWMOD-SEQ-012` | flexible-price/flexible-wage counterpart needed for output gap and efficient variables | preserved as SW macro substrate; not a BGS branch |
| `SW-PROD-CAPITAL` | `SWMOD-SEQ-013` through `SWMOD-SEQ-018`, `SWMOD-SEQ-020` through `SWMOD-SEQ-021`, `SWMOD-SEQ-032` | production, utilization, capital services, investment, value of capital, resource constraint, capital law | preserved, with `BREAK-EQ8-001` retained for capital-law coefficient branch |
| `SW-HH-WAGE-PRICE` | `SWMOD-SEQ-019`, `SWMOD-SEQ-022`, `SWMOD-SEQ-023` | habit Euler, price Phillips curve, wage Phillips curve | preserved, with BGS H2M/Ricardian and wage-split deltas required |
| `SW-POLICY-SHOCKS-OBS` | `SWMOD-SEQ-024` through `SWMOD-SEQ-031`, `SWMOD-SEQ-033` | Taylor rule, shocks, observables | preserved as macro backbone; BGS ZLB/QE/spread observables are target deltas |
| `SW-RUNTIME` | `SWMOD-SEQ-034` | estimation/data/mode files | deferred; no Dynare run or SW replication claim |

## Binding Warnings

| warning_id | source | implication |
| --- | --- | --- |
| `SW-WARN-RISKPREM` | Pfeifer `.mod` header; `SWMOD-SEQ-007`, `SWMOD-SEQ-018`, `SWMOD-SEQ-019`, `SWMOD-SEQ-026` | risk-premium scaling must be translated carefully before mapping to BGS deposit/return spreads |
| `SW-WARN-EQ8` | Pfeifer `.mod` header and `SWMOD-SEQ-032` | retain `BREAK-EQ8-001`; do not silently choose paper-corrected or code-faithful capital law |
| `SW-WARN-RUNTIME` | Pfeifer `.mod` header and README | code witness is stored and study-copied, not run; full empirical replication is outside this package |

## Refresh Verdict

```text
SW2007_EQUATION_ORDER_REFRESH_PASS
SW2007_PUBLIC_EXECUTABLE_WITNESS_CONFIRMED_NOT_RUN
SW_BACKBONE_READY_FOR_INTERFACE_WITH_GK_GRAFT
EQ8_BRANCH_REMAINS_DORMANT_BUT_LIVE
```

