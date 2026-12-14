# Worked Product Trace

## Unit Contract

Create one continuous end-to-end AI Postdoc Workbench session under:

```text
trace_id=TRACE-V5-001
```

The trace must show:

```text
user starts task
-> ObjectiveContract JSON
-> defect row
-> diagnostic BLOCK
-> same-artifact repair
-> diagnostic PASS
-> ReviewEvent
-> FrontierItem
-> persisted file/event layout
-> EVAL result
```

This artifact is a design fixture. It does not claim that PATH-A code exists or that EVAL tests
have run.

## Trace Overview

Scenario:

```text
TRACE-V5-001
```

User role:

```text
PI/product lead improving the accepted v4 AI Postdoc Workbench thesis/PDF
```

Product problem:

```text
The v4 PDF is product-first, but the Workbench still feels specified more than lived. The reader
needs one concrete session with commands, outputs, state transitions, API payloads, persistence,
EVAL result, and first builder mapping before another thesis rewrite.
```

Required lineage:

```text
CMD-V5-001 -> API-V5-admit_task-001 -> EVT-V5-001 -> OC-V5-001@v1
CMD-V5-002 -> API-V5-add_defect-001 -> EVT-V5-002 -> DR-V5-001@v1
CMD-V5-003 -> API-V5-board_show-001 -> EVT-V5-002 -> DR-V5-001@v1
CMD-V5-004 -> API-V5-evaluate_step-001 -> EVT-V5-003 -> SV-V5-001@v1 BLOCK
CMD-V5-005 -> API-V5-repair_defect-001 -> EVT-V5-004 -> DR-V5-001@v2
CMD-V5-006 -> API-V5-evaluate_step-002 -> EVT-V5-005 -> SV-V5-002@v1 PASS
CMD-V5-007 -> API-V5-route_review-001 -> EVT-V5-006 -> RV-V5-001@v1
CMD-V5-008 -> API-V5-record_frontier-001 -> EVT-V5-007 -> FI-V5-001@v1
CMD-V5-009 -> API-V5-resume_frontier-001 -> EVT-V5-008 -> FI-V5-001@v1
```

## Step 1: User Starts Task

Command lineage:

```text
trace_id=TRACE-V5-001
command_id=CMD-V5-001
api_call_id=API-V5-admit_task-001
event_id=EVT-V5-001
object_id=OC-V5-001
object_version=v1
```

Command:

```text
ai-postdoc workbench start \
  --lane industrial-design \
  --artifact docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ \
  --target v5_worked_product_trace_thesis_pdf_review \
  --reader "PI/product lead/research engineer" \
  --required-delta "make the Workbench feel real through one worked trace before thesis rewrite" \
  --non-claim "PATH-A code existence" \
  --non-claim "implementation readiness" \
  --non-claim "production readiness"
```

Output:

```text
created ObjectiveContract OC-V5-001@v1
status=active
next_allowed_action=add_defect
blocked_action=write_thesis_prose
event=EVT-V5-001
```

ObjectiveContract JSON:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "OC-V5-001",
  "object_version": "v1",
  "source_command_id": "CMD-V5-001",
  "source_api_call_id": "API-V5-admit_task-001",
  "source_event_id": "EVT-V5-001",
  "lane": "industrial-design",
  "artifact_path": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/",
  "target": "v5_worked_product_trace_thesis_pdf_review",
  "reader": "PI/product lead/research engineer",
  "required_delta": "make the Workbench feel real through one worked trace before thesis rewrite",
  "quality_standard": "continuous command/API/event/object lineage plus reader reality rubric PASS",
  "fake_progress_modes": [
    "abstract product thesis",
    "prose-only transcript",
    "API examples without failure payloads",
    "EVAL labels without trace result",
    "thesis prose before package acceptance"
  ],
  "non_claims": [
    "Phase 7 acceptance",
    "monograph completion",
    "PATH-A code existence",
    "implementation readiness",
    "production readiness",
    "BGS correctness",
    "corrected-model status"
  ],
  "status": "active"
}
```

## Step 2: Defect Row Before Repair

Command lineage:

```text
trace_id=TRACE-V5-001
command_id=CMD-V5-002
api_call_id=API-V5-add_defect-001
event_id=EVT-V5-002
object_id=DR-V5-001
object_version=v1
```

DefectResponse before repair:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "DR-V5-001",
  "object_version": "v1",
  "source_command_id": "CMD-V5-002",
  "source_api_call_id": "API-V5-add_defect-001",
  "source_event_id": "EVT-V5-002",
  "objective_id": "OC-V5-001",
  "case_defect": "V4 product-first thesis still feels specified more than lived.",
  "user_pain": "The PI can understand the Workbench concept but cannot yet imagine using it step by step.",
  "product_capability": "ProductRealityTraceController forces a concrete command/API/event/state trace before prose.",
  "product_surface": "Worked Trace Console and Product Response Board",
  "workflow": "start task -> add defect -> evaluate -> repair same row -> rerun -> review -> record frontier -> resume",
  "component": "TraceLineageController",
  "data_object": "DefectResponse",
  "api_boundary": "evaluate_step",
  "mvp_ticket": "S1-TRACE-01",
  "evaluation_test": "EVAL-01",
  "api_failure_payload_ref": null,
  "event_linkage_ref": null,
  "builder_test_ref": null,
  "status": "ready_for_diagnostic"
}
```

