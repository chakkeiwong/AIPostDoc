# Measurement, Data, And Likelihood Ledger

Date: 2026-05-16T22:11:09+05:00
Dossier: `measurement_data_likelihood`
Status: `blocked_pending_evidence_with_admitted_final_csv_subclaim`

## Final CSV Evidence

The durable fixture includes `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv` with SHA256
`bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346`. The pilot recorded 187 rows,
17 columns, date endpoints from `1-apr-73` to `01-Oct-2019`, and no blank cells. This is an
observed final-data contract.

## Why This Does Not Prove Production Likelihood Readiness

Production likelihood requires the whole chain:

```text
raw source vintages -> transformations -> scaling/units -> missingness/drop policy ->
observable ordering -> solved state vector -> measurement covariance -> reference filter output
```

The current pilot has only final CSV evidence plus static script inspection. It has not reproduced
raw-source transforms, source vintages, large workbook inputs, or a reference likelihood/filter.

## Required Evidence Objects

| Evidence object | Current status | Required next action |
| --- | --- | --- |
| observable ordering | column order observed in final CSV | map each observable to Appendix A and state-space measurement row |
| date semantics | endpoints observed | verify quarter convention and transform timing |
| scaling/units | partially inferred from static script | attach source units and transformation formulas |
| missingness policy | no blanks in final CSV | audit `fillmissing`, interpolation, and row-drop semantics in raw pipeline |
| covariance/noise | absent | define measurement-noise object before likelihood |
| reference likelihood/filter | absent | create parity target only after closed model and data contract |

## Current Decision

Final-data observation is admitted. Production data, likelihood, filtering, posterior, and TFP
readiness remain blocked.
