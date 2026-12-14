# Trial-2 Chapter Package Candidate: Measurement, Data, And Likelihood Contract

Date: 2026-05-17
Dossier target: measurement/data/likelihood target
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Iteration: Phase 10a Trial-2 substantive iteration 5 of 10
Status before critic review: `chapter_package_candidate_pending_claude`

## Reader-Facing Thesis

This package does not claim real-data likelihood/filter validation. It asks:

> What can be safely known about the BGS final data and measurement equations, and why is that
> insufficient for production likelihood work?

The answer is:

1. The final author CSV is a concrete final-data witness with stable hash, 187 data rows, 17
   semicolon-delimited columns, observed date endpoints, and no literal blank/NaN cells.
2. The data script gives static evidence for transformations, date windows, frequency conversion,
   fill/drop operations, and final table construction.
3. The YAML observable block maps only a subset of the final CSV columns.
4. Final CSV facts do not prove raw-source transform parity.
5. Measurement and likelihood readiness remain blocked until model-state order, observable order,
   measurement covariance, missingness policy, and reference likelihood/filter targets exist.

## Economic Background

Macro-finance replication often fails not because the model equations are impossible, but because
data semantics are implicit. Growth rates, population scaling, quarterly aggregation, missing-data
fills, row drops, spread construction, QE balance-sheet ratios, and observable ordering all affect
the likelihood. A model-world portfolio is not empirically testable until each candidate world has
a matching data and measurement contract.

For this pilot, the final estimation CSV is valuable: it is a stable artifact that future tests can
read. But it is not the raw data pipeline. The script is also valuable: it tells us many intended
transformations. But static script inspection is not the same as running the pipeline with raw
source vintages.

## Source Witnesses

See `source_witness_packet.md`. The key witnesses are:

- final CSV `BGS_est_data.csv`;
- static script `projectlib_qe_bgs_load_data.m`;
- YAML observable block;
- corrected observable contract;
- source manifest with hashes;
- Iteration 9 data/script semantics report.

## Notation And Timing

See `notation_timing_dictionary.md`. The core final-data facts are:

```text
data rows: 187
columns: 17 including date
first date: 1-apr-73
last date: 01-Oct-2019
delimiter: semicolon
blank/NaN literal cells: zero
```

The script starts at `01-Jan-1973`, but the final first data row is `1-apr-73` because growth-rate
differences lose one observation.

## Proposition 1: The Final CSV Is A Concrete Final-Data Witness

### Statement

The final CSV has stable observed row-level properties that can be admitted as final-data witness
facts.

### Evidence

This iteration parsed the file with a semicolon delimiter and observed:

```text
sha256 bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
rows_including_header 188
columns 17
first_data 1-apr-73
last_data 01-Oct-2019
blank_by_col all zero
```

### Status

`proved_by_artifact_check`.

## Proposition 2: The YAML Observable Block Maps Only A Subset Of The Final CSV

### Statement

The YAML observable block does not cover every non-date column in the final CSV.

### Proof

The YAML observable block contains:

```text
GDP, Cons, Inv, Lab, Infl, Wage, FFR, CB_Bonds_10Y, CBL, CB_Loans, GZSpread
```

The final CSV contains those columns plus:

```text
Hours, CB_Bonds, BAASpread, ACMTP10, R10obs
```

Therefore the final CSV panel is wider than the YAML observable set. A likelihood contract must
either exclude the extra columns, map them in a variant model, or use them as auxiliary diagnostics.

### Status

`proved_by_witness_mapping`.

## Proposition 3: Final CSV Observation Does Not Prove Raw-Source Transform Parity

### Statement

Observing the final CSV does not prove that the raw-source data pipeline has been reproduced.

### Proof

Let `T(raw, policy)` denote the transformation pipeline in the MATLAB script and `Y` denote the
final CSV. Observing `Y` proves that the output artifact exists and has measured properties.
Production data readiness requires proving:

```text
T(raw, policy) = Y.
```

That equality depends on raw sources, vintages, units, frequency conversions, missingness policy,
date cuts, scaling, and row drops. The current package observes `Y` and statically inspects the
script, but does not execute the pipeline or validate raw-source parity.

### Status

`proved_by_logic`.

## Proposition 4: Zero Final Blanks Do Not Prove No Missing-Data Treatment

### Statement

The absence of literal blanks/NaNs in the final CSV does not prove that the raw data had no missing
values or that no missing-data decisions were made.

### Proof

The static script witness includes:

```text
fillmissing(...,'constant',0,...)
rmmissing(retime(...))
```

These operations can fill or drop source values before the final table is written. Therefore the
claim:

```text
zero final blanks -> no missing-data policy needed
```

is false.

### Status

`proved_by_script_witness`.

## Proposition 5: Likelihood/Filter Readiness Remains Blocked

### Statement

The current evidence is not enough for a real-data likelihood/filter claim.

### Proof

A likelihood/filter requires at least:

- a solved model transition system;
- an ordered state vector;
- an ordered observable vector;
- an observation matrix or measurement function;
- measurement-error covariance or zero-error policy;
- missing-data policy;
- parameter/calibration values;
- a reference likelihood/filter parity target.

The current pilot has final-data and partial measurement witnesses but lacks the solved model and
measurement machinery. Therefore likelihood/filter readiness is blocked.

### Status

`blocked_by_model_and_data_gates`.

## Hypothesis Tree Summary

| World | Decision |
| --- | --- |
| `DATA-W1-FINAL-CSV-WITNESS` | admissible final-data witness |
| `DATA-W2-STATIC-SCRIPT-CONTRACT` | static semantics witness, not runtime parity |
| `DATA-W3-YAML-OBSERVABLE-SUBSET` | partial measurement contract |
| `DATA-W4-FULL-CSV-PANEL` | blocked pending variant/exclusion mapping |
| `DATA-W5-PRODUCTION-RAW-PARITY` | blocked by missing runtime/raw-source parity |
| `DATA-W6-LIKELIHOOD-READY` | blocked by model and data gates |

## Implementation Implications

Future tooling should refuse likelihood/filter execution unless a strict data contract exists. A
contract must name:

- included observables and excluded final-CSV columns;
- date range and frequency;
- transformation graph;
- missingness and row-drop policy;
- state vector and observation mapping;
- measurement covariance;
- raw-source/vintage status;
- reference likelihood target.

## Forbidden Claims

This package forbids:

- "The BGS data pipeline is reproduced."
- "The final CSV proves raw-source parity."
- "Zero blank cells means no missing-data issue."
- "The YAML observables cover the full final CSV."
- "Real-data likelihood/filter validation is complete."
- "TFP data readiness follows from the final CSV."

## Chapter-Package Decision Before Critic Review

The narrow measurement/data package is a candidate for local admission of final-data and
non-readiness subclaims. The full data/likelihood chapter remains:

```text
blocked_by_model_and_data_gates
```

Because this is iteration 5 of 10, acceptance should continue Phase 10a rather than move to Phase
10.
