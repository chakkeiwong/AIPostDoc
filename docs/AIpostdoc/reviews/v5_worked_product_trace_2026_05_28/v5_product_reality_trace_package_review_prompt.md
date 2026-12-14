# V5 Product Reality Trace Package Review Prompt

First line must be exactly:

```text
ACCEPT
```

or

```text
BLOCK
```

Review target:

```text
v5_product_reality_trace_package_review
```

Package under review:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_reality_trace_package_2026_05_28/
```

Artifacts:

```text
worked_product_trace.md
cli_ui_transcript_pack.md
state_transition_fixture_pack.md
api_request_response_failure_pack.md
persisted_event_log_and_file_layout.md
eval_trace_result_pack.md
builder_start_packet.md
reader_reality_rubric.md
v5_thesis_integration_map.md
v5_pdf_comparison_rubric.md
```

Question:

Does this package make the AI Postdoc Workbench feel real enough to drive a stronger
reader-facing industrial design thesis/PDF, without claiming implementation readiness or PATH-A
code existence?

Acceptance requires:

- one continuous `TRACE-V5-001` session;
- command/output/visible-state/next-action/blocked-action transcript;
- before/after state transitions;
- API request, success response, and failure response examples;
- persisted `event_log.jsonl` and file layout;
- trace-linked EVAL-01 and EVAL-07 results;
- builder-start packet with first module/function/test;
- reader reality rubric with veto authority;
- thesis integration map that avoids package dumping and appendix restoration;
- explicit non-claims.

Block if the package is still abstract, disconnected, prose-simulated, missing object/version/event
lineage, missing failure payloads, missing before/after state, unable to tell a builder the first
function/test, or implies implementation readiness.

## Embedded Package Inspection

### Continuous Trace

```text
TRACE-V5-001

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

### Transcript Sample

```text
CMD-V5-001:
command=ai-postdoc workbench start --lane industrial-design --artifact docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ --target v5_worked_product_trace_thesis_pdf_review
output=created ObjectiveContract OC-V5-001@v1; status=active; event=EVT-V5-001
visible_state=active objective panel shows lane, target, reader, required delta, non-claims
next_allowed_action=add_defect
blocked_action=write_thesis_prose

CMD-V5-004:
command=ai-postdoc workbench step evaluate --object DR-V5-001@v1
output=verdict=BLOCK_WITH_SAME_ARTIFACT_REPAIR; advancement_allowed=false; repair_target=DR-V5-001@v1
visible_state=StepVerdict panel shows red blocked state and same artifact row as repair target
next_allowed_action=repair_defect DR-V5-001@v1
blocked_action=route_review, generate_thesis, record_acceptance

CMD-V5-006:
command=ai-postdoc workbench step evaluate --object DR-V5-001@v2
output=verdict=PASS; advancement_allowed=true; failed_vetoes=[]; next_allowed_action=route_review; event=EVT-V5-005
visible_state=StepVerdict panel turns green and links to repaired object version
next_allowed_action=route_review
blocked_action=claim_implementation_readiness

CMD-V5-009:
command=ai-postdoc workbench frontier resume --trace TRACE-V5-001
output=resumed FI-V5-001@v1; next_action waits on package review; blocked_action=broad_thesis_rewrite
visible_state=resume panel restores open frontier with source review, object versions, and blocked actions
next_allowed_action=continue_from_review_result
blocked_action=restart_from_old_v4_context
```

### State Transitions

```text
ObjectiveContract:
absent -> OC-V5-001@v1 through CMD-V5-001/API-V5-admit_task-001/EVT-V5-001.
Forbidden transition: absent -> active with target=implementation_readiness.

DefectResponse:
DR-V5-001@v1 missing api_failure_payload_ref, event_linkage_ref, builder_test_ref
-> DR-V5-001@v2 with those fields filled through CMD-V5-005/API-V5-repair_defect-001/EVT-V5-004.
Forbidden transition: DR-V5-001@v1 BLOCK -> route_review.

StepVerdict:
SV-V5-001@v1 BLOCK for DR-V5-001@v1
-> SV-V5-002@v1 PASS for DR-V5-001@v2.
Forbidden transition: SV-V5-001@v1 BLOCK -> generate_thesis.

ReviewEvent:
absent -> RV-V5-001@v1 with target=v5_product_reality_trace_package_review and authority_scope=trace package only.
Forbidden transition: RV-V5-001 ACCEPT -> implementation_readiness.

FrontierItem:
absent -> FI-V5-001@v1 with status=open_pending_review_result.
Forbidden transition: open_pending_review_result -> broad_rewrite.
```

### API Pack

Seven APIs have request, success response, and failure response examples:

```text
admit_task
add_defect
evaluate_step
repair_defect
route_review
record_frontier
resume_frontier
```

Failure payload examples include:

```text
WRONG_LANE_OR_FORBIDDEN_TARGET
OBJECTIVE_NOT_ACTIVE
OBJECT_VERSION_NOT_FOUND
DIAGNOSTIC_TARGET_MISMATCH
REPAIR_TARGET_MISMATCH
UNPASSED_STEP_VERDICT
MISSING_REPAIR_ROUTE
FRONTIER_CLOSED_OR_MISSING
```

### Persistence

The package defines:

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

`event_log.jsonl` rows run from `EVT-V5-001` through `EVT-V5-008`, each with previous event,
command ID, API call ID, object ID, and object version.

### EVAL Results

```text
EVAL-01:
input=DR-V5-001@v1 missing api_failure_payload_ref, event_linkage_ref, builder_test_ref
expected=SV-V5-001@v1 BLOCK_WITH_SAME_ARTIFACT_REPAIR with advancement_allowed=false
trace_result=PASS as design fixture because repair_target=DR-V5-001@v1
doc_generator_failure=writes realistic prose and advances without row-level repair

EVAL-07:
input=event_log through EVT-V5-007 with FI-V5-001@v1 open
expected=resume_frontier returns FI-V5-001@v1 and blocks broad thesis rewrite
trace_result=PASS as design fixture because CMD-V5-009 resumes the same frontier
doc_generator_failure=uses reset context to start a broad rewrite rather than preserving state
```

### Builder Start Packet

First function:

```text
contracts.py::admit_task(payload) -> ObjectiveContract
```

First test:

```text
tests/test_contracts.py::test_admit_task_blocks_forbidden_target
```

The packet includes rows for contract admission, defect addition, step evaluation, same-artifact
repair, review routing, frontier persistence, frontier resume, and CLI display. Each row includes
module, function, input, output, test, acceptance, non-MVP exclusion, and trace linkage.

### Local Package Diagnostics

```text
package files found: 10
TODO/FIXME/VETO REMAINS/diagnostic pending/repair pending scan: no hits
TRACE-V5-001 present across package
required API names present
required object/event/version identifiers present
appendix is not restored
implementation readiness appears only as a forbidden non-claim/boundary
```

After the verdict, include concise rationale, blocking reasons if any, named weaknesses, next
executable frontier, acceptance scope, and non-claims.
