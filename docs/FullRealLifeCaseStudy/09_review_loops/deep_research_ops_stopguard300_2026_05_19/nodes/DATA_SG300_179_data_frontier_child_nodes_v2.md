# DATA-SG300-179: Data Frontier Child Nodes V2

Date: 2026-05-20
Operation id: `OP-179`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Data and measurement
Review target: `node_execution`

## Research Question

What safe frontier remains after the data API/covariance tranche?

## Child Frontier

| Child node | Purpose | Safe in current run? | Expected value |
| --- | --- | --- | --- |
| `DATA-STATE-VECTOR-ORDER-EMISSION-01` | emit solved-state manifest | no, requires runtime/source tool not currently implemented | high |
| `DATA-OIX-NAME-ORDER-CHECK-01` | compare YAML names to pydsge indices | no, requires running pydsge | medium |
| `DATA-O-FUNC-OBS-MAP-01` | inspect state-to-observable mapping | no, requires pydsge runtime/source inspection | high |
| `DATA-COVARIANCE-ROLE-SPLIT-01` | split structural/measurement/filter covariance roles | yes, documentation/tool-design safe | medium |
| `DATA-GZSPREAD-LEAD-POLICY-01` | formalize lead/expectation policy | yes, documentation safe; runtime blocked | high |
| `DATA-RAW-PARITY-RETRIEVAL-01` | retrieve raw SOMA/EBP/ACM/FRED inputs | no, requires external/private/large source work | medium |

## Controller Decision

Safe documentation children were completed in OP-163 to OP-178. Runtime children remain open but
must be carried as tool-design requirements rather than silently counted as solved.
