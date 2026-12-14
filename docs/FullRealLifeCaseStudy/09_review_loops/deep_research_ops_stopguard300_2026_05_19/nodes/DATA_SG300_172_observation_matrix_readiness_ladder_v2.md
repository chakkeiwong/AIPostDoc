# DATA-SG300-172: Observation Matrix Readiness Ladder V2

Date: 2026-05-20
Operation id: `OP-172`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

What ladder separates diagnostic observation documentation from production observation readiness?

## Ladder

| Level | Evidence required | Current BGS status |
| --- | --- | --- |
| L0 source inventory | YAML observables, helper definitions, CSV columns | `pass_diagnostic` |
| L1 data-load contract | pydsge `get_data`/`load_data` source semantics and column order | `partial_pass_diagnostic` |
| L2 name-index contract | `oix` against eleven YAML observables | `not_attempted_safe_scope` |
| L3 solved-state manifest | state names, indices, timing, lead/lag policy | `blocked` |
| L4 observation function | `obs`/`o_func` mapping from solved state to observables | `blocked` |
| L5 covariance contract | structural and measurement/filter covariance roles | `blocked` |
| L6 likelihood target | filter/estimation object with data, states, covariance, OBC runtime | `blocked` |

## Claim Delta

The data chapter can stop treating "observation matrix" as a single binary gate. It is a ladder
where L0-L1 are documentable and L3-L6 block production likelihood claims.

## `.mod` Implication

Diagnostic `.mod` candidates may cite L0-L1 as partial data badges. They cannot promote to
implementation-ready status without at least L3-L5 evidence and a separate solution/runtime badge.
