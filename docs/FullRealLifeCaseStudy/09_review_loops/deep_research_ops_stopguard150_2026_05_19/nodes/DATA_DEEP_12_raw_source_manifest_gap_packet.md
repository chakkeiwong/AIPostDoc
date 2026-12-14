# DATA-DEEP-12 Packet: Raw Source Manifest Gap

Date: 2026-05-19
Operation id: `OP-059`
Primary node: `DATA-OBC-DEEP-01`
Selected node: `CH-DATA-RAW-SOURCE-MANIFEST-01`
Target chapter: Data and measurement
Target class: `chapter_package`

## Operation Summary

This operation sharpens the raw-parity blocker by listing the exact raw-source manifest fields and
locally missing files needed to reproduce the final CSV. It does not fetch data, run MATLAB, or use
network sources.

## Source Witnesses

- MATLAB data script:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m:139-217`.
- Raw parity certificate:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_03_raw_parity_certificate.md`.
- Local source directory:
  `docs/FullRealLifeCaseStudy/00_sources/`.

## Required Raw Manifest

| Manifest field | Why needed |
| --- | --- |
| raw file path or source URL | identify the input object |
| retrieval date and vintage policy | FRED and other sources can revise |
| file hash | reproduce exact artifact |
| frequency and aggregation policy | quarterly conversion can change values |
| missingness/fill/drop policy | final sample depends on row handling |
| transform expression | link raw series to final variable |
| output column(s) affected | trace final CSV impact |

## Locally Missing Raw Inputs

The safe local source directory does not include raw runtime inputs referenced by the script:

```text
SOMA_data.xlsx,
ebp_csv.csv,
ACMTermPremium.xls,
live/vintage FRED series responses.
```

## Claim Status Delta

| Claim | Status |
| --- | --- |
| raw-source parity is a vague blocker | `rejected` |
| raw-source manifest requirements | `specified` |
| final CSV is usable as local witness | `preserved` |
| production raw parity | `blocked` |

## Tool-Design Requirement

Owner MCP or skill: `ResearchAssistant` plus future data MCP.

Acceptance test: given the MATLAB script and a raw-source manifest, the tool must reject production
parity if any referenced raw file lacks hash, retrieval/vintage policy, or transform trace.

## Chapter Readiness Delta

Data readiness improves to:

```text
raw_source_manifest_gap_specified_final_csv_witness_preserved
```

