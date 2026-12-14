# DATA-SG300-070: Data Candidate Update After Raw Manifest

Date: 2026-05-19
Operation id: `OP-070`
Selected node: `DATA-RAW-MANIFEST-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `documented_candidate_model`

## Candidate Update

`DCM-DATA-ELEVEN-OBS-DIAGNOSTIC-CONTRACT` remains
`documented_candidate_model_ACCEPT_branch_local`.

## New Support

The candidate now has:

- final CSV hash, delimiter, row count, date span, and header contract;
- YAML observable subset map;
- local raw source presence/absence manifest;
- blocked raw-parity certificate with exact missing files/classes.

## Claim Limits

The data candidate still does not imply:

- production observation matrix;
- solved-state ordering;
- covariance/likelihood readiness;
- reproducible raw data build;
- absence of data revision issues.

## Next Test

If data work is selected again, the most useful child is `DATA-FINAL-CSV-TO-YAML-OBS-SUBSET-02`,
which should verify the eleven YAML rows against the final CSV columns and classify extra columns.
