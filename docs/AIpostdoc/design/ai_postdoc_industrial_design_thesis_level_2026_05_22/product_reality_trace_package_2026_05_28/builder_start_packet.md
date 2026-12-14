# Builder Start Packet

## Unit Contract

Create first-sprint module/function/test rows for the behavior shown in:

```text
trace_id=TRACE-V5-001
```

Every row must name module, function, input, output, test, acceptance, non-MVP exclusion, and source
command/API/event/object/version linkage.

These rows are proposed first-sprint design targets. They do not claim that files or tests exist.

## First-Sprint Rows

| row | trace linkage | module | function | input | output | test | acceptance | non-MVP exclusion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S1-TRACE-01 | `TRACE-V5-001`; `CMD-V5-001`; `API-V5-admit_task-001`; `EVT-V5-001`; `OC-V5-001@v1` | `contracts.py` | `admit_task(payload) -> ObjectiveContract` | lane, artifact path, target, reader, required delta, non-claims | `OC-V5-001@v1` or `WRONG_LANE_OR_FORBIDDEN_TARGET` | `tests/test_contracts.py::test_admit_task_blocks_forbidden_target` | valid industrial-design objective creates active contract; forbidden readiness target fails | multi-user auth, web UI |
| S1-TRACE-02 | `TRACE-V5-001`; `CMD-V5-002`; `API-V5-add_defect-001`; `EVT-V5-002`; `DR-V5-001@v1` | `defect_response.py` | `add_defect(objective_id, payload) -> DefectResponse` | active objective plus defect-to-product fields | versioned `DefectResponse` with missing-lineage fields visible | `tests/test_defect_response.py::test_add_defect_records_missing_lineage_fields` | defect row can be evaluated and shows missing fields | automatic defect mining |
| S1-TRACE-03 | `TRACE-V5-001`; `CMD-V5-004`; `API-V5-evaluate_step-001`; `EVT-V5-003`; `SV-V5-001@v1` | `diagnostics.py` | `evaluate_step(object_ref, diagnostic_target) -> StepVerdict` | `DR-V5-001@v1` | `BLOCK_WITH_SAME_ARTIFACT_REPAIR` with repair target | `tests/test_trace_lineage.py::test_missing_lineage_blocks_advancement` | missing API/event/builder refs block review and thesis generation | ML quality scoring |
| S1-TRACE-04 | `TRACE-V5-001`; `CMD-V5-005`; `API-V5-repair_defect-001`; `EVT-V5-004`; `DR-V5-001@v2` | `defect_response.py` | `repair_defect(object_ref, patch) -> DefectResponse` | `DR-V5-001@v1` plus patch fields | `DR-V5-001@v2` with previous version link | `tests/test_defect_response.py::test_repair_creates_new_version_same_object` | repair updates same object and preserves lineage | collaborative editing |
| S1-TRACE-05 | `TRACE-V5-001`; `CMD-V5-006`; `API-V5-evaluate_step-002`; `EVT-V5-005`; `SV-V5-002@v1` | `diagnostics.py` | `evaluate_step(object_ref, diagnostic_target) -> StepVerdict` | `DR-V5-001@v2` | `PASS` with `advancement_allowed=true` | `tests/test_trace_lineage.py::test_repaired_lineage_passes` | repaired row unlocks review but not readiness claims | theorem/model correctness |
| S1-TRACE-06 | `TRACE-V5-001`; `CMD-V5-007`; `API-V5-route_review-001`; `EVT-V5-006`; `RV-V5-001@v1` | `review_router.py` | `route_review(target, artifact_set, basis) -> ReviewEvent` | review target, package artifacts, `SV-V5-002@v1` | scoped `ReviewEvent` with blocked claims | `tests/test_review_router.py::test_review_scope_blocks_readiness_transfer` | accepted package review cannot become implementation readiness | Claude orchestration service |
| S1-TRACE-07 | `TRACE-V5-001`; `CMD-V5-008`; `API-V5-record_frontier-001`; `EVT-V5-007`; `FI-V5-001@v1` | `frontier_queue.py` | `record_frontier(review_event, routes) -> FrontierItem` | `RV-V5-001@v1`, accept route, block route | open `FrontierItem` with blocked actions | `tests/test_frontier_queue.py::test_frontier_requires_accept_and_block_routes` | frontier records both routes and blocks broad rewrite | distributed queue |
| S1-TRACE-08 | `TRACE-V5-001`; `CMD-V5-009`; `API-V5-resume_frontier-001`; `EVT-V5-008`; `FI-V5-001@v1` | `persistence.py` | `resume_frontier(trace_id) -> FrontierItem` | manifest and event log through `EVT-V5-007` | resumed `FI-V5-001@v1` | `tests/test_persistence.py::test_resume_frontier_blocks_broad_restart` | outage resume returns same frontier, not broad rewrite | database backend |
| S1-TRACE-09 | `TRACE-V5-001`; `CMD-V5-003`; `API-V5-board_show-001`; `EVT-V5-002`; `DR-V5-001@v1` | `cli.py` | `render_product_response_board(trace_id) -> str` | active trace ID | terminal board with row status, missing fields, next/blocked actions | `tests/test_cli.py::test_board_show_displays_blocked_actions` | user sees visible state and cannot miss blocked action | rich TUI/editor panel |

## First Function And First Test

First function:

```text
contracts.py::admit_task(payload) -> ObjectiveContract
```

First test:

```text
tests/test_contracts.py::test_admit_task_blocks_forbidden_target
```

Rationale:

The first function establishes the lane/target/non-claim contract. Without it, later defect rows
can be created in the wrong lane or promoted to readiness claims.

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Contract admission row present | PASS |
| Defect addition row present | PASS |
| Step evaluation rows present | PASS |
| Same-artifact repair row present | PASS |
| Review routing row present | PASS |
| Frontier persistence row present | PASS |
| Frontier resume row present | PASS |
| CLI display row present | PASS |
| Every row has module/function/input/output/test/acceptance/non-MVP exclusion | PASS |
| Every row resolves to trace command/API/event/object/version | PASS |
| First function and first test identifiable | PASS |
| Implementation readiness claimed | PASS: no |

## Same-Artifact Repair Log

```text
No repair required. The packet gives module/function/test rows for the trace behavior while
preserving non-MVP exclusions.
```

## Final Verdict

```text
PASS
```
