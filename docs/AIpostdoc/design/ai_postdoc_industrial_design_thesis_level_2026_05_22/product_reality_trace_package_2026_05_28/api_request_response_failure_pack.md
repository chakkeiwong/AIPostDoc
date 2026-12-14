# API Request/Response/Failure Pack

## Unit Contract

Create exact request, success response, and failure response examples for the seven PATH-A API
calls used by:

```text
trace_id=TRACE-V5-001
```

Each API example must include `api_call_id`, triggering `command_id`, emitted `event_id`, object
IDs, and versions. These are design contracts, not implemented endpoints.

## API: admit_task

Lineage:

```text
trace_id=TRACE-V5-001
api_call_id=API-V5-admit_task-001
command_id=CMD-V5-001
event_id=EVT-V5-001
object_id=OC-V5-001
after_version=v1
```

Request:

```json
{
  "trace_id": "TRACE-V5-001",
  "lane": "industrial-design",
  "artifact_path": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/",
  "target": "v5_worked_product_trace_thesis_pdf_review",
  "reader": "PI/product lead/research engineer",
  "required_delta": "make the Workbench feel real through one worked trace before thesis rewrite",
  "non_claims": ["PATH-A code existence", "implementation readiness", "production readiness"]
}
```

Success response:

```json
{
  "status": "CREATED",
  "event_id": "EVT-V5-001",
  "object": "ObjectiveContract",
  "object_id": "OC-V5-001",
  "object_version": "v1",
  "next_allowed_action": "add_defect",
  "blocked_action": "write_thesis_prose"
}
```

Failure response:

```json
{
  "status": "REJECTED",
  "error_code": "WRONG_LANE_OR_FORBIDDEN_TARGET",
  "failed_vetoes": ["target=implementation_readiness is forbidden in this lane"],
  "event_id": null,
  "object_id": null,
  "next_allowed_action": "repair_objective_contract"
}
```

State read/written:

```text
writes OC-V5-001@v1
```

## API: add_defect

Lineage:

```text
trace_id=TRACE-V5-001
api_call_id=API-V5-add_defect-001
command_id=CMD-V5-002
event_id=EVT-V5-002
object_id=DR-V5-001
after_version=v1
```

Request:

```json
{
  "trace_id": "TRACE-V5-001",
  "objective_id": "OC-V5-001",
  "objective_version": "v1",
  "case_defect": "V4 product-first thesis still feels specified more than lived.",
  "user_pain": "The PI can understand the Workbench concept but cannot yet imagine using it step by step.",
  "product_capability": "ProductRealityTraceController forces a concrete command/API/event/state trace before prose.",
  "product_surface": "Worked Trace Console and Product Response Board",
  "component": "TraceLineageController",
  "data_object": "DefectResponse",
  "api_boundary": "evaluate_step",
  "mvp_ticket": "S1-TRACE-01",
  "evaluation_test": "EVAL-01"
}
```

Success response:

```json
{
  "status": "CREATED",
  "event_id": "EVT-V5-002",
  "object": "DefectResponse",
  "object_id": "DR-V5-001",
  "object_version": "v1",
  "missing_fields": ["api_failure_payload_ref", "event_linkage_ref", "builder_test_ref"],
  "next_allowed_action": "evaluate_step",
  "blocked_action": "route_review"
}
```

Failure response:

```json
{
  "status": "REJECTED",
  "error_code": "OBJECTIVE_NOT_ACTIVE",
  "failed_vetoes": ["objective_id does not resolve to active ObjectiveContract"],
  "event_id": null,
  "next_allowed_action": "resume_or_admit_task"
}
```

State read/written:

```text
reads OC-V5-001@v1; writes DR-V5-001@v1
```

## API: evaluate_step

### Failing Evaluation

Lineage:

```text
trace_id=TRACE-V5-001
api_call_id=API-V5-evaluate_step-001
command_id=CMD-V5-004
event_id=EVT-V5-003
object_id=SV-V5-001
after_version=v1
evaluated_object=DR-V5-001@v1
```

