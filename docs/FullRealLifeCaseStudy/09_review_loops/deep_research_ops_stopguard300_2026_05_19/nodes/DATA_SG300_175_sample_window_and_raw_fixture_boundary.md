# DATA-SG300-175: Sample Window And Raw Fixture Boundary

Date: 2026-05-20
Operation id: `OP-175`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

How should the final CSV and local MATLAB construction script be used without overclaiming raw data
reproducibility?

## Evidence

The local `load_data.m` documents construction choices: quarterly/monthly/weekly/daily FRED series,
manual SOMA files, EBP GZ spread input, ACM term premium input, and transformations to observables.
The local final CSV provides a fixture with model-facing columns.

## Boundary

The final CSV is a useful diagnostic fixture. It is not a raw-reproducibility proof because the safe
local evidence does not include all raw inputs used by the MATLAB script, including manually loaded
SOMA, EBP, and ACM files.

## Claim Delta

The data chapter should present two contracts:

1. `diagnostic_fixture_contract`: local final CSV to YAML observable subset.
2. `raw_reproducibility_contract`: blocked until raw inputs, hashes, and construction parity are
   available.

This keeps the final artifact useful while preventing a false raw-data replication claim.
