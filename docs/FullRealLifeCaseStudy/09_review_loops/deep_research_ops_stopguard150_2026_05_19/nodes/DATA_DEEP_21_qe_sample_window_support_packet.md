# DATA-DEEP-21 Packet: QE Sample-Window Support

Date: 2026-05-19
Operation id: `OP-127`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-QE-SAMPLE-WINDOW-SUPPORT-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation records bounded local support for the QE and CBL observable columns in the final CSV.
It does not prove raw-source parity, vintage correctness, or measurement policy correctness. It
does identify which rows in the local final panel contain nonzero QE/CBL support and why this still
does not imply likelihood readiness.

## Local CSV Witness

Bounded scan of `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`:

| Column | Rows | Min | Max | Zero rows | First nonzero date | Claim limit |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `CB_Bonds_10Y` | 187 | 0.0 | 11.85824478 | 142 | `01-Oct-2008` | local final-panel witness only |
| `CBL` | 187 | 0.0 | 7.912128831 | 124 | `01-Oct-2002` | local final-panel witness only |
| `CB_Loans` | 187 | 0.0 | 9.882830551 | 136 | `01-Oct-2002` | local final-panel witness only |
| `GZSpread` | 187 | 0.153158333 | 1.928091667 | 0 | `1-apr-73` | local final-panel witness only |

## Interpretation

The zeros are not treated as missing values. They are local data values in the final CSV. However,
the local final panel cannot decide whether zeros represent true zero programs, source-data
unavailability, transformation conventions, or constructed policy regimes. That distinction
requires the raw-source manifest and transformation trace.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| final CSV has local nonzero QE/CBL support | `admitted_local_witness` |
| QE/CBL zero segments are missing data | `not_admitted` |
| final CSV proves raw/vintage parity | `rejected` |
| local QE/CBL support proves likelihood readiness | `rejected` |

## Chapter Readiness Delta

Data readiness improves to:

```text
qe_cbl_sample_window_local_support_materialized_raw_parity_blocked
```

The chapter can now state exactly what the local final CSV contributes to QE/CBL measurement and
what it cannot establish.