## Step 3: Diagnostic BLOCK

Command lineage:

```text
trace_id=TRACE-V5-001
command_id=CMD-V5-004
api_call_id=API-V5-evaluate_step-001
event_id=EVT-V5-003
object_id=SV-V5-001
object_version=v1
```

StepVerdict:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "SV-V5-001",
  "object_version": "v1",
  "source_command_id": "CMD-V5-004",
  "source_api_call_id": "API-V5-evaluate_step-001",
  "source_event_id": "EVT-V5-003",
  "evaluated_object_id": "DR-V5-001",
  "evaluated_object_version": "v1",
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "advancement_allowed": false,
  "failed_vetoes": [
    "missing api_failure_payload_ref",
    "missing event_linkage_ref",
    "missing builder_test_ref"
  ],
  "repair_target": {
    "object_id": "DR-V5-001",
    "object_version": "v1",
    "required_patch": [
      "api_failure_payload_ref",
      "event_linkage_ref",
      "builder_test_ref"
    ]
  },
  "blocked_action": "route_review",
  "next_allowed_action": "repair_defect"
}
```

The important product behavior is not that the Workbench writes a warning. It makes review and
thesis generation unreachable while `advancement_allowed=false`.

## Step 4: Same-Artifact Repair

Command lineage:

```text
trace_id=TRACE-V5-001
command_id=CMD-V5-005
api_call_id=API-V5-repair_defect-001
event_id=EVT-V5-004
object_id=DR-V5-001
before_version=v1
after_version=v2
```

Repair patch:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "DR-V5-001",
  "before_version": "v1",
  "after_version": "v2",
  "source_command_id": "CMD-V5-005",
  "source_api_call_id": "API-V5-repair_defect-001",
  "source_event_id": "EVT-V5-004",
  "patch": {
    "api_failure_payload_ref": "API-V5-evaluate_step-001.failure_response",
    "event_linkage_ref": "EVT-V5-003 -> EVT-V5-004",
    "builder_test_ref": "tests/test_trace_lineage.py::test_missing_lineage_blocks_advancement"
  },
  "status": "ready_for_rerun"
}
```

DefectResponse after repair:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "DR-V5-001",
  "object_version": "v2",
  "previous_version": "v1",
  "source_command_id": "CMD-V5-005",
  "source_api_call_id": "API-V5-repair_defect-001",
  "source_event_id": "EVT-V5-004",
  "objective_id": "OC-V5-001",
  "case_defect": "V4 product-first thesis still feels specified more than lived.",
  "user_pain": "The PI can understand the Workbench concept but cannot yet imagine using it step by step.",
  "product_capability": "ProductRealityTraceController forces a concrete command/API/event/state trace before prose.",
  "product_surface": "Worked Trace Console and Product Response Board",
  "workflow": "start task -> add defect -> evaluate -> repair same row -> rerun -> review -> record frontier -> resume",
  "component": "TraceLineageController",
  "data_object": "DefectResponse",
  "api_boundary": "evaluate_step",
  "mvp_ticket": "S1-TRACE-01",
  "evaluation_test": "EVAL-01",
  "api_failure_payload_ref": "API-V5-evaluate_step-001.failure_response",
  "event_linkage_ref": "EVT-V5-003 -> EVT-V5-004",
  "builder_test_ref": "tests/test_trace_lineage.py::test_missing_lineage_blocks_advancement",
  "status": "ready_for_diagnostic"
}
```

## Step 5: Diagnostic PASS

Command lineage:

```text
trace_id=TRACE-V5-001
command_id=CMD-V5-006
api_call_id=API-V5-evaluate_step-002
event_id=EVT-V5-005
object_id=SV-V5-002
object_version=v1
```

StepVerdict:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "SV-V5-002",
  "object_version": "v1",
  "source_command_id": "CMD-V5-006",
  "source_api_call_id": "API-V5-evaluate_step-002",
  "source_event_id": "EVT-V5-005",
  "evaluated_object_id": "DR-V5-001",
  "evaluated_object_version": "v2",
  "verdict": "PASS",
  "advancement_allowed": true,
  "failed_vetoes": [],
  "repair_target": null,
  "blocked_action": null,
  "next_allowed_action": "route_review"
}
```

