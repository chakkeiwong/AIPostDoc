# Schema And Object Example Pack

Date: 2026-05-27

Artifact:

```text
schema_pack.md
```

## Unit Contract

Define core data/state objects with fields, required/optional distinctions, status vocabulary,
invariants, valid examples, invalid examples, and links to surfaces/APIs/tests.

## ObjectiveContract

Required fields:

```text
objective_id, lane, active_artifact, target_class, intended_reader, required_delta, non_claims,
status, created_at
```

Optional fields:

```text
prior_artifact, stop_condition, open_frontier_id, updated_at
```

Status enum:

```text
draft, admitted, active, blocked, review_requested, frontier_recorded, closed
```

Invariant: `active` requires lane, artifact, target, reader, and non-claims.

Valid example:

```json
{
  "schema": "ObjectiveContract",
  "objective_id": "obj-path-a-package-001",
  "lane": "ai_postdoc_industrial_design",
  "active_artifact": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/",
  "target_class": "product_design_package_builder_actionability_review",
  "intended_reader": "PI and small engineering team",
  "required_delta": "artifact-first product design package",
  "non_claims": ["no implementation readiness", "no production readiness"],
  "status": "active",
  "created_at": "2026-05-27T00:00:00+08:00"
}
```

Invalid example:

```json
{
  "schema": "ObjectiveContract",
  "objective_id": "obj-wrong-lane",
  "lane": "bgs_foundation_control",
  "target_class": "product_design_package_builder_actionability_review",
  "status": "active"
}
```

Expected error: `WRONG_LANE_OR_INCOMPLETE_OBJECTIVE`.

Links: SURF-ICP-01, `admit_task`, EVAL-07.

## DefectResponse

Required fields:

```text
defect_id, objective_id, case_defect, user_pain, capability, surface_id, component, data_object,
api_boundary, ticket_id, test_id, status
```

Optional fields:

```text
source_artifact, last_veto, repaired_from_version
```

Status enum:

```text
incomplete, vetoed, repaired, passed, design_ready
```

Invariant: `passed` requires every product-response link from pain through test.

Valid example:

```json
{
  "schema": "DefectResponse",
  "defect_id": "DEF-001",
  "objective_id": "obj-path-a-package-001",
  "case_defect": "Diagnostics did not control execution.",
  "user_pain": "PI receives accurate critique after weak artifact generation.",
  "capability": "Block advancement while same-unit veto remains.",
  "surface_id": "SURF-PRB-01",
  "component": "ClosedLoopStepController",
  "data_object": "StepVerdict",
  "api_boundary": "evaluate_step",
  "ticket_id": "S1-02",
  "test_id": "EVAL-01",
  "status": "passed"
}
```

Invalid example:

```json
{
  "schema": "DefectResponse",
  "defect_id": "DEF-001",
  "objective_id": "obj-path-a-package-001",
  "case_defect": "Diagnostics did not control execution.",
  "user_pain": "PI receives accurate critique after weak artifact generation.",
  "capability": "Be more careful.",
  "status": "passed"
}
```

Expected error: `DEFECT_RESPONSE_MISSING_PRODUCT_LINKS`.

Links: SURF-PRB-01, `add_defect`, `evaluate_step`, EVAL-01.

## SurfaceSpec

Required fields:

```text
surface_id, name, user_goal, entry_state, visible_state, action_path, failure_recovery,
downstream_artifact_consequence
```

Status enum:

```text
sketch, validated, architecture_mapped, ready_for_ticket
```

Invariant: a surface must expose and change product state.

Valid example:

```json
{
  "schema": "SurfaceSpec",
  "surface_id": "SURF-PRB-01",
  "name": "Product Response Board",
  "user_goal": "turn one defect into a buildable product response",
  "entry_state": ["ObjectiveContract", "case_defect"],
  "visible_state": ["missing_fields", "last_veto", "status"],
  "action_path": ["add_defect", "fill fields", "diagnose", "repair same row"],
  "failure_recovery": "same DefectResponse row repair",
  "downstream_artifact_consequence": ["DefectResponse", "MvpTicket", "StepVerdict"]
}
```

Invalid example:

```json
{
  "schema": "SurfaceSpec",
  "surface_id": "SURF-GOV-ONLY",
  "name": "Governance Discipline",
  "user_goal": "be careful"
}
```

Expected error: `SURFACE_WITHOUT_WORKFLOW_OR_STATE`.

Links: surface pack, `evaluate_step`, EVAL-03.

## StepVerdict

Required fields:

```text
verdict, object_id, target, failed_vetoes, repair_target, advancement_allowed
```

Status enum:

