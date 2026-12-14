# Artifact Packet: CH-DATA-CONTRACT-01

Node: `CH-DATA-CONTRACT-01`
Purpose: 25 artifact-producing deltas for the measurement/data node.

| Tick artifact | Type | Evidence | Research delta |
| --- | --- | --- | --- |
| `DATA-T01` | source diagnostic | `awk -F','` on `BGS_est_data.csv` | Shows comma parsing yields one field, so comma-delimited readers are invalid. |
| `DATA-T02` | source diagnostic | `awk -F';'` on `BGS_est_data.csv` | Shows semicolon parsing yields 17 fields, fixing delimiter contract. |
| `DATA-T03` | source diagnostic | `wc -l BGS_est_data.csv` | Establishes 188 lines, i.e. 187 data rows plus header. |
| `DATA-T04` | source witness | CSV header | Records all 17 final dataset fields. |
| `DATA-T05` | source witness | YAML observables | Records 11 model observables. |
| `DATA-T06` | contract update | CSV/YAML comparison | Classifies `date` as index, not observable. |
| `DATA-T07` | contract update | CSV/YAML comparison | Classifies `GDP`, `Cons`, `Inv`, `Lab`, `Infl`, `Wage`, `FFR`, `CB_Bonds_10Y`, `CBL`, `CB_Loans`, `GZSpread` as included. |
| `DATA-T08` | contract update | CSV/YAML comparison | Classifies `Hours` as auxiliary/variant pending evidence. |
| `DATA-T09` | contract update | CSV/YAML comparison | Classifies `CB_Bonds` as auxiliary/variant distinct from YAML `CB_Bonds_10Y`. |
| `DATA-T10` | contract update | CSV/YAML comparison | Classifies `BAASpread` as auxiliary/variant, not YAML observable. |
| `DATA-T11` | contract update | CSV/YAML comparison | Classifies `ACMTP10` as auxiliary term-premium series. |
| `DATA-T12` | contract update | CSV/YAML comparison | Classifies `R10obs` as auxiliary 10-year yield series. |
| `DATA-T13` | transformation witness | MATLAB script GDP line | Maps `GDP` to per-capita real GDP growth transformation. |
| `DATA-T14` | transformation witness | MATLAB script Cons line | Maps `Cons` to per-capita real consumption excluding durable goods. |
| `DATA-T15` | transformation witness | MATLAB script Inv line | Maps `Inv` to investment plus durable goods growth. |
| `DATA-T16` | transformation witness | MATLAB script Lab line | Maps `Lab` to demeaned quarterly hours. |
| `DATA-T17` | transformation witness | MATLAB script FFR line | Maps `FFR` to quarterly Fed funds rate. |
| `DATA-T18` | transformation witness | MATLAB script QE lines | Maps QE observables to Treasury/GDP, loans/GDP, and liquidity-injection formulas. |
| `DATA-T19` | blocker refinement | script raw-source reads | Marks raw-source parity blocked because FRED/SOMA/EBP/ACM reproduction is out of scope. |
| `DATA-T20` | blocker refinement | measurement-error policy | Marks covariance materialization blocked until scale/order are instantiated. |
| `DATA-T21` | blocker refinement | no solved model states | Marks state-observable ordering blocked until solved-state vector exists. |
| `DATA-T22` | chapter-readiness delta | node report | Moves data chapter from observed dataset to explicit included/auxiliary/excluded contract. |
| `DATA-T23` | tool requirement | contract need | Adds `data_contract_schema` requirement with delimiter, rows, fields, transformations, and inclusion status. |
| `DATA-T24` | child frontier | node report | Creates children for covariance, state order, auxiliary columns, and raw parity. |
| `DATA-T25` | claim registry diff | node report | Changes data status to `partial_chapter_package_accepted_with_explicit_contract_children`. |