Request:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_type": "DefectResponse",
  "object_id": "DR-V5-001",
  "object_version": "v1",
  "diagnostic_target": "worked_product_trace_row_lineage"
}
```

Success response:

```json
{
  "status": "EVALUATED",
  "event_id": "EVT-V5-003",
  "object": "StepVerdict",
  "object_id": "SV-V5-001",
  "object_version": "v1",
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "advancement_allowed": false,
  "failed_vetoes": [
    "missing api_failure_payload_ref",
    "missing event_linkage_ref",
    "missing builder_test_ref"
  ],
  "repair_target": "DR-V5-001@v1",
  "next_allowed_action": "repair_defect",
  "blocked_action": "route_review"
}
```

Failure response:

```json
{
  "status": "REJECTED",
  "error_code": "OBJECT_VERSION_NOT_FOUND",
  "failed_vetoes": ["DR-V5-001@v99 does not exist"],
  "event_id": null,
  "next_allowed_action": "show_object_versions"
}
```

State read/written:

```text
reads DR-V5-001@v1; writes SV-V5-001@v1
```

### Passing Evaluation

Lineage:

```text
trace_id=TRACE-V5-001
api_call_id=API-V5-evaluate_step-002
command_id=CMD-V5-006
event_id=EVT-V5-005
object_id=SV-V5-002
after_version=v1
evaluated_object=DR-V5-001@v2
```

Request:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_type": "DefectResponse",
  "object_id": "DR-V5-001",
  "object_version": "v2",
  "diagnostic_target": "worked_product_trace_row_lineage"
}
```

Success response:

```json
{
  "status": "EVALUATED",
  "event_id": "EVT-V5-005",
  "object": "StepVerdict",
  "object_id": "SV-V5-002",
  "object_version": "v1",
  "verdict": "PASS",
  "advancement_allowed": true,
  "failed_vetoes": [],
  "repair_target": null,
  "next_allowed_action": "route_review",
  "blocked_action": "claim_implementation_readiness"
}
```

Failure response:

```json
{
  "status": "REJECTED",
  "error_code": "DIAGNOSTIC_TARGET_MISMATCH",
  "failed_vetoes": ["diagnostic target does not apply to object_type"],
  "event_id": null,
  "next_allowed_action": "select_valid_diagnostic"
}
```

State read/written:

```text
reads DR-V5-001@v2; writes SV-V5-002@v1
```

## API: repair_defect

Lineage:

```text
trace_id=TRACE-V5-001
api_call_id=API-V5-repair_defect-001
command_id=CMD-V5-005
event_id=EVT-V5-004
object_id=DR-V5-001
before_version=v1
after_version=v2
```