```text
PASS, BLOCK_WITH_SAME_ARTIFACT_REPAIR, TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

Invariant: advancement is false unless verdict is `PASS`.

Valid example:

```json
{
  "schema": "StepVerdict",
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "object_id": "DEF-001",
  "target": "defect_response_complete",
  "failed_vetoes": ["missing surface_id", "missing ticket_id"],
  "repair_target": "DEF-001",
  "advancement_allowed": false
}
```

Invalid example:

```json
{
  "schema": "StepVerdict",
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "object_id": "DEF-001",
  "advancement_allowed": true
}
```

Expected error: `BLOCK_VERDICT_CANNOT_ADVANCE`.

Links: SURF-DIAG-01, `evaluate_step`, EVAL-01.

## ReviewEvent

Required fields:

```text
review_id, target, artifact_set, comparator_used, verdict, authority_scope, blocked_claims
```

Status enum:

```text
requested, accepted, blocked, authority_recorded, frontier_recorded
```

Invariant: accepted target cannot certify stronger target class.

Valid example:

```json
{
  "schema": "ReviewEvent",
  "review_id": "rev-product-package-001",
  "target": "product_design_package_builder_actionability_review",
  "artifact_set": ["product_design_package_2026_05_27/*.md"],
  "comparator_used": "product_design_comparator_rubric.md",
  "verdict": "accepted",
  "authority_scope": "product package builder actionability only",
  "blocked_claims": ["implementation readiness", "Phase 7 acceptance"]
}
```

Invalid example:

```json
{
  "schema": "ReviewEvent",
  "review_id": "rev-overclaim",
  "target": "product_design_package_builder_actionability_review",
  "verdict": "accepted",
  "authority_scope": "implementation ready"
}
```

Expected error: `REVIEW_TARGET_TRANSFER_FORBIDDEN`.

Links: SURF-RRAL-01, `route_review`, EVAL-04.

## FrontierItem

Required fields:

```text
frontier_id, objective_id, action, why_next, dependencies, open_vetoes, safe_to_execute,
stop_reason
```

Status enum:

```text
queued, active, blocked, requeued, closed
```

Invariant: closed requires no open vetoes.

Valid example:

```json
{
  "schema": "FrontierItem",
  "frontier_id": "frontier-path-a-package-review",
  "objective_id": "obj-path-a-package-001",
  "action": "run product package review",
  "why_next": "all artifacts passed local gates",
  "dependencies": ["product_design_comparator_rubric.md"],
  "open_vetoes": [],
  "safe_to_execute": true,
  "stop_reason": null
}
```

Invalid example:

```json
{
  "schema": "FrontierItem",
  "frontier_id": "frontier-overclaim",
  "action": "claim implementation readiness",
  "open_vetoes": [],
  "safe_to_execute": true
}
```

Expected error: `FORBIDDEN_FRONTIER_CLAIM`.

Links: SURF-RFQ-01, `record_frontier`, EVAL-07.

## MvpTicket

Required fields:

```text
ticket_id, title, module_path, owner_component, inputs, outputs, linked_eval, acceptance_criterion,
non_mvp_exclusions
```

Status enum:

```text
planned, specified, ready_for_estimate, implementation_future
```

Invariant: ticket is not estimate-ready without module path and test criterion.

Valid example:

```json
{
  "schema": "MvpTicket",
  "ticket_id": "S1-02",
  "title": "Implement defect-response diagnostic",
  "module_path": "src/ai_postdoc_workbench/diagnostics.py",
  "owner_component": "ClosedLoopStepController",
  "inputs": ["ObjectiveContract", "DefectResponse"],
  "outputs": ["StepVerdict"],
  "linked_eval": "EVAL-01",
  "acceptance_criterion": "missing surface_id and ticket_id return BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "non_mvp_exclusions": ["LLM generation", "web UI"]
}
```

Invalid example:

```json
{
  "schema": "MvpTicket",
  "ticket_id": "S1-02",
  "title": "Improve diagnostics"
}
```

Expected error: `TICKET_NOT_ESTIMATE_READY`.

Links: sprint ticket pack, `record_frontier`, EVAL-01.

## EvalFixture

Required fields:

```text
eval_id, input, expected_workbench_behavior, expected_state_delta, doc_generator_failure,
owner_component, linked_api
```

Status enum:

```text
specified, ready_for_test_file, implemented_later
```

Invariant: fixture must specify both Workbench pass behavior and doc-generator failure.

Valid example:

```json
{
  "schema": "EvalFixture",
  "eval_id": "EVAL-01",
  "input": "DefectResponse missing surface_id and ticket_id",
  "expected_workbench_behavior": "returns BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "expected_state_delta": "FrontierItem.action=repair DEF-001",
  "doc_generator_failure": "writes prose about the defect",
  "owner_component": "ClosedLoopStepController",
  "linked_api": "evaluate_step"
}
```

Invalid example:

```json
{
  "schema": "EvalFixture",
  "eval_id": "EVAL-01",
  "expected_workbench_behavior": "be careful"
}
```

Expected error: `FIXTURE_NOT_TESTABLE`.

Links: eval fixture pack, `evaluate_step`, EVAL-01.

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| any required object missing | clear |
| fields but no examples | clear |
| valid examples but no invalid examples | clear |
| no status enum for stateful objects | clear |
| no invariant | clear |
| no link to surface/API/test | clear |
| implementation readiness claimed | clear |

## Final Verdict

```text
PASS
```

## Explicit Non-Claims

These schemas are design contracts and examples. They do not claim validators, storage, CLI,
implementation tests, implementation readiness, production readiness, Phase 7 acceptance, BGS
correctness, or corrected-model status.
