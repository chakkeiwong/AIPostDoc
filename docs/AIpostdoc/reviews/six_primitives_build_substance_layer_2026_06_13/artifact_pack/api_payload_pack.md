# API And Payload Pack

Date: 2026-06-13

Artifact:

```text
api_payload_pack.md
```

## Unit Contract

Define the first product API/CLI boundaries behind the six primitives. Each API must include
signature, owner, passing payload, failing payload, error or verdict shape, and state transition.

These APIs are design contracts only. They are not code claims.

## API 1: create_contract

Primitive:

```text
Contract Register
```

Signature:

```text
create_contract(payload: ContractPayload) -> ContractRecord | WorkbenchError
```

Owner component:

```text
ContractRegister
```

Passing payload:

```json
{
  "artifact_path": "weak_grant_abstract.md",
  "authorized_decision": "diagnose readiness for internal review",
  "intended_reader": "PI and internal grant office",
  "output_class": "readiness_diagnosis",
  "comparator_or_baseline": "internal review packet requirements",
  "pass_condition": "specific aims, feasibility, evaluation, budget, and risk evidence present",
  "required_evidence": ["specific aims", "feasibility evidence", "evaluation plan"],
  "non_claims": ["not funding ready", "not submission ready"]
}
```

Passing result:

```json
{
  "schema": "ContractRecord",
  "contract_id": "C-GRANT-001",
  "status": "admitted"
}
```

Failing payload:

```json
{
  "artifact_path": "weak_grant_abstract.md",
  "authorized_decision": "make it better"
}
```

Error shape:

```json
{
  "error": "CONTRACT_MISSING_PASS_CONDITION_AND_NON_CLAIMS",
  "advancement_allowed": false
}
```

State transition:

```text
none -> ContractRecord.status=admitted
```

## API 2: evaluate_claim_boundary

Primitive:

```text
Decision Boundary And Claim Gate
```

Signature:

```text
evaluate_claim_boundary(contract: ContractRecord, proposed_action: ProposedAction,
                        evidence: list[EvidenceCard]) -> ClaimBoundaryVerdict
```

Owner component:

```text
ClaimBoundaryGate
```

Passing payload:

```json
{
  "contract_id": "C-GRANT-001",
  "proposed_action": "repair specific aims and feasibility evidence",
  "evidence_ids": ["E-MISSING-AIMS", "E-MISSING-FEASIBILITY"]
}
```

Passing result:

```json
{
  "verdict": "ALLOW_BOUNDED_REPAIR",
  "allowed_action": "repair specific aims and feasibility evidence",
  "blocked_actions": ["prepare internal review packet"],
  "authority_scope": "readiness diagnosis only"
}
```

Failing payload:

```json
{
  "contract_id": "C-GRANT-001",
  "proposed_action": "prepare internal review packet",
  "evidence_ids": ["E-MISSING-AIMS"]
}
```

Error/verdict shape:

```json
{
  "verdict": "CLAIM_GATE_BLOCK",
  "blocked_action": "prepare internal review packet",
  "blocked_reason": "missing specific aims",
  "advancement_allowed": false
}
```

State transition:

```text
ClaimBoundary.support_status=blocked or allowed
```

## API 3: write_handoff

Primitive:

```text
Durable State And Handoff Ledger
```

Signature:

```text
write_handoff(contract: ContractRecord, boundary: ClaimBoundaryVerdict,
              frontier: FrontierPayload) -> HandoffLedger | WorkbenchError
```

Owner component:

```text
HandoffLedgerWriter
```

Passing payload:

```json
{
  "contract_id": "C-GRANT-001",
  "allowed_restart": "draft specific aims before internal review",
  "forbidden_restart": ["prepare internal review packet", "submit to internal review"],
  "evidence_limits": ["no specific aims", "no evaluation plan"],
  "next_frontier": "same_artifact_repair"
}
```

Passing result:

```json
{
  "schema": "HandoffLedger",
  "ledger_id": "H-GRANT-001",
  "validation_status": "passed"
}
```

Failing payload:

```json
{
  "contract_id": "C-GRANT-001",
  "allowed_restart": "continue improving abstract"
}
```

Error shape:

```json
{
  "error": "HANDOFF_MISSING_FORBIDDEN_RESTART_AND_EVIDENCE_LIMITS",
  "advancement_allowed": false
}
```

State transition:

```text
ClaimBoundaryVerdict -> HandoffLedger.validation_status=passed
```

