# DATA-SG300-044: Raw-Parity Child Ladder

Date: 2026-05-19
Operation id: `OP-044`
Selected node: `TOOL-DATA-PROVENANCE-PARITY-CHECKER-01`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `node_execution`

## Child Tests

| Child node | Purpose | Stop condition |
| --- | --- | --- |
| `DATA-RAW-MANIFEST-01` | list every raw source file or URL required by the MATLAB script | manifest complete or local absence certificate |
| `DATA-TRANSFORM-TRACE-01` | map raw series to constructed observables | every row has transform trace or blocked field |
| `DATA-VINTAGE-POLICY-01` | record retrieval/vintage policy | policy documented or human-decision docket |
| `DATA-HASH-PARITY-01` | hash local raw/final artifacts where present | hashes recorded or missing-source certificate |

## Claim Delta

Raw parity is no longer a vague blocker; it is a four-child executable ladder.
