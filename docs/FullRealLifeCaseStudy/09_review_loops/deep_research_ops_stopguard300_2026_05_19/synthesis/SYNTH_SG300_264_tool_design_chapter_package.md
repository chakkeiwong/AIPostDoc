# SYNTH-SG300-264: Tool-Design Chapter Package

Date: 2026-05-20
Operation id: `OP-264`
Operation type: `tool_design_harvesting_operation`
Review target: `postdoc_substance`

## Chapter Claim

The BGS case study has produced a concrete tool-design agenda for an AI PostDoc, even where BGS
model completion remains blocked.

## Tool Families

| Tool family | Motivating failure | Representative requirement |
| --- | --- | --- |
| source-value tracing | diagnostic `.mod` branches lack source-calibrated values | `TOOL-DYNARE-VALUE-TRACE-EMITTER-03` |
| typed proof/linearization | primitive DSGE proofs are currently manual and fragile | `TOOL-CAPITAL-FOC-LINEARIZER-01`, `TOOL-REAL-SIDE-PRIMITIVE-PROOF-02` |
| normalization context tracing | C.57 and wage/labor objects require trend-normalization provenance | `TOOL-NORMALIZATION-CONTEXT-TRACER-01` |
| banking/SDF indexing | C.75 and C.77 require settlement/domain provenance | `TOOL-BANK-SDF-INDEXER-01`, `TOOL-BANK-C77-RUNTIME-SOURCE-TRACE-02` |
| data/state-space contracts | data loading is not observation-matrix or likelihood readiness | `TOOL-OBSERVATION-MATRIX-GENERATOR-01` |
| OBC runtime inspection | OBC branches have semantic placeholders without backend proof | `TOOL-OBC-RUNTIME-INSPECTOR-02` |

## Acceptance Principle

Each tool requirement includes original failure, attempted remedy, remaining failure, owner
MCP/skill, schema/API need, motivating artifact, and proposed acceptance test. This makes the
postdoc-agent failure productive rather than merely logged.
