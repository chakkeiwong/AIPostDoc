# DYN-SG300-123: Value Trace Acceptance Matrix

Date: 2026-05-20
Operation id: `OP-123`
Selected node: `CH-DYN-SOURCE-VALUE-TRACE-EMITTER-IMPLEMENTATION-SUBPLAN-04`
Primary node: `DYN-SG300-TRACE`
Target chapter: Dynare diagnostic portfolio and tool design
Review target: `postdoc_substance`

## Acceptance Matrix

| Test | Expected result |
| --- | --- |
| parse `gamma : trend/100+1` | source value emitted |
| parse `betabar : beta*gamma^(-sig_c)` | dependency chain emitted |
| compare iter07-b `gamma=1.0` | delta flagged |
| compare iter07-b `k_1=0.1` | delta flagged |
| missing source dependency | fail closed with missing-dependency certificate |
| branch placeholder comment present | claim limit records diagnostic-only status |

## Claim Delta

The Dynare tool subplan now has testable acceptance cases grounded in the BGS branch.
