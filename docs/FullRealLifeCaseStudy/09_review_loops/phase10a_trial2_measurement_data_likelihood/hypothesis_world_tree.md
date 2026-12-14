# Trial-2 Measurement/Data/Likelihood Hypothesis World Tree

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Research-Salvage Question

What data/measurement worlds can be safely admitted now, and which worlds remain blocked from
production likelihood/filter claims?

## Candidate Worlds

| World | Choices | Witnesses | Status |
| --- | --- | --- | --- |
| `DATA-W1-FINAL-CSV-WITNESS` | use final author CSV as fixed evidence object | final CSV direct check, source manifest | `admissible_final_data_witness` |
| `DATA-W2-STATIC-SCRIPT-CONTRACT` | use `load_data.m` as static transformation witness | script lines and rg evidence | `static_semantics_witness` |
| `DATA-W3-YAML-OBSERVABLE-SUBSET` | use YAML observable equations for 11 non-date observables | YAML observables block | `partial_measurement_contract` |
| `DATA-W4-FULL-CSV-PANEL` | use all 16 non-date columns as observables | final CSV columns | `blocked_pending_variant_mapping` |
| `DATA-W5-PRODUCTION-RAW-PARITY` | reproduce raw sources and transformations | script plus raw-source files/runtime | `blocked_by_missing_runtime_and_raw_sources` |
| `DATA-W6-LIKELIHOOD-READY` | feed data to a filter/likelihood | model state order, covariance, missingness policy | `blocked_by_model_and_data_gates` |

## Rejected Or Demoted Worlds

| World | Decision | Reason |
| --- | --- | --- |
| `FINAL-CSV-IMPLIES-RAW-PARITY` | rejected | output artifact does not prove transformation pipeline |
| `ZERO-BLANKS-IMPLIES-NO-MISSINGNESS` | rejected | script uses fill/drop operations before final CSV |
| `YAML-OBSERVABLES-COVER-FULL-CSV` | rejected | final CSV has extra columns not in YAML observables |
| `FORMULA-ONLY-LIKELIHOOD` | rejected | likelihood requires state order, observation matrix, covariance, and missingness policy |

## Surviving Worlds

1. `DATA-W1-FINAL-CSV-WITNESS`: admissible local final-data facts.
2. `DATA-W2-STATIC-SCRIPT-CONTRACT`: admissible static script semantics, not runtime parity.
3. `DATA-W3-YAML-OBSERVABLE-SUBSET`: partial measurement equation map.
4. `DATA-W4-FULL-CSV-PANEL`: variant/data-appendix candidate requiring extra mapping.

## Next Research Branches

- build a row-level transform-preview tool that compares script expressions to final CSV columns;
- gather raw-source/vintage provenance for every input series;
- define measurement covariance and zero-error policy;
- map each surviving model-world state vector to the observable subset;
- decide whether extra final-CSV columns are excluded, auxiliary diagnostics, or variant
  observables.
