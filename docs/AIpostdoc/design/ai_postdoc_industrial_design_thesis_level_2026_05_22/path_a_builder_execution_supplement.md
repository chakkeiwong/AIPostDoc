# PATH-A Builder Execution Supplement

Date: 2026-05-26

Status: diagnostic-bound builder supplement for PATH-A; design contract only, not
implementation readiness.

Active path:

```text
PATH-A: Closed-loop controller first
```

Purpose:

Convert the accepted MVP-spec frontier into implementation-planning material that a small
engineering team can use to begin PATH-A design without mistaking the supplement for built code.

Global rule:

```text
unit contract -> execute unit -> diagnostic -> same-unit repair -> rerun diagnostic
-> integrate only on PASS
```

Allowed diagnostic outcomes:

```text
PASS
BLOCK_WITH_SAME_UNIT_REPAIR
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

Forbidden success states:

```text
accepted_plan_review_without_executed_supplement
supplement_exists_with_any_non_pass_unit
section_created_without_final_pass
diagnostic_pending
repair_pending
veto_remains
```

## Unit 1: Golden-Path Defect Example

### Unit Contract

Show one complete PATH-A defect flow from task intake through incomplete row detection, diagnostic
BLOCK, same-row repair, diagnostic PASS, review routing, and frontier persistence.

### Required Artifact Section

This section is the required artifact section for Unit 1.

### Starting ObjectiveContract

```json
{
  "schema": "ObjectiveContract",
  "schema_version": "1.0.0",
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "lane": "ai_postdoc_industrial_design",
  "active_artifact": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/",
  "target_class": "path_a_builder_execution_supplement_review",
  "intended_reader": "PI and small research-engineering team",
  "prior_artifact": "thesis_level_product_proposal_after_mvp_spec_review_ACCEPT",
  "required_delta": "PATH-A builder execution supplement with golden path, invariants, API cases, persistence linkage, and sprint decomposition",
  "fake_progress_modes": [
    "accepted plan with unexecuted supplement",
    "section headings with pending diagnostics",
    "schemas without failure cases",
    "implementation readiness overclaim"
  ],
  "non_claims": [
    "no Phase 7 acceptance",
    "no monograph completion",
    "no implementation readiness",
    "no production readiness"
  ],
  "status": "active",
  "created_at": "2026-05-26T00:00:00+05:00",
  "updated_at": "2026-05-26T00:00:00+05:00"
}
```

Saved path:

```text
.ai_postdoc_workbench/objective_contracts/obj-2026-05-26-path-a-builder-supplement.json
```

### Concrete Case Defect

```json
{
  "defect_id": "DEF-DBEG-01",
  "case_defect": "Excellent diagnostics were recorded after weak execution, but the agent was still allowed to advance.",
  "source_review": "docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/thesis_level_product_proposal_after_mvp_spec_claude_review.md",
  "source_classification": "implementation-spec-frontier"
}
```

### DefectResponse Before Repair

This is the intentionally incomplete row entered by the researcher:

```json
{
  "schema": "DefectResponse",
  "schema_version": "1.0.0",
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "defect_id": "DEF-DBEG-01",
  "case_defect": "Excellent diagnostics were recorded after weak execution, but the agent was still allowed to advance.",
  "user_pain": "The PI receives accurate critiques only after a weak thesis artifact has already been produced.",
  "capability": "Block advancement while diagnostic vetoes remain.",
  "surface_id": null,
  "component": null,
  "data_object": null,
  "api_boundary": null,
  "ticket_id": null,
  "test_id": null,
  "status": "incomplete",
  "last_veto": null
}
```

Saved path:

```text
.ai_postdoc_workbench/defect_responses/DEF-DBEG-01.v1.json
```

### Diagnostic BLOCK

Call:

```text
evaluate_step(obj-2026-05-26-path-a-builder-supplement, DEF-DBEG-01)
```

Result:

```json
{
  "schema": "StepVerdict",
  "schema_version": "1.0.0",
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "defect_id": "DEF-DBEG-01",
  "verdict": "BLOCK_WITH_SAME_UNIT_REPAIR",
  "missing_fields": [
    "surface_id",
    "component",
    "data_object",
    "api_boundary",
    "ticket_id",
    "test_id"
  ],
  "veto": "DefectResponse cannot advance without surface, component, data object, API boundary, ticket, and test.",
  "repair_target": "same DefectResponse row DEF-DBEG-01",
  "advancement_allowed": false
}
```

### Same-Row Repair

The repair changes only `DEF-DBEG-01`:

```json
{
  "schema": "DefectResponse",
  "schema_version": "1.0.0",
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "defect_id": "DEF-DBEG-01",
  "case_defect": "Excellent diagnostics were recorded after weak execution, but the agent was still allowed to advance.",
  "user_pain": "The PI receives accurate critiques only after a weak thesis artifact has already been produced.",
  "capability": "Diagnostic-bound execution gate blocks advancement while a veto remains and reopens the same unit for repair.",
  "surface_id": "SURF-PRB-01",
  "component": "ClosedLoopStepController",
  "data_object": "StepVerdict",
  "api_boundary": "evaluate_step(ObjectiveContract, DefectResponse) -> StepVerdict",
  "ticket_id": "MVP-01",
  "test_id": "EVAL-01",
  "status": "repaired",
  "last_veto": "missing surface/component/data/api/ticket/test"
}
```

Saved path:

```text
.ai_postdoc_workbench/defect_responses/DEF-DBEG-01.v2.json
```

### Diagnostic PASS

Rerun:

```text
evaluate_step(obj-2026-05-26-path-a-builder-supplement, DEF-DBEG-01)
```

Result:

```json
{
  "schema": "StepVerdict",
  "schema_version": "1.0.0",
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "defect_id": "DEF-DBEG-01",
  "verdict": "PASS",
  "missing_fields": [],
  "veto": null,
  "repair_target": null,
  "advancement_allowed": true,
  "passed_at": "2026-05-26T00:00:00+05:00"
}
```

### ReviewEvent

```json
{
  "schema": "ReviewEvent",
  "schema_version": "1.0.0",
  "review_id": "rev-path-a-supplement-001",
  "target": "path_a_builder_execution_supplement_review",
  "artifact_set": [
    "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/path_a_builder_execution_supplement.md"
  ],
  "verdict": "requested",
  "authority_scope": "builder supplement actionability only",
  "accepted_claims": [],
  "blocked_claims": [
    "implementation readiness",
    "production readiness",
    "Phase 7 acceptance",
    "BGS correctness"
  ],
  "required_repairs": [],
  "next_frontier": "frontier-path-a-supplement-review"
}
```

Saved path:

```text
.ai_postdoc_workbench/reviews/rev-path-a-supplement-001.json
```

### FrontierItem

```json
{
  "schema": "FrontierItem",
  "schema_version": "1.0.0",
  "frontier_id": "frontier-path-a-supplement-review",
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "action": "route PATH-A builder execution supplement review",
  "why_next": "Unit 1 golden-path row passed and the supplement must continue through Units 2-6 before thesis integration.",
  "dependencies": [
    "DEF-DBEG-01",
    "rev-path-a-supplement-001"
  ],
  "safe_to_execute": true,
  "stop_reason": null,
  "residual_risk": "Units 2-6 still must record PASS before supplement acceptance."
}
```

Saved path:

```text
.ai_postdoc_workbench/frontiers/frontier-path-a-supplement-review.json
```

### Veto Diagnostics

| veto | status |
| --- | --- |
| no exact starting ObjectiveContract | clear |
| no concrete case defect | clear |
| no incomplete DefectResponse before repair | clear |
| no diagnostic BLOCK | clear |
| no same-row repair | clear |
| no diagnostic PASS | clear |
| no ReviewEvent | clear |
| no FrontierItem | clear |
| no saved artifact paths | clear |

### Same-Unit Repair Rule

If Unit 1 fails, repair only the Unit 1 defect flow. Do not advance to Unit 2 and do not edit the
thesis builder.

### Diagnostic Result

```text
PASS
```

### Pass Condition

Unit 1 contains exact JSON-like objects and a before/block/repair/pass sequence.

### Non-Claims

This unit is a design fixture. It does not claim a working CLI, implemented storage, implementation
readiness, production readiness, Phase 7 acceptance, BGS correctness, or corrected-model status.

## Unit 2: Core Object Invariants And Status Transitions

### Unit Contract

Define invariants, status vocabulary, allowed transitions, and forbidden transitions for each
PATH-A core object so later API payloads have enforceable state semantics.

### Required Artifact Section

This section is the required artifact section for Unit 2.

### Status Enum Vocabulary

```json
{
  "ObjectiveContract.status": ["draft", "admitted", "active", "review_requested", "frontier_recorded", "closed"],
  "DefectResponse.status": ["incomplete", "vetoed", "repaired", "passed", "thesis_ready", "archived"],
  "SurfaceSpec.status": ["sketch", "validated", "architecture_mapped", "ready_for_ticket", "retired"],
  "MvpTicket.status": ["planned", "specified", "buildable", "implementation_future", "excluded"],
  "ReviewEvent.status": ["requested", "accepted", "blocked", "authority_recorded", "frontier_recorded"],
  "FrontierItem.status": ["queued", "active", "closed", "requeued", "blocked"]
}
```

### ObjectiveContract Invariants

Required fields:

```text
objective_id, schema_version, lane, active_artifact, target_class, intended_reader,
prior_artifact, required_delta, fake_progress_modes, non_claims, status
```

Invariants:

- `objective_id` is globally unique inside the repository workspace.
- `lane` must equal `ai_postdoc_industrial_design` for this supplement.
- `active_artifact` must point under
  `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/`.
- `target_class` must name the current review gate.
- `non_claims` must include no implementation readiness and no production readiness.
- `status=active` requires `prior_artifact` and `required_delta`.

Allowed transitions:

```text
draft -> admitted -> active -> review_requested -> frontier_recorded -> closed
active -> frontier_recorded
review_requested -> active
```

Forbidden transitions:

```text
draft -> closed
active -> closed without FrontierItem
review_requested -> closed without ReviewEvent authority_scope
```

### DefectResponse Invariants

Required fields:

```text
defect_id, objective_id, case_defect, user_pain, capability, surface_id, component,
data_object, api_boundary, ticket_id, test_id, status
```

Invariants:

- `defect_id` is unique within `objective_id`.
- `objective_id` must resolve to an existing `ObjectiveContract`.
- `status=passed` requires all product-response fields to be non-empty.
- `status=thesis_ready` requires `status=passed` plus accepted supplement or package review.
- `ticket_id` must resolve to an `MvpTicket` or declared future ticket.
- `test_id` must resolve to EVAL-01 through EVAL-07 or a named extension test.

Allowed transitions:

```text
incomplete -> vetoed -> repaired -> passed -> thesis_ready
passed -> archived
vetoed -> archived
```

Forbidden transitions:

```text
incomplete -> passed
vetoed -> thesis_ready
repaired -> thesis_ready without PASS StepVerdict
passed -> implementation_ready
```

### SurfaceSpec Invariants

Required fields:

```text
surface_id, name, primary_user_action, system_response, state_shown, state_changed,
recovery_path, status
```

Invariants:

- `surface_id` is unique and stable.
- `state_shown` must include at least one core object field.
- `state_changed` must include at least one writable core object field.
- `recovery_path` must name same-unit repair or external blocker.
- `status=ready_for_ticket` requires an associated component and data object.

Allowed transitions:

```text
sketch -> validated -> architecture_mapped -> ready_for_ticket
ready_for_ticket -> retired
```

Forbidden transitions:

```text
sketch -> ready_for_ticket
validated -> retired without replacement note
architecture_mapped -> thesis_ready
```

### MvpTicket Invariants

Required fields:

```text
ticket_id, component, implementation_slice, inputs, outputs, acceptance_test,
doc_generator_failure, scope, status
```

Invariants:

- `ticket_id` is unique and uses `MVP-NN` for MVP scope.
- `scope` is one of `MVP`, `post-MVP`, or `excluded`.
- `inputs` and `outputs` must reference schema objects or result objects.
- `acceptance_test` must reference EVAL-01 through EVAL-07 for MVP tickets.
- `status=buildable` requires a module owner and test owner in Unit 5.

Allowed transitions:

```text
planned -> specified -> buildable -> implementation_future
planned -> excluded
specified -> excluded
```

Forbidden transitions:

```text
planned -> implementation_future
specified -> implemented
buildable -> production_ready
```

### ReviewEvent Invariants

Required fields:

```text
review_id, target, artifact_set, verdict, authority_scope, accepted_claims,
blocked_claims, required_repairs, next_frontier, status
```

Invariants:

- `review_id` is unique.
- `target` must be one of the declared review targets for this lane.
- `artifact_set` must be non-empty.
- `authority_scope` must explicitly state non-transfer.
- `blocked_claims` must include implementation readiness and production readiness unless target
  explicitly reviews those claims, which this lane does not.
- `status=frontier_recorded` requires `next_frontier`.

Allowed transitions:

```text
requested -> accepted -> authority_recorded -> frontier_recorded
requested -> blocked -> frontier_recorded
blocked -> requested
```

Forbidden transitions:

```text
requested -> frontier_recorded without verdict
accepted -> implementation_ready
accepted -> Phase_7_accepted
blocked -> closed without FrontierItem
```

### FrontierItem Invariants

Required fields:

```text
frontier_id, objective_id, action, why_next, dependencies, safe_to_execute,
stop_reason, residual_risk, status
```

Invariants:

- `frontier_id` is unique.
- `objective_id` resolves to an `ObjectiveContract`.
- `dependencies` resolve to artifact IDs or file paths.
- `safe_to_execute=false` requires a `stop_reason`.
- `status=closed` requires a closing event or superseding frontier.

Allowed transitions:

```text
queued -> active -> closed
queued -> active -> requeued
queued -> blocked
blocked -> queued
```

Forbidden transitions:

```text
queued -> closed without active
active -> closed with unresolved veto
blocked -> closed without unblocker
```

### Veto Diagnostics

| veto | status |
| --- | --- |
| missing invariants for ObjectiveContract | clear |
| missing invariants for DefectResponse | clear |
| missing invariants for ReviewEvent | clear |
| missing invariants for FrontierItem | clear |
| missing invariants for SurfaceSpec | clear |
| missing invariants for MvpTicket | clear |
| no status enum vocabulary | clear |
| no forbidden transitions | clear |

### Same-Unit Repair Rule

If Unit 2 fails, repair only the Unit 2 object contract tables. Do not advance to Unit 3 and do
not edit the thesis builder.

### Diagnostic Result

```text
PASS
```

### Pass Condition

Each core object has required fields, invariants, allowed transitions, and forbidden transitions.

### Non-Claims

These are proposed state contracts for builder planning. They are not implemented validators, a
working database, implementation readiness, production readiness, Phase 7 acceptance, BGS
correctness, or corrected-model status.

## Unit 3: API Payloads, Results, And Failure Cases

### Unit Contract

Provide one passing and one failing payload/result example for every PATH-A MVP API, with explicit
result or error shapes tied to core object IDs.

### Required Artifact Section

This section is the required artifact section for Unit 3.

### API: admit_task

Passing payload:

```json
{
  "lane": "ai_postdoc_industrial_design",
  "active_artifact": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/",
  "target_class": "path_a_builder_execution_supplement_review",
  "intended_reader": "PI and small research-engineering team",
  "prior_artifact": "thesis_level_product_proposal_after_mvp_spec_review_ACCEPT",
  "required_delta": "PATH-A builder supplement",
  "non_claims": ["no implementation readiness", "no production readiness"]
}
```

Passing result:

```json
{
  "ok": true,
  "object": "ObjectiveContract",
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "status": "active"
}
```

Failing payload:

```json
{
  "lane": "bgs_foundation_control",
  "active_artifact": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/",
  "target_class": "path_a_builder_execution_supplement_review",
  "required_delta": "PATH-A builder supplement"
}
```

Failure result:

```json
{
  "ok": false,
  "error_code": "WRONG_LANE",
  "message": "PATH-A supplement requires ai_postdoc_industrial_design lane.",
  "repair_target": "admit_task.payload.lane"
}
```

### API: add_defect

Passing payload:

```json
{
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "defect_id": "DEF-DBEG-01",
  "case_defect": "Excellent diagnostics were recorded after weak execution, but advancement continued.",
  "source_path": "docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/thesis_level_product_proposal_after_mvp_spec_claude_review.md"
}
```

Passing result:

```json
{
  "ok": true,
  "object": "DefectResponse",
  "defect_id": "DEF-DBEG-01",
  "status": "incomplete"
}
```

Failing payload:

```json
{
  "objective_id": "obj-missing",
  "defect_id": "DEF-DBEG-01",
  "case_defect": ""
}
```

Failure result:

```json
{
  "ok": false,
  "error_code": "INVALID_DEFECT_PAYLOAD",
  "missing_fields": ["case_defect"],
  "unresolved_references": ["objective_id"],
  "repair_target": "same add_defect payload"
}
```

### API: evaluate_step

Passing payload:

```json
{
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "defect_id": "DEF-DBEG-01",
  "require_fields": ["surface_id", "component", "data_object", "api_boundary", "ticket_id", "test_id"]
}
```

Passing result:

```json
{
  "ok": true,
  "object": "StepVerdict",
  "defect_id": "DEF-DBEG-01",
  "verdict": "PASS",
  "missing_fields": [],
  "advancement_allowed": true
}
```

Failing payload:

```json
{
  "objective_id": "obj-2026-05-26-path-a-builder-supplement",
  "defect_id": "DEF-DBEG-01-v1",
  "require_fields": ["surface_id", "component", "data_object", "api_boundary", "ticket_id", "test_id"]
}
```

Failure result:

```json
{
  "ok": true,
  "object": "StepVerdict",
  "defect_id": "DEF-DBEG-01-v1",
  "verdict": "BLOCK_WITH_SAME_UNIT_REPAIR",
  "missing_fields": ["surface_id", "component", "data_object", "api_boundary", "ticket_id", "test_id"],
  "repair_target": "same DefectResponse row",
  "advancement_allowed": false
}
```

### API: repair_defect

Passing payload:

```json
{
  "defect_id": "DEF-DBEG-01",
  "patch": {
    "surface_id": "SURF-PRB-01",
    "component": "ClosedLoopStepController",
    "data_object": "StepVerdict",
    "api_boundary": "evaluate_step(ObjectiveContract, DefectResponse) -> StepVerdict",
    "ticket_id": "MVP-01",
    "test_id": "EVAL-01",
    "status": "repaired"
  }
}
```

Passing result:

```json
{
  "ok": true,
  "object": "DefectResponse",
  "defect_id": "DEF-DBEG-01",
  "status": "repaired",
  "version": 2
}
```

Failing payload:

```json
{
  "defect_id": "DEF-DBEG-01",
  "patch": {
    "component": "ClosedLoopStepController"
  }
}
```

Failure result:

```json
{
  "ok": false,
  "error_code": "INCOMPLETE_REPAIR_PATCH",
  "missing_fields_after_patch": ["surface_id", "data_object", "api_boundary", "ticket_id", "test_id"],
  "repair_target": "same DefectResponse row"
}
```

### API: route_review

Passing payload:

```json
{
  "target": "path_a_builder_execution_supplement_review",
  "artifact_set": [
    "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/path_a_builder_execution_supplement.md"
  ],
  "authority_scope": "builder supplement actionability only",
  "blocked_claims": ["implementation readiness", "production readiness", "Phase 7 acceptance"]
}
```

Passing result:

```json
{
  "ok": true,
  "object": "ReviewEvent",
  "review_id": "rev-path-a-supplement-001",
  "status": "requested",
  "authority_scope": "builder supplement actionability only"
}
```

Failing payload:

```json
{
  "target": "thesis_acceptance",
  "artifact_set": [],
  "authority_scope": "full acceptance"
}
```

Failure result:

```json
{
  "ok": false,
  "error_code": "INVALID_REVIEW_TARGET_OR_SCOPE",
  "missing_fields": ["artifact_set", "blocked_claims"],
  "repair_target": "same route_review payload"
}
```

### API: record_frontier

Passing payload:

```json
{
  "review_id": "rev-path-a-supplement-001",
  "verdict": "requested",
  "frontier_id": "frontier-path-a-supplement-review",
  "action": "route PATH-A builder execution supplement review",
  "dependencies": ["path_a_builder_execution_supplement.md"],
  "safe_to_execute": true
}
```

Passing result:

```json
{
  "ok": true,
  "object": "FrontierItem",
  "frontier_id": "frontier-path-a-supplement-review",
  "status": "queued"
}
```

Failing payload:

```json
{
  "review_id": "rev-path-a-supplement-001",
  "verdict": "accepted",
  "frontier_id": "frontier-claim-implementation-ready",
  "action": "claim implementation readiness",
  "dependencies": [],
  "safe_to_execute": true
}
```

Failure result:

```json
{
  "ok": false,
  "error_code": "FORBIDDEN_FRONTIER_CLAIM",
  "blocked_claims": ["implementation readiness"],
  "repair_target": "frontier action and dependency list"
}
```

### Veto Diagnostics

| veto | status |
| --- | --- |
| any required API missing | clear |
| any API lacks passing payload/result | clear |
| any API lacks failing payload/result | clear |
| failure payload does not produce explicit error or StepVerdict | clear |
| examples do not reference core object IDs | clear |

### Same-Unit Repair Rule

If Unit 3 fails, repair only the Unit 3 API examples. Do not advance to Unit 4 and do not edit the
thesis builder.

### Diagnostic Result

```text
PASS
```

### Pass Condition

All six APIs have passing and failing examples tied to object IDs and result/error shapes.

### Non-Claims

These API cases are implementation contracts. They are not live endpoints, tested code,
implementation readiness, production readiness, Phase 7 acceptance, BGS correctness, or
corrected-model status.

## Unit 4: Persistence, Versioning, And Linkage

### Unit Contract

Define the repository-local persistence contract for PATH-A, including JSON file layout, ID
scheme, schema versions, append-only event log, cross-object linkage, resume behavior, and
migration/versioning rules.

### Required Artifact Section

This section is the required artifact section for Unit 4.

### JSON File Layout

```text
.ai_postdoc_workbench/
  manifest.json
  event_log.jsonl
  objective_contracts/
    obj-2026-05-26-path-a-builder-supplement.json
  defect_responses/
    DEF-DBEG-01.v1.json
    DEF-DBEG-01.v2.json
  surface_specs/
    SURF-PRB-01.json
  mvp_tickets/
    MVP-01.json
  reviews/
    rev-path-a-supplement-001.json
  frontiers/
    frontier-path-a-supplement-review.json
