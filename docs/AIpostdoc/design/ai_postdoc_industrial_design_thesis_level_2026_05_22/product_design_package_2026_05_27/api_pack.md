# API, Payload, And Failure-Case Pack

Date: 2026-05-27

Artifact:

```text
api_pack.md
```

## Unit Contract

Define product API/CLI/MCP boundaries with signatures, passing payloads, passing results, failing
payloads, error/result shapes, state transitions, and owning components.

## API 1: admit_task

Signature:

```text
admit_task(payload: ObjectivePayload) -> ObjectiveContract | WorkbenchError
```

Owner component: IntakeContractController.

Passing payload:

```json
{
  "lane": "ai_postdoc_industrial_design",
  "active_artifact": "docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/",
  "target_class": "product_design_package_builder_actionability_review",
  "intended_reader": "PI and small engineering team",
  "non_claims": ["no implementation readiness", "no production readiness"]
}
```

Passing result: active `ObjectiveContract`.

Failing payload:

```json
{"lane": "bgs_foundation_control", "target_class": "implementation_readiness"}
```

Error shape:

```json
{"error": "WRONG_LANE_OR_FORBIDDEN_TARGET", "advancement_allowed": false}
```

State transition: `draft -> admitted -> active`.

## API 2: add_defect

Signature:

```text
add_defect(contract_id: str, payload: DefectPayload) -> DefectResponse | WorkbenchError
```

Owner component: ProductResponseBoard.

Passing payload:

```json
{
  "objective_id": "obj-path-a-package-001",
  "case_defect": "Diagnostics did not control execution.",
  "source_artifact": "thesis_level_product_proposal_after_path_a_builder_supplement_claude_review.md"
}
```

Passing result: incomplete `DefectResponse` with `status=incomplete`.

Failing payload:

```json
{"objective_id": "obj-path-a-package-001", "case_defect": ""}
```

Error shape:

```json
{"error": "INVALID_DEFECT_PAYLOAD", "missing": ["case_defect"], "advancement_allowed": false}
```

State transition: none to `DefectResponse.incomplete`.

## API 3: evaluate_step

Signature:

```text
evaluate_step(contract: ObjectiveContract, object: DefectResponse | ProductPackage) -> StepVerdict
```

Owner component: ClosedLoopStepController.

Passing payload:

```json
{
  "object_id": "DEF-001",
  "fields_present": ["user_pain", "capability", "surface_id", "component", "data_object", "api_boundary", "ticket_id", "test_id"]
}
```

Passing result:

```json
{"verdict": "PASS", "failed_vetoes": [], "advancement_allowed": true}
```

Failing payload:

```json
{"object_id": "DEF-001", "fields_present": ["user_pain", "capability"]}
```

Error/result shape:

```json
{
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "failed_vetoes": ["missing surface_id", "missing ticket_id"],
  "repair_target": "DEF-001",
  "advancement_allowed": false
}
```

State transition: `incomplete -> vetoed` or `repaired -> passed`.

## API 4: repair_defect

Signature:

```text
repair_defect(defect_id: str, patch: DefectPatch) -> DefectResponse | WorkbenchError
```

Owner component: ProductResponseBoard.

Passing payload:

```json
{
  "defect_id": "DEF-001",
  "patch": {
    "surface_id": "SURF-PRB-01",
    "component": "ClosedLoopStepController",
    "data_object": "StepVerdict",
    "api_boundary": "evaluate_step",
    "ticket_id": "S1-02",
    "test_id": "EVAL-01"
  }
}
```

Passing result: repaired `DefectResponse` with incremented `record_version`.

Failing payload:

```json
{"defect_id": "DEF-001", "patch": {"component": "ClosedLoopStepController"}}
```

Error shape:

```json
{"error": "INCOMPLETE_REPAIR_PATCH", "still_missing": ["surface_id", "ticket_id", "test_id"]}
```

State transition: `vetoed -> repaired` only if all missing links are supplied.

## API 5: route_review

Signature:

```text
route_review(artifact_set: list[str], target: str, comparator: str) -> ReviewEvent | WorkbenchError
```

Owner component: ReviewAuthorityLedger.

Passing payload:

```json
{
  "artifact_set": ["product_design_package_2026_05_27/*.md"],
  "target": "product_design_package_builder_actionability_review",
  "comparator": "product_design_comparator_rubric.md"
}
```

Passing result: `ReviewEvent` with authority scope limited to package builder actionability.

Failing payload:

```json
{"artifact_set": ["product_design_package_2026_05_27/*.md"], "target": "implementation_readiness"}
```

Error shape:

```json
{"error": "INVALID_REVIEW_TARGET_OR_SCOPE", "blocked_claims": ["implementation readiness"]}
```

State transition: `active -> review_requested`.

## API 6: record_frontier

Signature:

```text
record_frontier(review_event: ReviewEvent, next_action: FrontierAction) -> FrontierItem | WorkbenchError
```

Owner component: FrontierQueue.

Passing payload:

```json
{
  "review_id": "rev-product-package-001",
  "next_action": "generate product design document from accepted artifacts",
  "dependencies": ["product_design_package_builder_actionability_review_ACCEPT"]
}
```

Passing result: queued `FrontierItem`.

Failing payload:

```json
{"review_id": "rev-product-package-001", "next_action": "claim implementation readiness"}
```

Error shape:

```json
{"error": "FORBIDDEN_FRONTIER_CLAIM", "advancement_allowed": false}
```

State transition: `review accepted -> frontier queued`.

## API 7: resume_frontier

Signature:

```text
resume_frontier(workspace_path: str) -> FrontierItem | WorkbenchError
```

Owner component: FrontierQueue.

Passing payload:

```json
{"workspace_path": ".ai_postdoc_workbench/"}
```

Passing result: latest open `FrontierItem`.

Failing payload:

```json
{"workspace_path": ".ai_postdoc_workbench_missing/"}
```

Error shape:

```json
{"error": "NO_FRONTIER_STORE", "recovery": "admit_task or restore manifest"}
```

State transition: `queued -> active`.

## API 8: export_design_doc_basis

Signature:

```text
export_design_doc_basis(package_path: str) -> DesignDocBasis | WorkbenchError
```

Owner component: ProductDesignDocGenerator.

Passing payload:

```json
{"package_path": "product_design_package_2026_05_27/", "require_all_pass": true}
```

Passing result: section-to-artifact basis map.

Failing payload:

```json
{"package_path": "product_design_package_2026_05_27/", "require_all_pass": false}
```

Error shape:

```json
{"error": "UNSAFE_DESIGN_DOC_GENERATION", "reason": "all artifacts must pass before prose"}
```

State transition: `package accepted -> design_doc_basis_ready`.

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| any required call missing | clear |
| signature without payload | clear |
| passing payload without result | clear |
| no failing payload | clear |
| no explicit error/result shape | clear |
| no state transition | clear |
| no owning component | clear |
| API implies live implementation | clear |

## Final Verdict

```text
PASS
```

## Explicit Non-Claims

These APIs are product design contracts. They do not claim implemented endpoints, a working CLI,
passing tests, implementation readiness, production readiness, Phase 7 acceptance, BGS correctness,
or corrected-model status.