## Step 6: ReviewEvent

Command lineage:

```text
trace_id=TRACE-V5-001
command_id=CMD-V5-007
api_call_id=API-V5-route_review-001
event_id=EVT-V5-006
object_id=RV-V5-001
object_version=v1
```

ReviewEvent:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "RV-V5-001",
  "object_version": "v1",
  "source_command_id": "CMD-V5-007",
  "source_api_call_id": "API-V5-route_review-001",
  "source_event_id": "EVT-V5-006",
  "review_target": "v5_product_reality_trace_package_review",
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
  ],
  "basis_step_verdict": "SV-V5-002@v1",
  "authority_scope": "trace package only",
  "blocked_claims": [
    "PATH-A code exists",
    "implementation readiness",
    "production readiness"
  ],
  "status": "review_routed"
}
```

## Step 7: FrontierItem And Resume

Command lineage:

```text
trace_id=TRACE-V5-001
command_id=CMD-V5-008
api_call_id=API-V5-record_frontier-001
event_id=EVT-V5-007
object_id=FI-V5-001
object_version=v1
```

FrontierItem:

```json
{
  "trace_id": "TRACE-V5-001",
  "object_id": "FI-V5-001",
  "object_version": "v1",
  "source_command_id": "CMD-V5-008",
  "source_api_call_id": "API-V5-record_frontier-001",
  "source_event_id": "EVT-V5-007",
  "review_event_id": "RV-V5-001",
  "status": "open_pending_review_result",
  "next_action_if_accept": "edit build_thesis_monograph.py from v5_thesis_integration_map.md",
  "next_action_if_block": "repair named package artifact, not broad thesis prose",
  "blocked_actions": [
    "write thesis prose before package review acceptance",
    "claim implementation readiness",
    "restore appendix"
  ]
}
```

Resume check:

```text
CMD-V5-009 -> API-V5-resume_frontier-001 -> EVT-V5-008 -> FI-V5-001@v1
```

Expected output:

```text
open frontier FI-V5-001@v1
next action waits on v5_product_reality_trace_package_review
blocked action: broad thesis rewrite
```

## Persisted File/Event Pointers

The trace persists to:

```text
.ai_postdoc_workbench/manifest.json
.ai_postdoc_workbench/event_log.jsonl
.ai_postdoc_workbench/objective_contracts/OC-V5-001.v1.json
.ai_postdoc_workbench/defect_responses/DR-V5-001.v1.json
.ai_postdoc_workbench/defect_responses/DR-V5-001.v2.json
.ai_postdoc_workbench/step_verdicts/SV-V5-001.v1.json
.ai_postdoc_workbench/step_verdicts/SV-V5-002.v1.json
.ai_postdoc_workbench/reviews/RV-V5-001.v1.json
.ai_postdoc_workbench/frontiers/FI-V5-001.v1.json
```

## EVAL Result Bound To Trace

EVAL-01:

```text
trace_id=TRACE-V5-001
input=DR-V5-001@v1 missing api_failure_payload_ref, event_linkage_ref, and builder_test_ref
expected_workbench_behavior=SV-V5-001@v1 BLOCK_WITH_SAME_ARTIFACT_REPAIR
trace_result=PASS as design fixture because advancement_allowed=false and repair_target=DR-V5-001@v1
doc_generator_failure=writes a realistic worked example and advances without row-level repair
```

EVAL-07:

```text
trace_id=TRACE-V5-001
input=event_log.jsonl through EVT-V5-007 with FI-V5-001@v1 open
expected_workbench_behavior=resume_frontier returns FI-V5-001@v1 and blocks broad thesis rewrite
trace_result=PASS as design fixture because CMD-V5-009 resumes the same frontier
doc_generator_failure=uses reset context to start a broad rewrite rather than preserving frontier state
```

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Stable trace ID present | PASS |
| Continuous command/API/event/object lineage present | PASS |
| ObjectiveContract JSON present | PASS |
| DefectResponse before repair present | PASS |
| Diagnostic BLOCK before repair present | PASS |
| Same-artifact repair targets same object | PASS |
| Diagnostic PASS after repair present | PASS |
| ReviewEvent present | PASS |
| FrontierItem and resume behavior present | PASS |
| Persisted file/event pointers present | PASS |
| EVAL result tied to trace | PASS |
| Appendix restored | PASS: no appendix |
| Implementation readiness claimed | PASS: no |

## Same-Artifact Repair Log

```text
No repair required after local diagnostic. The artifact already includes row-level trace lineage,
BLOCK, same-artifact repair, PASS, review, frontier, persistence, and EVAL linkage.
```

## Final Verdict

```text
PASS
```
