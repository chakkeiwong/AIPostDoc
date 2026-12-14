# DYN-SG300-124: Value Trace Badge Integration

Date: 2026-05-20
Operation id: `OP-124`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMITTER-IMPLEMENTATION-SUBPLAN-04`
Primary node: `DYN-SG300-TRACE`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Badge Integration

| Trace result | Badge implication |
| --- | --- |
| all required source values emitted and match branch | source-calibration candidate, not full promotion |
| source values emitted but branch differs | source-calibration fail for that branch |
| dependency missing | source-calibration blocked |
| source-calibration passes | steady-vector attempt becomes allowed |
| steady-vector/residual pass | determinacy attempt becomes allowed |
| OBC/data missing | implementation-ready `.mod` still blocked |

## Claim Delta

The value-trace tool is tied directly to `.mod` promotion gates without promoting any current
branch.