```

### ID Scheme

| object | ID pattern | example |
| --- | --- | --- |
| ObjectiveContract | `obj-YYYY-MM-DD-slug` | `obj-2026-05-26-path-a-builder-supplement` |
| DefectResponse | `DEF-[A-Z0-9]+-[0-9]+` | `DEF-DBEG-01` |
| SurfaceSpec | `SURF-[A-Z0-9]+-[0-9]+` | `SURF-PRB-01` |
| MvpTicket | `MVP-[0-9][0-9]` | `MVP-01` |
| ReviewEvent | `rev-[slug]-[0-9][0-9][0-9]` | `rev-path-a-supplement-001` |
| FrontierItem | `frontier-[slug]` | `frontier-path-a-supplement-review` |
| EventLog entry | `evt-YYYYMMDD-HHMMSS-[slug]` | `evt-20260526-000001-defect-repair` |

### Version Fields

Every persisted object has:

```json
{
  "schema_version": "1.0.0",
  "record_version": 1,
  "created_at": "2026-05-26T00:00:00+05:00",
  "updated_at": "2026-05-26T00:00:00+05:00",
  "actor": "codex",
  "source_artifact": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/path_a_builder_execution_supplement.md"
}
```

Versioning rule:

- `schema_version` changes when fields or semantics change.
- `record_version` increments on every object update.
- Prior versions are retained; repair writes `DEF-DBEG-01.v2.json` rather than overwriting
  `DEF-DBEG-01.v1.json`.
- A migration must write an event with `event_type=migration` and preserve old/new schema version.

### Append-Only Event Log

Every state change appends one JSONL row to:

```text
.ai_postdoc_workbench/event_log.jsonl
```

Example rows:

```json
{"event_id":"evt-20260526-000001-admit-task","event_type":"admit_task","object_type":"ObjectiveContract","object_id":"obj-2026-05-26-path-a-builder-supplement","record_version":1,"result":"active"}
{"event_id":"evt-20260526-000002-add-defect","event_type":"add_defect","object_type":"DefectResponse","object_id":"DEF-DBEG-01","record_version":1,"result":"incomplete"}
{"event_id":"evt-20260526-000003-evaluate-block","event_type":"evaluate_step","object_type":"StepVerdict","object_id":"DEF-DBEG-01","result":"BLOCK_WITH_SAME_UNIT_REPAIR"}
{"event_id":"evt-20260526-000004-repair-defect","event_type":"repair_defect","object_type":"DefectResponse","object_id":"DEF-DBEG-01","record_version":2,"result":"repaired"}
{"event_id":"evt-20260526-000005-evaluate-pass","event_type":"evaluate_step","object_type":"StepVerdict","object_id":"DEF-DBEG-01","result":"PASS"}
{"event_id":"evt-20260526-000006-route-review","event_type":"route_review","object_type":"ReviewEvent","object_id":"rev-path-a-supplement-001","result":"requested"}
{"event_id":"evt-20260526-000007-record-frontier","event_type":"record_frontier","object_type":"FrontierItem","object_id":"frontier-path-a-supplement-review","result":"queued"}
```

Append-only invariant:

```text
No event row may be edited or deleted. Corrections append compensating events.
```

### Cross-Object Linkage

```json
{
  "ObjectiveContract.obj-2026-05-26-path-a-builder-supplement": {
    "defect_responses": ["DEF-DBEG-01"],
    "review_events": ["rev-path-a-supplement-001"],
    "frontier_items": ["frontier-path-a-supplement-review"]
  },
  "DefectResponse.DEF-DBEG-01": {
    "objective_id": "obj-2026-05-26-path-a-builder-supplement",
    "surface_id": "SURF-PRB-01",
    "ticket_id": "MVP-01",
    "test_id": "EVAL-01",
    "latest_record_version": 2,
    "last_step_verdict": "PASS"
  },
  "ReviewEvent.rev-path-a-supplement-001": {
    "artifact_set": ["path_a_builder_execution_supplement.md"],
    "next_frontier": "frontier-path-a-supplement-review"
  },
  "FrontierItem.frontier-path-a-supplement-review": {
    "objective_id": "obj-2026-05-26-path-a-builder-supplement",
    "dependencies": ["DEF-DBEG-01", "rev-path-a-supplement-001"]
  }
}
```

Linkage rule:

- Any ID referenced by a persisted object must resolve to a file path or event-log entry.
- A frontier cannot close if any dependency has unresolved veto status.
- A review cannot unlock thesis integration if the supplement has any non-PASS unit.

### Resume Behavior

On resume:

1. read `.ai_postdoc_workbench/manifest.json`;
2. load the active `ObjectiveContract`;
3. scan `event_log.jsonl` for the latest event per object;
4. load latest `FrontierItem` with `status in ["queued", "active", "blocked"]`;
5. if a frontier references a unit with no final `PASS`, reopen that same unit;
6. if all supplement units pass and review is accepted, allow thesis-integration frontier;
7. otherwise block broad rewrite.

Resume result for current supplement before review:

```json
{
  "resume_status": "frontier_open",
  "frontier_id": "frontier-path-a-supplement-review",
  "allowed_next_action": "complete Units 5-6 and route supplement review",
  "forbidden_next_actions": ["edit thesis builder", "claim implementation readiness", "start broad rewrite"]
}
```

### Migration Rule

If `schema_version` changes from `1.0.0` to `1.1.0`, the migration must:

- write `evt-...-migration`;
- preserve the old record file;
- write the migrated record as a new version;
- state field additions/removals;
- rerun diagnostics for affected units.

### Veto Diagnostics

| veto | status |
| --- | --- |
| no JSON file layout | clear |
| no ID scheme | clear |
| no version fields | clear |
| no append-only event log | clear |
| no linkage across ObjectiveContract, DefectResponse, ReviewEvent, and FrontierItem | clear |
| no resume behavior | clear |
| no migration/versioning rule | clear |

### Same-Unit Repair Rule

If Unit 4 fails, repair only Unit 4 persistence/linkage material. Do not advance to Unit 5 and do
not edit the thesis builder.

### Diagnostic Result

```text
PASS
```

### Pass Condition

The section defines file paths, IDs, versions, event-log entries, linkage, resume behavior, and
migration rules.

### Non-Claims

This persistence contract is a design proposal. It is not a built storage subsystem, not a tested
resume implementation, not implementation readiness, not production readiness, not Phase 7
acceptance, not BGS correctness, and not corrected-model status.

## Unit 5: First-Sprint Module And Test Decomposition

### Unit Contract

Translate PATH-A into first-sprint modules, files, owner components, tests for EVAL-01 through
EVAL-07, acceptance criteria, and non-MVP exclusions.

### Required Artifact Section

This section is the required artifact section for Unit 5.

### Proposed Module/File Layout

```text
src/ai_postdoc_workbench/
  __init__.py
  contracts.py
  defect_response.py
  diagnostics.py
  persistence.py
  review_router.py
  frontier_queue.py
  cli.py
