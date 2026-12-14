# DATA-DEEP-03 Packet: Raw-Source Parity Stop Certificate

Date: 2026-05-19
Primary node: `DATA-OBC-DEEP-01`
Child node: `CH-DATA-RAW-PARITY-01`
Target chapter: Data, measurement, and likelihood diagnostics
Target class: `chapter_package`

## Operation Summary

This operation records why raw-source data parity cannot be completed in the current safe scope,
while preserving exactly what would be needed to complete it later. It is not a generic blocker:
it converts the blocker into a research and tool-design docket.

## Source Witnesses

- Available source directory:
  `docs/FullRealLifeCaseStudy/00_sources/`.
- MATLAB data-loading script:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m`.
- Trial-2 measurement/data proof ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_measurement_data_likelihood/proof_obligation_ledger.md`.
- Trial-2 measurement/data world tree:
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_measurement_data_likelihood/hypothesis_world_tree.md`.

## Available Local Evidence

The local source directory contains:

```text
BGS_est_data.csv,
projectlib_qe_bgs_load_data.m,
projectlib_yamls/bgs_rnk_exo.yaml,
qe_bgs.pdf,
metadata and pydsge/projectlib documentation snapshots.
```

It does not contain the raw data files required by the script, including:

```text
SOMA_data.xlsx,
ebp_csv.csv,
ACMTermPremium.xls,
the live FRED series responses/vintages.
```

The script also uses a live FRED connection:

```text
fred('https://fred.stlouisfed.org/')
```

which is outside the safe no-network/no-runtime reproduction scope of this run.

## Certificate

Raw-source parity status:

```text
blocked_not_attempted_in_safe_scope
```

Reason:

```text
required raw files and live/vintage FRED source data are not available locally,
and this run is forbidden from cloning/installing/running external pipelines or
performing uncontrolled network data reproduction.
```

This does not demote the final CSV witness. It only blocks the stronger claim:

```text
T(raw_sources, script_policy) = BGS_est_data.csv.
```

## Required Evidence For Future Parity

| Requirement | Why needed |
| --- | --- |
| raw source manifest with hashes | identify exact files/vintages used by the script |
| FRED series vintage/date policy | live FRED values may change or revise |
| local copies of `SOMA_data.xlsx`, `ebp_csv.csv`, `ACMTermPremium.xls` | script reads these external files directly |
| MATLAB/runtime environment manifest | needed to reproduce timetable retime/fill behavior |
| row-level transform diff | compare produced table to final CSV row by row |
| missingness/fill/drop ledger | explain `fillmissing` and `rmmissing` effects |

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `DATA-W1-FINAL-CSV-WITNESS` | remains admitted. |
| `DATA-W2-STATIC-SCRIPT-CONTRACT` | remains admitted as semantics witness. |
| `DATA-W5-PRODUCTION-RAW-PARITY` | blocked with precise evidence requirements. |
| `FINAL-CSV-IMPLIES-RAW-PARITY` | rejected. |

## Tool-Design Requirement

Owner MCP or skill: `ResearchAssistant` plus future `DataMCP`.

Capability needed: `raw_source_parity_harness`.

Acceptance test:

Given a data script, raw-source manifest, and final CSV, the tool must:

1. run or emulate the transform pipeline in a declared environment;
2. hash every raw input and output;
3. produce row/column diffs;
4. record missingness/fill/drop operations;
5. reject production data readiness if any raw input is missing or unversioned.

## Chapter Readiness Delta

Data readiness improves from:

```text
partial_data_contract_with_static_transformation_contract_and_raw_parity_blocked
```

to:

```text
partial_data_contract_with_raw_parity_blocker_converted_to_evidence_docket
```

This is useful partial thesis material because it tells a future researcher exactly what evidence is
missing and why final CSV observation is not enough.
