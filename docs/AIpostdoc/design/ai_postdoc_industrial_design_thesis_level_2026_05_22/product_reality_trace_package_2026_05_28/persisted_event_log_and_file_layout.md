# Persisted Event Log And File Layout

## Unit Contract

Specify repository-local persistence for:

```text
trace_id=TRACE-V5-001
```

The layout must preserve object versions, append-only events, cross-object linkage, and resume
behavior. This is a design target, not an existing persistence implementation.

## File Layout

```text
.ai_postdoc_workbench/
  manifest.json
  event_log.jsonl
  objective_contracts/
    OC-V5-001.v1.json
  defect_responses/
    DR-V5-001.v1.json
    DR-V5-001.v2.json
  step_verdicts/
    SV-V5-001.v1.json
    SV-V5-002.v1.json
  reviews/
    RV-V5-001.v1.json
  frontiers/
    FI-V5-001.v1.json
```

## Manifest

```json
{
  "trace_id": "TRACE-V5-001",
  "schema_version": "workbench-trace-v1",
  "latest_event_id": "EVT-V5-008",
  "latest_object_versions": {
    "OC-V5-001": "v1",
    "DR-V5-001": "v2",
    "SV-V5-001": "v1",
    "SV-V5-002": "v1",
    "RV-V5-001": "v1",
    "FI-V5-001": "v1"
  },
  "open_frontier_id": "FI-V5-001"
}
```

## Append-Only Event Log

Each row links command ID, API call ID, object ID, object version, and previous event ID.

```json
{"trace_id":"TRACE-V5-001","event_id":"EVT-V5-001","previous_event_id":null,"command_id":"CMD-V5-001","api_call_id":"API-V5-admit_task-001","event_type":"objective_created","object_id":"OC-V5-001","object_version":"v1","path":".ai_postdoc_workbench/objective_contracts/OC-V5-001.v1.json"}
{"trace_id":"TRACE-V5-001","event_id":"EVT-V5-002","previous_event_id":"EVT-V5-001","command_id":"CMD-V5-002","api_call_id":"API-V5-add_defect-001","event_type":"defect_created","object_id":"DR-V5-001","object_version":"v1","path":".ai_postdoc_workbench/defect_responses/DR-V5-001.v1.json"}
{"trace_id":"TRACE-V5-001","event_id":"EVT-V5-003","previous_event_id":"EVT-V5-002","command_id":"CMD-V5-004","api_call_id":"API-V5-evaluate_step-001","event_type":"step_blocked","object_id":"SV-V5-001","object_version":"v1","evaluated_object_id":"DR-V5-001","evaluated_object_version":"v1","path":".ai_postdoc_workbench/step_verdicts/SV-V5-001.v1.json"}
{"trace_id":"TRACE-V5-001","event_id":"EVT-V5-004","previous_event_id":"EVT-V5-003","command_id":"CMD-V5-005","api_call_id":"API-V5-repair_defect-001","event_type":"defect_repaired","object_id":"DR-V5-001","before_version":"v1","object_version":"v2","path":".ai_postdoc_workbench/defect_responses/DR-V5-001.v2.json"}
{"trace_id":"TRACE-V5-001","event_id":"EVT-V5-005","previous_event_id":"EVT-V5-004","command_id":"CMD-V5-006","api_call_id":"API-V5-evaluate_step-002","event_type":"step_passed","object_id":"SV-V5-002","object_version":"v1","evaluated_object_id":"DR-V5-001","evaluated_object_version":"v2","path":".ai_postdoc_workbench/step_verdicts/SV-V5-002.v1.json"}
{"trace_id":"TRACE-V5-001","event_id":"EVT-V5-006","previous_event_id":"EVT-V5-005","command_id":"CMD-V5-007","api_call_id":"API-V5-route_review-001","event_type":"review_routed","object_id":"RV-V5-001","object_version":"v1","basis_step_verdict":"SV-V5-002@v1","path":".ai_postdoc_workbench/reviews/RV-V5-001.v1.json"}
{"trace_id":"TRACE-V5-001","event_id":"EVT-V5-007","previous_event_id":"EVT-V5-006","command_id":"CMD-V5-008","api_call_id":"API-V5-record_frontier-001","event_type":"frontier_recorded","object_id":"FI-V5-001","object_version":"v1","review_event_id":"RV-V5-001","path":".ai_postdoc_workbench/frontiers/FI-V5-001.v1.json"}
{"trace_id":"TRACE-V5-001","event_id":"EVT-V5-008","previous_event_id":"EVT-V5-007","command_id":"CMD-V5-009","api_call_id":"API-V5-resume_frontier-001","event_type":"frontier_resumed","object_id":"FI-V5-001","object_version":"v1","path":".ai_postdoc_workbench/frontiers/FI-V5-001.v1.json"}
```

## Object Linkage

| object | version | source event | reads | writes / unlocks |
| --- | --- | --- | --- | --- |
| `OC-V5-001` | `v1` | `EVT-V5-001` | none | permits `DR-V5-001@v1` |
| `DR-V5-001` | `v1` | `EVT-V5-002` | `OC-V5-001@v1` | input to `SV-V5-001@v1` |
| `SV-V5-001` | `v1` | `EVT-V5-003` | `DR-V5-001@v1` | blocks review; requires `DR-V5-001` repair |
| `DR-V5-001` | `v2` | `EVT-V5-004` | `DR-V5-001@v1`, `SV-V5-001@v1` | input to `SV-V5-002@v1` |
| `SV-V5-002` | `v1` | `EVT-V5-005` | `DR-V5-001@v2` | unlocks `RV-V5-001@v1` |
| `RV-V5-001` | `v1` | `EVT-V5-006` | `SV-V5-002@v1` | permits frontier recording |
| `FI-V5-001` | `v1` | `EVT-V5-007` | `RV-V5-001@v1` | resumes pending review frontier |

## Resume Behavior

On:

```text
CMD-V5-009 / API-V5-resume_frontier-001
```

the Workbench reads `manifest.json`, confirms `open_frontier_id=FI-V5-001`, loads
`.ai_postdoc_workbench/frontiers/FI-V5-001.v1.json`, then checks that `EVT-V5-007` is the frontier
record event and `RV-V5-001@v1` is still the review source.

Expected resume result:

```json
{
  "trace_id": "TRACE-V5-001",
  "event_id": "EVT-V5-008",
  "frontier_id": "FI-V5-001",
  "frontier_version": "v1",
  "status": "open_pending_review_result",
  "next_allowed_action": "continue_from_review_result",
  "blocked_action": "broad_thesis_rewrite"
}
```

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| JSON file layout present | PASS |
| IDs and version fields present | PASS |
| Append-only `event_log.jsonl` entries present | PASS |
| Previous-event ordering present | PASS |
| Object linkage across OC/DR/SV/RV/FI present | PASS |
| Resume behavior present | PASS |
| Event rows resolve to transcript/API/state/EVAL/builder rows | PASS |
| Appendix restored | PASS: no |
| Implementation readiness claimed | PASS: no |

## Same-Artifact Repair Log

```text
No repair required. The persistence fixture includes ordered events, object paths, version lineage,
and resume behavior.
```

## Final Verdict

```text
PASS
```