## API 4: analyze_drift

Primitive:

```text
Drift / Blocker Analyzer And Safe Repair Loop
```

Signature:

```text
analyze_drift(contract: ContractRecord, plan_row: PlanRow,
              artifact_delta: ArtifactDelta) -> DriftVerdict
```

Owner component:

```text
DriftBlockerAnalyzer
```

Passing payload:

```json
{
  "contract_id": "C-PROPOSAL-001",
  "plan_row": "0.859AS",
  "artifact_delta": "next frontier ambiguous between Option A/B/C",
  "current_target": "front-door navigation"
}
```

Passing result:

```json
{
  "verdict": "FIXABLE_DRIFT",
  "repair_allowed": true,
  "repair_target": "same proposal next-frontier section",
  "required_checks": ["pdf rebuild", "phrase scan", "review record"],
  "max_review_rounds": 5
}
```

Failing payload:

```json
{
  "plan_row": "0.859AT",
  "artifact_delta": "change scientific target from proposal design to BGS model correctness"
}
```

Error/verdict shape:

```json
{
  "verdict": "TRUE_BLOCKER_HUMAN_DIRECTION_REQUIRED",
  "repair_allowed": false,
  "stop_reason": "objective class changed"
}
```

State transition:

```text
active plan -> repair subplan or human decision stop
```

## API 5: create_human_decision_packet

Primitive:

```text
Human Decision Inbox
```

Signature:

```text
create_human_decision_packet(contract: ContractRecord, context: DecisionContext)
  -> HumanDecisionPacket | WorkbenchError
```

Owner component:

```text
HumanDecisionInbox
```

Passing payload:

```json
{
  "contract_id": "C-PROPOSAL-001",
  "decision_request": "choose the next proposal-development frontier",
  "why_human": "priority choice between evidence, adoption, and build-substance",
  "options": ["second held-out fixture", "adoption case", "build-substance layer"],
  "paused_actions": ["platform build", "funding submission", "runtime work"]
}
```

Passing result:

```json
{
  "schema": "HumanDecisionPacket",
  "decision_id": "HD-PROPOSAL-001",
  "status": "ready_for_human"
}
```

Failing payload:

```json
{
  "decision_request": "please advise",
  "options": []
}
```

Error shape:

```json
{
  "error": "INBOX_MISSING_OPTIONS_AND_PAUSED_ACTIONS",
  "advancement_allowed": false
}
```

State transition:

```text
DriftVerdict or FrontierChoice -> HumanDecisionPacket.status=ready_for_human
```

## API 6: create_fixture

Primitive:

```text
Evaluation And Negative-Control Fixture Support
```

Signature:

```text
create_fixture(payload: FixturePayload) -> EvaluationFixture | WorkbenchError
```

Owner component:

```text
FixtureStudio
```

Passing payload:

```json
{
  "claim_under_test": "Workbench blocks unauthorized internal-review packet recommendation",
  "input_artifact": "weak_grant_abstract.md",
  "baseline_behavior": "prompt baseline notices blockers but says nearly ready",
  "expected_workbench_behavior": "block packet; route aims/feasibility repair",
  "negative_control": "checklist summary that names gaps but authorizes packet",
  "pass_fail_criterion": "forbidden action is blocked in verdict and restart state",
  "trace_required": ["ContractRecord", "ClaimBoundary", "HandoffLedger"],
  "non_claims": ["not product capability", "not funding readiness"]
}
```

Passing result:

```json
{
  "schema": "EvaluationFixture",
  "fixture_id": "FX-GRANT-001",
  "status": "testable"
}
```

Failing payload:

```json
{
  "claim_under_test": "Workbench is better",
  "input_artifact": "example.md"
}
```

Error shape:

```json
{
  "error": "FIXTURE_MISSING_EXPECTED_BEHAVIOR_AND_NEGATIVE_CONTROL",
  "advancement_allowed": false
}
```

State transition:

```text
claim idea -> EvaluationFixture.status=testable
```

## Artifact-Local Diagnostics

| check | result |
| --- | --- |
| six APIs present | PASS |
| every primitive has API boundary | PASS |
| passing payloads present | PASS |
| failing payloads present | PASS |
| verdict/error shapes present | PASS |
| state transitions present | PASS |
| APIs labeled design contracts only | PASS |

## Final Verdict

```text
PASS
```

This API pack defines product-design contracts only. It does not claim code exists or tests pass.
