# State Transition Fixture Pack

## Unit Contract

Create before/after state fixtures for:

```text
trace_id=TRACE-V5-001
```

Required objects:

- `ObjectiveContract`;
- `DefectResponse`;
- `StepVerdict`;
- `ReviewEvent`;
- `FrontierItem`.

Each object must include before state, triggering action, after state, invariant preserved, and
forbidden transition rejected. These fixtures are design examples, not executed state-machine
tests.

## ObjectiveContract Transition

Lineage:

```text
trace_id=TRACE-V5-001
triggering_command_id=CMD-V5-001
triggering_api_call_id=API-V5-admit_task-001
source_event_id=EVT-V5-001
object_id=OC-V5-001
before_version=absent
after_version=v1
```

Before state:

```json
{
  "objective_contracts": {}
}
```

After state:

```json
{
  "object_id": "OC-V5-001",
  "object_version": "v1",
  "trace_id": "TRACE-V5-001",
  "lane": "industrial-design",
  "target": "v5_worked_product_trace_thesis_pdf_review",
  "status": "active",
  "non_claims": ["PATH-A code existence", "implementation readiness", "production readiness"]
}
```

Invariant preserved:

```text
An active objective must name lane, target, reader delta, and non-claims before defect intake.
```

Forbidden transition rejected:

```text
absent -> active with target=implementation_readiness is rejected as WRONG_LANE_OR_FORBIDDEN_TARGET.
```

## DefectResponse Transition

Lineage:

```text
trace_id=TRACE-V5-001
triggering_command_id=CMD-V5-005
triggering_api_call_id=API-V5-repair_defect-001
source_event_id=EVT-V5-004
object_id=DR-V5-001
before_version=v1
after_version=v2
```

Before state:

```json
{
  "object_id": "DR-V5-001",
  "object_version": "v1",
  "status": "ready_for_diagnostic",
  "api_failure_payload_ref": null,
  "event_linkage_ref": null,
  "builder_test_ref": null
}
```

After state:

```json
{
  "object_id": "DR-V5-001",
  "object_version": "v2",
  "previous_version": "v1",
  "status": "ready_for_diagnostic",
  "api_failure_payload_ref": "API-V5-evaluate_step-001.failure_response",
  "event_linkage_ref": "EVT-V5-003 -> EVT-V5-004",
  "builder_test_ref": "tests/test_trace_lineage.py::test_missing_lineage_blocks_advancement"
}
```

Invariant preserved:

```text
Repair creates a new version of the same DefectResponse; it does not create a fresh unrelated row.
```

Forbidden transition rejected:

```text
DR-V5-001@v1 BLOCK -> route_review is rejected because SV-V5-001@v1 has advancement_allowed=false.
```

## StepVerdict Transition

Lineage:

```text
trace_id=TRACE-V5-001
triggering_command_id=CMD-V5-006
triggering_api_call_id=API-V5-evaluate_step-002
source_event_id=EVT-V5-005
object_id=SV-V5-002
before_version=absent
after_version=v1
```

Before state:

```json
{
  "latest_verdict_for_DR-V5-001": "SV-V5-001@v1",
  "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
  "advancement_allowed": false
}
```

After state:

```json
{
  "object_id": "SV-V5-002",
  "object_version": "v1",
  "evaluated_object_id": "DR-V5-001",
  "evaluated_object_version": "v2",
  "verdict": "PASS",
  "advancement_allowed": true,
  "failed_vetoes": [],
  "next_allowed_action": "route_review"
}
```

Invariant preserved:

```text
Only the latest verdict for the repaired object version may unlock review routing.
```

Forbidden transition rejected:

```text
SV-V5-001@v1 BLOCK -> generate_thesis is rejected even if the defect prose looks polished.
```

## ReviewEvent Transition

Lineage:

```text
trace_id=TRACE-V5-001
triggering_command_id=CMD-V5-007
triggering_api_call_id=API-V5-route_review-001
source_event_id=EVT-V5-006
object_id=RV-V5-001
before_version=absent
after_version=v1
```

Before state:

```json
{
  "review_events": {},
  "basis_step_verdict": "SV-V5-002@v1",
  "basis_advancement_allowed": true
}
```

After state:

```json
{
  "object_id": "RV-V5-001",
  "object_version": "v1",
  "review_target": "v5_product_reality_trace_package_review",
  "basis_step_verdict": "SV-V5-002@v1",
  "authority_scope": "trace package only",
  "blocked_claims": ["PATH-A code exists", "implementation readiness", "production readiness"],
  "status": "review_routed"
}
```

Invariant preserved:

```text
Review authority is scoped to the target named in the ReviewEvent.
```

Forbidden transition rejected:

```text
RV-V5-001 ACCEPT -> implementation_readiness is rejected because the authority scope is trace package only.
```

## FrontierItem Transition

Lineage:

```text
trace_id=TRACE-V5-001
triggering_command_id=CMD-V5-008
triggering_api_call_id=API-V5-record_frontier-001
source_event_id=EVT-V5-007
object_id=FI-V5-001
before_version=absent
after_version=v1
```

Before state:

```json
{
  "frontiers": {},
  "review_event_id": "RV-V5-001",
  "review_status": "review_routed"
}
```

After state:

```json
{
  "object_id": "FI-V5-001",
  "object_version": "v1",
  "review_event_id": "RV-V5-001",
  "status": "open_pending_review_result",
  "next_action_if_accept": "edit build_thesis_monograph.py from v5_thesis_integration_map.md",
  "next_action_if_block": "repair named package artifact",
  "blocked_actions": [
    "write thesis prose before package review acceptance",
    "claim implementation readiness",
    "restore appendix"
  ]
}
```

Invariant preserved:

```text
An open frontier must name both the accept route and the block repair route.
```

Forbidden transition rejected:

```text
open_pending_review_result -> broad_rewrite is rejected because no package acceptance event exists.
```

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| ObjectiveContract before/after fixture present | PASS |
| DefectResponse before/after fixture present | PASS |
| StepVerdict before/after fixture present | PASS |
| ReviewEvent before/after fixture present | PASS |
| FrontierItem before/after fixture present | PASS |
| Every object has trace, command, API, event, object, and version lineage | PASS |
| Every object has invariant | PASS |
| Every object has forbidden transition | PASS |
| Fixtures resolve to transcript and API rows | PASS |
| Appendix restored | PASS: no |
| Implementation readiness claimed | PASS: no |

## Same-Artifact Repair Log

```text
No repair required. All required state transitions include before/after states and forbidden
transitions.
```

## Final Verdict

```text
PASS
```
