# DATA-SG300-096: CSV-YAML Subset Tool Requirement

Date: 2026-05-19
Operation id: `OP-096`
Selected node: `DATA-FINAL-CSV-TO-YAML-OBS-SUBSET-02`
Primary node: `DATA-SG300-OBS`
Target chapter: Tool design and data/measurement
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-CSV-YAML-OBS-SUBSET-CHECKER-01`

## Original Failure

The final CSV has more columns than the YAML observable vector, and previous runs risked confusing
extra columns with model observables.

## Attempted Remedy

The run manually mapped YAML observables to final CSV columns and classified auxiliary columns.

## Needed Capability

Owner MCP/skill: data-contract MCP plus `DynareMCP`.

Schema/API need:

```text
yaml_observable
csv_column
presence_status
default_vector_status
auxiliary_role
sample_window
delimiter
claim_limit
```

## Acceptance Test

Given BGS YAML observables and `BGS_est_data.csv`, emit the eleven-row subset map, classify
`Hours`, `CB_Bonds`, `BAASpread`, `ACMTP10`, and `R10obs` as auxiliary, and reject likelihood
readiness absent solved-state mapping.
