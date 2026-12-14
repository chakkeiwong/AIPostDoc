# ATLAS-DEEP-01 Packet: Cross-Block Dependency Map

Date: 2026-05-19
Primary node: `ATLAS-DEEP-01`
Target chapters: all partial BGS chapters
Target class: `chapter_package`

## Operation Summary

This operation converts the current operation set into a cross-block dependency map. The goal is to
make the next research choices explicit: which local results unlock which chapter gates, and which
blockers remain upstream of Phase 10 synthesis.

## Dependency Map

| Upstream object | Downstream gate | Current evidence | Status |
| --- | --- | --- | --- |
| Household SDF convention | Banking C.75 sign | OP-011, OP-015, OP-022 | locally strengthened, final source adjudication blocked |
| Household C.57 normalization | Wage MRS and wage Phillips driver | OP-003, OP-011, OP-016 | `h/gamma` dominant, final C.57 paper claim blocked |
| Banking C.77 branch | Dynare branch world choice | OP-009 | generic alias rejected, source/runtime reason open |
| Banking C.71/C.76 proofs | Banking chapter core | OP-001, OP-002 | local algebra admitted, global timing/CBL scale open |
| Real C.67/C.68 grouping | Calvo chapter | OP-012, OP-021 | grouping admitted, primary template mapping blocked |
| Dynare parameter materialization | Steady-state badge | OP-006, OP-013, OP-018 | source-calibration mismatch known, materialized branch deferred |
| OBC inequality semantics | OBC runtime badge | OP-008, OP-020 | product-zero demoted, typed inspector needed |
| Data transformation contract | Likelihood readiness | OP-007, OP-014, OP-019 | final/static contract admitted, raw parity/state/covariance blocked |
| Tool proof gaps | Future MCP implementation | OP-005, OP-010 | concrete acceptance tests harvested |

## Frontier Ranking After 22 Operations

| Rank | Node | Why high value now |
| ---: | --- | --- |
| 1 | `CH-HH-SDF-TO-BANKING-01` | cross-chapter dependency for C.75 sign and household Euler convention |
| 2 | `CH-REAL-CALVO-CITATION-PACKET-01` | blocks real-side chapter from moving beyond grouping algebra |
| 3 | `CH-DYN-PARAFUNC-DEPENDENCY-GRAPH-01` | needed before any source-calibrated branch is honest |
| 4 | `CH-DATA-MEASUREMENT-COV-01` | needed before likelihood readiness |
| 5 | `CH-OBC-TYPED-INSPECTOR-01` | needed before OBC runtime badge |

## Synthesis Implication

The current state supports a partial thesis/frontier synthesis, not a thesis-grade report. The
synthesis should be organized around admitted local propositions plus explicit dependency gates:

```text
local theorem -> hypothesis-world decision -> blocked upstream gate -> next test.
```

## Chapter Readiness Delta

The atlas/frontier chapter improves from a list of packages to a dependency-aware research map.
This is important for Phase 10 because it prevents the final artifact from stitching logs together
without explaining why some claims remain partial.
