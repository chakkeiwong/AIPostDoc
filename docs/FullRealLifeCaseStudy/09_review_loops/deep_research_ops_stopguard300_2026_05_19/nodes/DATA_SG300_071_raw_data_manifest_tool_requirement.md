# DATA-SG300-071: Raw Data Manifest Tool Requirement

Date: 2026-05-19
Operation id: `OP-071`
Selected node: `DATA-RAW-MANIFEST-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Tool design and data/measurement
Review target: `postdoc_substance`

## Tool Requirement

Requirement id: `TOOL-RAW-DATA-MANIFEST-BUILDER-01`

## Original Failure

Prior runs could document the final CSV and observable map, but raw parity remained a vague blocker.

## Attempted Remedy

This run inspected `load_data.m`, the source bundle, and the final CSV fixture to classify present
and missing raw inputs.

## Result Of Remedy

Raw parity is now a precise absence certificate rather than an undifferentiated data blocker.

## Remaining Failure

No tool automatically parses a data-construction script, lists required raw external inputs,
checks local presence, records hash/shape contracts, and emits a no-raw-parity certificate.

## Needed Capability

Owner MCP/skill: future data-contract MCP plus `DynareMCP` orchestration.

Schema/API need:

```text
script_path
required_raw_input
source_type
retrieval_policy
local_presence
hash_or_absence
transform_targets
final_fixture_contract
raw_parity_status
claim_limit
```

## Acceptance Test

Given `projectlib_qe_bgs_load_data.m` and `BGS_est_data.csv`, emit present/absent raw source rows
for `SOMA_data.xlsx`, `ebp_csv.csv`, `ACMTermPremium.xls`, FRED pulls, and the final CSV hash/shape
without claiming raw reproducibility when sources are absent.
