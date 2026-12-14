# DATA-SG300-067: Raw Manifest Local Presence/Absence

Date: 2026-05-19
Operation id: `OP-067`
Selected node: `DATA-RAW-MANIFEST-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

Which raw data artifacts needed by `load_data.m` are locally present in the case-study source
bundle?

## Local Manifest

| Artifact | Role | Local status |
| --- | --- | --- |
| `BGS_est_data.csv` | final estimation data fixture | present |
| `projectlib_qe_bgs_load_data.m` | source construction script | present |
| `bgs_rnk_exo.yaml` | observable/model contract | present |
| `SOMA_data.xlsx` | manual 10Y-equivalent SOMA source | absent from local bundle |
| `ebp_csv.csv` | GZ/EBP spread source | absent from local bundle |
| `ACMTermPremium.xls` or `.xlsx` | ACM term-premium source | absent from local bundle |
| live FRED pulls | quarterly/monthly/weekly/daily macro series | not locally cached as raw pulls |

## Fixture Evidence

`BGS_est_data.csv` is semicolon-delimited with 17 fields and 188 lines, i.e. 187 data rows plus
header. SHA256:

```text
bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
```

## Claim Delta

The data branch now distinguishes a present final-data fixture from absent raw-reconstruction
inputs. This supports a diagnostic measurement candidate but blocks raw parity and production
likelihood readiness.