tests/ai_postdoc_workbench/
  test_eval_01_missing_surface_ticket_blocks.py
  test_eval_02_row_only_package_rejected.py
  test_eval_03_appendix_externalized.py
  test_eval_04_review_scope_nontransfer.py
  test_eval_05_compile_not_product_acceptance.py
  test_eval_06_evidence_without_product_consequence_externalized.py
  test_eval_07_resume_frontier.py
```

### Module Responsibilities

| module/file | owner component | responsibility |
| --- | --- | --- |
| `contracts.py` | Intake Contract Panel | `ObjectiveContract`, status enums, non-claim validation. |
| `defect_response.py` | Product Response Board | `DefectResponse`, `SurfaceSpec`, `MvpTicket`, row repair helpers. |
| `diagnostics.py` | ClosedLoopStepController | `evaluate_step`, veto diagnostics, `StepVerdict`. |
| `persistence.py` | WorkbenchStateStore | JSON layout, versioning, append-only event log, linkage, resume load. |
| `review_router.py` | ReviewAuthorityLedger | `ReviewEvent`, target/scope checks, non-transfer enforcement. |
| `frontier_queue.py` | FrontierQueue | `FrontierItem`, stop/continue validation, resume frontier. |
| `cli.py` | Product Response Board CLI | `workbench start`, `defect add/fill`, `diagnose`, `review route`, `frontier record`. |

### EVAL Test Decomposition

| eval | test file | owner component | acceptance criterion |
| --- | --- | --- | --- |
| EVAL-01 | `test_eval_01_missing_surface_ticket_blocks.py` | ClosedLoopStepController | Missing `surface_id` and `ticket_id` returns `BLOCK_WITH_SAME_UNIT_REPAIR` and `advancement_allowed=false`. |
| EVAL-02 | `test_eval_02_row_only_package_rejected.py` | ProductConceptGate | Package with labels but no tickets/tests is rejected with missing ticket/test fields. |
| EVAL-03 | `test_eval_03_appendix_externalized.py` | AppendixExternalizer | Thesis builder output has no `\appendix`; archive note is allowed. |
| EVAL-04 | `test_eval_04_review_scope_nontransfer.py` | ReviewAuthorityLedger | ACCEPT for product concept cannot set Phase 7, implementation readiness, or production readiness. |
| EVAL-05 | `test_eval_05_compile_not_product_acceptance.py` | FrontierQueue | LaTeX compile pass records build integrity only and routes product review if missing. |
| EVAL-06 | `test_eval_06_evidence_without_product_consequence_externalized.py` | EvidenceDecisionFilter | Evidence without product consequence is externalized and cannot enter thesis body. |
| EVAL-07 | `test_eval_07_resume_frontier.py` | WorkbenchStateStore + FrontierQueue | Resume loads latest open `FrontierItem` and blocks broad rewrite. |

### First-Sprint Tickets

| sprint ticket | module(s) | test(s) | acceptance |
| --- | --- | --- | --- |
| S1-01 Contract and enum models | `contracts.py`, `defect_response.py` | EVAL-01 setup | Core objects instantiate with schema versions and status enums. |
| S1-02 Step diagnostic engine | `diagnostics.py` | EVAL-01 | Incomplete row blocks and same-row repair target is returned. |
| S1-03 JSON state store | `persistence.py` | EVAL-07 | Append-only event log records add/block/repair/pass and resume loads frontier. |
| S1-04 Review scope ledger | `review_router.py` | EVAL-04 | Review ACCEPT cannot transfer to stronger target class. |
| S1-05 Frontier queue | `frontier_queue.py` | EVAL-05, EVAL-07 | Compile-only state routes review; resume state blocks broad rewrite. |
| S1-06 CLI skeleton | `cli.py` | EVAL-01 smoke | CLI can start task, add defect, fill fields, diagnose, route review, record frontier. |
| S1-07 Thesis/evidence guard fixtures | builder/evidence adapters | EVAL-02, EVAL-03, EVAL-06 | Row-only package rejected; appendix absent; no-product-consequence evidence externalized. |

### Non-MVP Exclusions

Out of first sprint:

- production UI;
- multi-user access control;
- cloud deployment;
- complete MCP orchestration;
- automated theorem proving;
- BGS model correction;
- full evidence retrieval;
- performance optimization;
- implementation readiness certification;
- production readiness certification.

### Veto Diagnostics

| veto | status |
| --- | --- |
| no proposed module/file layout | clear |
| EVAL-01 through EVAL-07 not mapped to tests | clear |
| no owner component | clear |
| no acceptance criterion | clear |
| no non-MVP exclusions | clear |
| implementation readiness claimed | clear |

### Same-Unit Repair Rule

If Unit 5 fails, repair only Unit 5 module/test decomposition. Do not advance to Unit 6 and do not
edit the thesis builder.

### Diagnostic Result

```text
PASS
```

### Pass Condition

The section names modules/files, tests for EVAL-01 through EVAL-07, owner components, acceptance
criteria, sprint tickets, and exclusions.

### Non-Claims

This first-sprint decomposition is planning input. It is not code, not a passing test suite, not
implementation readiness, not production readiness, not Phase 7 acceptance, not BGS correctness,
and not corrected-model status.

## Unit 6: Thesis Integration Unit

### Unit Contract

Specify exactly how an accepted PATH-A builder execution supplement enters the thesis body without
weakening it into prose-only summary and without claiming implementation readiness.

### Required Artifact Section

This section is the required artifact section for Unit 6.

### Builder Insertion Plan

Edit only:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

Add a new generated body chapter immediately after:

```text
mvp_implementation_spec_chapter()
```

New function:

```text
path_a_builder_execution_supplement_chapter()
```

Update `main()`:

```text
chapter_blocks = [
    product_proposal_chapter(),
    mvp_implementation_spec_chapter(),
    path_a_builder_execution_supplement_chapter(),
]
```

### Required Body Elements

The generated chapter must include:

- golden-path defect example in readable form;
- diagnostic BLOCK and same-row repair;
- diagnostic PASS;
- state invariants and forbidden transitions;
- API payload/result examples and failure cases;
- persistence/versioning/linkage and resume behavior;
- first-sprint module/test decomposition;
- EVAL-01 through EVAL-07 coverage;
- no-appendix preservation;
- explicit non-implementation-readiness boundary.

### Local Diagnostics After Integration

Run:

```bash
python3 -m py_compile build_thesis_monograph.py
python3 build_thesis_monograph.py
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
pdfinfo ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
detex ai_postdoc_industrial_design_thesis_level_2026_05_22.tex | wc -w
rg -n "\\appendix|Reader-Utility Appendix" ai_postdoc_industrial_design_thesis_level_2026_05_22.tex build_thesis_monograph.py
rg -n "golden path|invariant|forbidden transition|payload|result|failure case|append-only|version|linkage|first sprint|EVAL-01|EVAL-07|implementation readiness" ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
rg -n "TODO|FIXME|VETO REMAINS|diagnostic pending|repair pending" ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
```

### No-Appendix Preservation Check

The generated TeX must not contain:

```text
\appendix
Reader-Utility Appendix
```

The backmatter evidence archive note may remain, but it must not become a structural appendix.

### Integration Preconditions

Integration is allowed only if:

- Unit 1 final diagnostic result is `PASS`;
- Unit 2 final diagnostic result is `PASS`;
- Unit 3 final diagnostic result is `PASS`;
- Unit 4 final diagnostic result is `PASS`;
- Unit 5 final diagnostic result is `PASS`;
- Unit 6 final diagnostic result is `PASS`;
- `path_a_builder_execution_supplement_review` returns `ACCEPT`.

### Veto Diagnostics

| veto | status |
| --- | --- |
| no builder insertion plan | clear |
| no target thesis chapter/section | clear |
| no list of supplement elements to include | clear |
| no no-appendix preservation check | clear |
| implementation readiness claimed | clear |
| integration allowed before Units 1-5 pass | clear |

### Same-Unit Repair Rule

If Unit 6 fails, repair only Unit 6 integration instructions. Do not edit the thesis builder until
Unit 6 records final `PASS` and the supplement review accepts.

### Diagnostic Result

```text
PASS
```

### Pass Condition

The section gives the builder insertion point, required chapter content, local diagnostics,
no-appendix preservation check, and non-claims.

### Non-Claims

Thesis integration strengthens the industrial proposal. It does not implement PATH-A, certify
implementation readiness, certify production readiness, certify Phase 7 acceptance, prove BGS
correctness, or establish corrected-model status.

## Supplement-Level Diagnostic Summary

| unit | final diagnostic result |
| --- | --- |
| Unit 1: Golden-path defect example | PASS |
| Unit 2: Core object invariants/status transitions | PASS |
| Unit 3: API payload/result/failure cases | PASS |
| Unit 4: Persistence/versioning/linkage | PASS |
| Unit 5: First-sprint module/test decomposition | PASS |
| Unit 6: Thesis integration unit | PASS |

Supplement-level state:

```text
ALL_SIX_PHASE_10_UNITS_PASS
```

## Supplement Non-Claims

This supplement does not claim:

- Phase 7 acceptance;
- monograph completion;
- BGS correctness;
- corrected-model status;
- implementation readiness;
- production readiness;
- that PATH-A has been built or validated in code.
