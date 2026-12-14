# DYN-SG300-047: Iter07-b Trace-To-Candidate Badge Matrix

Date: 2026-05-19
Operation id: `OP-047`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMISSION-01`
Primary node: `DYN-SG300-ITER07B`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Badge Matrix

| Badge | Current candidate status | Trace effect if child passes |
| --- | --- | --- |
| parse | pass diagnostic | unchanged |
| count | pass diagnostic 75/75 | unchanged |
| timing | pass heuristic | unchanged unless trace exposes role mismatch |
| source calibration | blocked | can move to partial/source-traced |
| steady vector | blocked | can become candidate if source trace emits values for all roles |
| residual | zero-placeholder diagnostic only | can be attempted at source vector |
| determinacy | not attempted | remains blocked until steady/residual pass |
| OBC runtime | blocked | remains blocked unless OBC objects/regime metadata pass |
| data contract | partial diagnostic | improved only with solved-state manifest |

## Claim Delta

The documented candidate gets an explicit badge transition map. No badge is promoted yet.
