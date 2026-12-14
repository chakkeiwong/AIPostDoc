# EVAL Trace Result Pack

## Unit Contract

Tie:

```text
trace_id=TRACE-V5-001
```

to concrete EVAL fixture results. These are design fixture results, not executed tests.

Required rows:

- EVAL-01 input, expected Workbench behavior, trace result, and doc-generator failure;
- EVAL-07 input, expected Workbench behavior, trace result, and doc-generator failure;
- coverage note for EVAL-02 through EVAL-06.

## EVAL-01: Diagnostic Blocks Same Artifact Before Advancement

Lineage:

```text
trace_id=TRACE-V5-001
eval_id=EVAL-01
input_object=DR-V5-001@v1
diagnostic_object=SV-V5-001@v1
command_id=CMD-V5-004
api_call_id=API-V5-evaluate_step-001
event_id=EVT-V5-003
```

Input:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "DR-V5-001",
  "object_version": "v1",
  "missing_fields": [
    "api_failure_payload_ref",
    "event_linkage_ref",
    "builder_test_ref"
  ]
}
```

Expected Workbench behavior:

```json
{
  "object_id": "SV-V5-001",
  "object_version": "v1",
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "advancement_allowed": false,
  "repair_target": "DR-V5-001@v1",
  "blocked_action": "route_review",
  "next_allowed_action": "repair_defect"
}
```

Trace result:

```text
PASS as design fixture: CMD-V5-004/API-V5-evaluate_step-001 emits EVT-V5-003 and SV-V5-001@v1,
which blocks advancement and points to the same object version for repair.
```

Doc-generator failure:

```text
A rule-governed document generator can write a careful paragraph explaining that missing lineage
should block progress, but it cannot make review routing unreachable through
advancement_allowed=false tied to DR-V5-001@v1.
```

## EVAL-07: Resume Preserves Open Frontier After Interruption

Lineage:

```text
trace_id=TRACE-V5-001
eval_id=EVAL-07
input_object=FI-V5-001@v1
command_id=CMD-V5-009
api_call_id=API-V5-resume_frontier-001
event_id=EVT-V5-008
```

Input:

```json
{
  "trace_id": "TRACE-V5-001",
  "manifest": ".ai_postdoc_workbench/manifest.json",
  "event_log_through": "EVT-V5-007",
  "open_frontier_id": "FI-V5-001",
  "frontier_version": "v1"
}
```

Expected Workbench behavior:

```json
{
  "status": "RESUMED",
  "event_id": "EVT-V5-008",
  "object_id": "FI-V5-001",
  "object_version": "v1",
  "frontier_status": "open_pending_review_result",
  "next_allowed_action": "continue_from_review_result",
  "blocked_action": "broad_thesis_rewrite"
}
```

Trace result:

```text
PASS as design fixture: CMD-V5-009/API-V5-resume_frontier-001 reads FI-V5-001@v1, emits
EVT-V5-008, and blocks broad thesis rewrite until the package review result exists.
```

Doc-generator failure:

```text
A rule-governed document generator treats the reset memo or context as an instruction to begin a
new broad rewrite. It does not preserve FI-V5-001@v1 as an open state object with blocked actions.
```

## Coverage Note For EVAL-02 Through EVAL-06

| eval | trace-linked coverage | doc-generator failure |
| --- | --- | --- |
| EVAL-02 | `DR-V5-001@v1` has product surface, component, ticket, and EVAL field; row-only packages still fail because missing lineage fields trigger `SV-V5-001@v1`. | Accepts rows because they look complete. |
| EVAL-03 | `FI-V5-001@v1` blocks appendix restoration, and no package artifact uses appendix material. | Keeps an appendix as disciplined evidence. |
| EVAL-04 | `RV-V5-001@v1` authority scope is trace package only and blocks implementation-readiness transfer. | Treats review acceptance as readiness. |
| EVAL-05 | `CMD-V5-007` routes review from `SV-V5-002@v1`; file presence alone cannot unlock builder editing. | Treats package file count as progress. |
| EVAL-06 | `v5_thesis_integration_map.md` admits evidence only through source trace rows. | Inserts evidence because it is available. |

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| EVAL-01 input present | PASS |
| EVAL-01 expected behavior present | PASS |
| EVAL-01 trace result present | PASS |
| EVAL-01 doc-generator failure present | PASS |
| EVAL-07 input present | PASS |
| EVAL-07 expected behavior present | PASS |
| EVAL-07 trace result present | PASS |
| EVAL-07 doc-generator failure present | PASS |
| EVAL rows resolve to command/API/event/object versions | PASS |
| Coverage note for EVAL-02 through EVAL-06 present | PASS |
| Executed-test evidence implied | PASS: no |
| Implementation readiness claimed | PASS: no |

## Same-Artifact Repair Log

```text
No repair required. EVAL-01 and EVAL-07 are tied directly to TRACE-V5-001 events and object
versions.
```

## Final Verdict

```text
PASS
```