Request:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "DR-V5-001",
  "object_version": "v1",
  "basis_step_verdict": "SV-V5-001@v1",
  "patch": {
    "api_failure_payload_ref": "API-V5-evaluate_step-001.failure_response",
    "event_linkage_ref": "EVT-V5-003 -> EVT-V5-004",
    "builder_test_ref": "tests/test_trace_lineage.py::test_missing_lineage_blocks_advancement"
  }
}
```

Success response:

```json
{
  "status": "UPDATED",
  "event_id": "EVT-V5-004",
  "object": "DefectResponse",
  "object_id": "DR-V5-001",
  "before_version": "v1",
  "after_version": "v2",
  "next_allowed_action": "evaluate_step",
  "blocked_action": "edit_thesis_without_rerun"
}
```

Failure response:

```json
{
  "status": "REJECTED",
  "error_code": "REPAIR_TARGET_MISMATCH",
  "failed_vetoes": ["patch target does not match SV-V5-001@v1 repair_target"],
  "event_id": null,
  "next_allowed_action": "repair_same_artifact"
}
```

State read/written:

```text
reads DR-V5-001@v1 and SV-V5-001@v1; writes DR-V5-001@v2
```

## API: route_review

Lineage:

```text
trace_id=TRACE-V5-001
api_call_id=API-V5-route_review-001
command_id=CMD-V5-007
event_id=EVT-V5-006
object_id=RV-V5-001
after_version=v1
```

Request:

```json
{
  "trace_id": "TRACE-V5-001",
  "review_target": "v5_product_reality_trace_package_review",
  "basis_step_verdict": "SV-V5-002@v1",
  "artifact_set": [
    "worked_product_trace.md",
    "cli_ui_transcript_pack.md",
    "state_transition_fixture_pack.md",
    "api_request_response_failure_pack.md",
    "persisted_event_log_and_file_layout.md",
    "eval_trace_result_pack.md",
    "builder_start_packet.md",
    "reader_reality_rubric.md",
    "v5_thesis_integration_map.md",
    "v5_pdf_comparison_rubric.md"
  ]
}
```

Success response:

```json
{
  "status": "ROUTED",
  "event_id": "EVT-V5-006",
  "object": "ReviewEvent",
  "object_id": "RV-V5-001",
  "object_version": "v1",
  "authority_scope": "trace package only",
  "blocked_claims": ["PATH-A code exists", "implementation readiness", "production readiness"],
  "next_allowed_action": "record_frontier"
}
```

Failure response:

```json
{
  "status": "REJECTED",
  "error_code": "UNPASSED_STEP_VERDICT",
  "failed_vetoes": ["basis_step_verdict advancement_allowed=false"],
  "event_id": null,
  "next_allowed_action": "repair_and_rerun_diagnostic"
}
```

State read/written:

```text
reads SV-V5-002@v1; writes RV-V5-001@v1
```

## API: record_frontier

Lineage:

```text
trace_id=TRACE-V5-001
api_call_id=API-V5-record_frontier-001
command_id=CMD-V5-008
event_id=EVT-V5-007
object_id=FI-V5-001
after_version=v1
```

Request:

```json
{
  "trace_id": "TRACE-V5-001",
  "review_event_id": "RV-V5-001",
  "review_event_version": "v1",
  "next_action_if_accept": "edit build_thesis_monograph.py from v5_thesis_integration_map.md",
  "next_action_if_block": "repair named package artifact",
  "blocked_actions": [
    "write thesis prose before package review acceptance",
    "restore appendix",
    "claim implementation readiness"
  ]
}
```

Success response:

```json
{
  "status": "CREATED",
  "event_id": "EVT-V5-007",
  "object": "FrontierItem",
  "object_id": "FI-V5-001",
  "object_version": "v1",
  "frontier_status": "open_pending_review_result",
  "next_allowed_action": "resume_frontier"
}
```

Failure response:

```json
{
  "status": "REJECTED",
  "error_code": "MISSING_REPAIR_ROUTE",
  "failed_vetoes": ["next_action_if_block is required"],
  "event_id": null,
  "next_allowed_action": "add_frontier_repair_route"
}
```

State read/written:

```text
reads RV-V5-001@v1; writes FI-V5-001@v1
```

## API: resume_frontier

Lineage:

```text
trace_id=TRACE-V5-001
api_call_id=API-V5-resume_frontier-001
command_id=CMD-V5-009
event_id=EVT-V5-008
object_id=FI-V5-001
object_version=v1
```

Request:

```json
{
  "trace_id": "TRACE-V5-001",
  "frontier_id": "FI-V5-001",
  "frontier_version": "v1"
}
```

Success response:

```json
{
  "status": "RESUMED",
  "event_id": "EVT-V5-008",
  "object": "FrontierItem",
  "object_id": "FI-V5-001",
  "object_version": "v1",
  "frontier_status": "open_pending_review_result",
  "next_allowed_action": "continue_from_review_result",
  "blocked_action": "broad_thesis_rewrite"
}
```

Failure response:

```json
{
  "status": "REJECTED",
  "error_code": "FRONTIER_CLOSED_OR_MISSING",
  "failed_vetoes": ["no open frontier for trace_id=TRACE-V5-001"],
  "event_id": null,
  "next_allowed_action": "inspect_event_log"
}
```

State read/written:

```text
reads FI-V5-001@v1; writes resume event EVT-V5-008
```

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| `admit_task` request/success/failure present | PASS |
| `add_defect` request/success/failure present | PASS |
| `evaluate_step` request/success/failure present | PASS |
| `repair_defect` request/success/failure present | PASS |
| `route_review` request/success/failure present | PASS |
| `record_frontier` request/success/failure present | PASS |
| `resume_frontier` request/success/failure present | PASS |
| Every API has command, event, object, and version lineage | PASS |
| API sequence is coherent with `TRACE-V5-001` | PASS |
| Payloads are JSON-like, not prose summaries | PASS |
| Appendix restored | PASS: no |
| Implementation readiness claimed | PASS: no |

## Same-Artifact Repair Log

```text
No repair required. The pack includes exact request, success response, and failure response for all
seven required APIs.
```

## Final Verdict

```text
PASS
```
