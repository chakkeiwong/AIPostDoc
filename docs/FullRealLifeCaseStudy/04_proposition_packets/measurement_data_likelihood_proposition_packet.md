# Proposition Packet: Measurement, Data, And Likelihood Target

Date: 2026-05-16T15:10:00+08:00
Dossier ID: `measurement_data_likelihood`
Objective class: `research_salvage`
Admission consequence: final-data observation subclaims are usable; production data and likelihood
readiness remain blocked.

## Reader Setup

Empirical macro-finance work fails easily when data semantics are hidden. For the BGS pilot, the
available final estimation CSV is useful evidence, but it is not a reproduction of the raw-source
data pipeline and cannot certify likelihood/filter readiness.

## Proposition 1: The Final Author Estimation CSV Was Observed And Has A Concrete Row-Level Contract

### Witnesses

- `00_sources/BGS_est_data.csv`
- `07_process_logs/data_contract_iteration_9_row_level_addendum.md`
- Static script evidence from `projectlib_qe_bgs_load_data.m`

### Observed Contract

```text
path: 00_sources/BGS_est_data.csv
SHA256: bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
rows: 187
columns: date, GDP, Cons, Inv, Lab, Hours, Infl, Wage, FFR, CB_Bonds, CB_Loans,
         CBL, CB_Bonds_10Y, BAASpread, GZSpread, ACMTP10, R10obs
first date: 1-apr-73
last date: 01-Oct-2019
blank cells: zero in every column
```

### Proposition

The final CSV can be used as an observed final-data witness with a concrete row-level contract.

### Proof

The row count, column names, date endpoints, hash, and blank-cell count were recorded from the local
pilot copy. These facts are properties of the final CSV artifact. They do not require running the
MATLAB data pipeline.

### Conclusion

The final CSV is usable as an evidence object in a blocked data dossier and future row-level tests.

## Proposition 2: The Final CSV Does Not Prove Production Data-Pipeline Readiness

### Witnesses

- Static `load_data.m` evidence lists FRED fetches, quarterly aggregation, `fillmissing`,
  `rmmissing`, SOMA/GZ/ACM source handling, growth-rate differences, and writing
  `BGS_est_data.csv`.
- The pilot did not run MATLAB/FRED source fetching.
- The pilot did not download large source workbooks such as `ACMTermPremium.xls`.

### Proposition

Final CSV observation is strictly weaker than raw-source transform reproduction.

### Proof

A final CSV artifact records the output of a transformation pipeline. Production readiness requires
showing that the pipeline maps raw source data into that output under declared dates, vintages,
units, scaling, missingness, interpolation, aggregation, and row-drop rules. The pilot observed the
output file and statically inspected some script semantics, but it did not run or reproduce the raw
pipeline. Therefore the implication

```text
final CSV observed -> production data pipeline reproduced
```

is invalid.

### Conclusion

The data dossier remains blocked for production measurement and likelihood use.

## Why Likelihood/Filter Readiness Remains Blocked

1. The closed model state vector is not fixed.
2. Observable ordering is not tied to a solved transition system.
3. Measurement noise/covariance is not materialized.
4. Missing-data policy and raw-source transformations are not approved.
5. No reference likelihood/filter parity target exists.

## Tool-Design Lessons

1. DynareMCP needs strict data-semantics contracts before likelihood tools accept data.
2. ResearchAssistant should capture source/vintage/date provenance for every observable.
3. A future data MCP should distinguish final-data observation, static script inspection, raw-source
   parity, and production likelihood readiness as separate gates.
