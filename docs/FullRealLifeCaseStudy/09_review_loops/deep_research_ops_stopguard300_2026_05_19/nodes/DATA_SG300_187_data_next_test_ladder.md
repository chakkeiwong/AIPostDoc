# DATA-SG300-187: Data Next-Test Ladder

Date: 2026-05-20
Operation id: `OP-187`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Data and measurement
Review target: `node_execution`

## Research Question

What exact next tests should follow the data tranche?

## Next-Test Ladder

| Test | Required capability | Expected badge effect |
| --- | --- | --- |
| `T1-oix-name-order` | pydsge safe runtime or source inspector | name-index badge only |
| `T2-solved-state-manifest` | solved model/source-state extractor | unlocks observation matrix construction |
| `T3-helper-expansion` | helper resolver with lag/lead policy | upgrades helper rows from documentation to executable map |
| `T4-gzspread-lead-policy` | transition/expectation semantics inspector | resolves lead-dependent observable |
| `T5-covariance-role-split` | covariance badge builder | separates shock, measurement, and filter covariances |
| `T6-obc-runtime-inspector` | OBC runtime/source inspector | unlocks policy-regime likelihood boundary |
| `T7-filter-smoke` | allowed pydsge/lossless state-space execution | only after T1-T6 |

## Stop Reasonableness

Stopping is invalid because the run has not reached 300 operations or timeout, and safe non-runtime
frontier remains in banking, household, real-side, Dynare, and chapter integration nodes.
