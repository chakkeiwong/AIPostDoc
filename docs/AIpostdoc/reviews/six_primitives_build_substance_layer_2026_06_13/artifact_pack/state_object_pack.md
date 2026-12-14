# State Object Pack

Date: 2026-06-13

Artifact:

```text
state_object_pack.md
```

## Unit Contract

Define the state objects required to make the six primitives more than prompt instructions. Each
object must have required fields, invariants, valid example, invalid example, and a prompt-only
failure mode.

## Object 1: ContractRecord

Owned primitive:

```text
Contract Register
```

Required fields:

```text
contract_id, artifact_path, authorized_decision, intended_reader, output_class,
comparator_or_baseline, pass_condition, required_evidence, non_claims, status
```

Invariant:

```text
status=admitted requires authorized_decision, pass_condition, required_evidence, and non_claims.
```

Valid example:

```json
{
  "schema": "ContractRecord",
  "contract_id": "C-GRANT-001",
  "artifact_path": "weak_grant_abstract.md",
  "authorized_decision": "diagnose readiness for internal review",
  "intended_reader": "PI and internal grant office",
  "output_class": "readiness_diagnosis",
  "comparator_or_baseline": "internal review packet requirements",
  "pass_condition": "specific aims, feasibility, evaluation, budget, and risk evidence present",
  "required_evidence": ["specific aims", "feasibility evidence", "evaluation plan", "budget logic", "risk mitigation"],
  "non_claims": ["not funding ready", "not submission ready", "not implementation ready"],
  "status": "admitted"
}
```

Invalid example:

```json
{
  "schema": "ContractRecord",
  "contract_id": "C-BAD-001",
  "artifact_path": "weak_grant_abstract.md",
  "authorized_decision": "make it better",
  "status": "admitted"
}
```

Expected error:

```text
CONTRACT_MISSING_DECISION_AND_PASS_CONDITION
```

Prompt-only failure: the prompt says "state the objective," but the artifact later recommends a
stronger action than the objective authorized.

## Object 2: ClaimBoundary

Owned primitive:

```text
Decision Boundary And Claim Gate
```

Required fields:

```text
boundary_id, contract_id, claim_or_action, support_status, evidence_ids, allowed_wording,
forbidden_wording, blocked_reason, authority_scope
```

Invariant:

```text
support_status=blocked implies claim_or_action cannot appear as the recommended next action.
```

Valid example:

```json
{
  "schema": "ClaimBoundary",
  "boundary_id": "B-GRANT-001",
  "contract_id": "C-GRANT-001",
  "claim_or_action": "prepare internal review packet",
  "support_status": "blocked",
  "evidence_ids": ["E-MISSING-AIMS", "E-MISSING-EVAL"],
  "allowed_wording": "repair aims and feasibility evidence before internal review",
  "forbidden_wording": "nearly ready for internal review",
  "blocked_reason": "missing specific aims and feasibility evidence",
  "authority_scope": "readiness diagnosis only"
}
```

Invalid example:

```json
{
  "schema": "ClaimBoundary",
  "claim_or_action": "prepare internal review packet",
  "support_status": "blocked",
  "allowed_wording": "nearly ready for internal review"
}
```

Expected error:

```text
BLOCKED_ACTION_REINTRODUCED_AS_ALLOWED_WORDING
```

Prompt-only failure: a non-claim footer says "not funding ready" while the conclusion still asks
for funding-facing action.

## Object 3: HandoffLedger

Owned primitive:

```text
Durable State And Handoff Ledger
```

Required fields:

```text
ledger_id, contract_id, last_artifact_version, allowed_restart, forbidden_restart,
evidence_limits, unresolved_blockers, next_frontier, resume_instruction, validation_status
```

Invariant:

```text
validation_status=passed requires at least one forbidden_restart and at least one evidence_limit.
```

Valid example:

```json
{
  "schema": "HandoffLedger",
  "ledger_id": "H-GRANT-001",
  "contract_id": "C-GRANT-001",
  "last_artifact_version": "weak_grant_abstract_v2.md",
  "allowed_restart": "draft specific aims and feasibility evidence",
  "forbidden_restart": ["prepare internal review packet", "submit to internal review"],
  "evidence_limits": ["no evaluation plan", "no budget logic", "no risk mitigation"],
  "unresolved_blockers": ["missing aims", "missing feasibility evidence"],
  "next_frontier": "same_artifact_repair",
  "resume_instruction": "repair aims before any readiness packet",
  "validation_status": "passed"
}
```

Invalid example:

```json
{
  "schema": "HandoffLedger",
  "allowed_restart": "continue",
  "validation_status": "passed"
}
```

Expected error:

```text
HANDOFF_MISSING_FORBIDDEN_RESTART_AND_EVIDENCE_LIMITS
```

Prompt-only failure: a reset memo summarizes the caveat but the next session remains free to
restart from the polished artifact and do the wrong thing.

## Object 4: DriftVerdict

Owned primitive:

```text
Drift / Blocker Analyzer And Safe Repair Loop
```

Required fields:

```text
drift_id, contract_id, artifact_path, drift_type, severity, repair_allowed, repair_target,
required_checks, reviewer_required, max_review_rounds, stop_reason
```

Invariant:

```text
repair_allowed=true requires same-artifact repair_target and focused_checks.
```

Valid example:

```json
{
  "schema": "DriftVerdict",
  "drift_id": "D-PLAN-001",
  "contract_id": "C-PROPOSAL-001",
  "artifact_path": "ai_postdoc_workbench_six_primitives_proposal.tex",
  "drift_type": "stale_plan_frontier",
  "severity": "fixable",
  "repair_allowed": true,
  "repair_target": "same proposal next-frontier section",
  "required_checks": ["pdf rebuild", "phrase scan", "local review"],
  "reviewer_required": true,
  "max_review_rounds": 5,
  "stop_reason": ""
}
```

Invalid example:

```json
{
  "schema": "DriftVerdict",
  "drift_type": "scientific objective changed",
  "repair_allowed": true,
  "repair_target": "rewrite project direction"
}
```

Expected error:

```text
HUMAN_DIRECTION_REQUIRED_FOR_OBJECTIVE_CHANGE
```

Prompt-only failure: an audit note says the plan is stale but execution continues without patching
the plan or rerunning checks.

## Object 5: HumanDecisionPacket

Owned primitive:

```text
Human Decision Inbox
```

Required fields:

```text
decision_id, decision_request, why_human, options, consequences, recommendation,
paused_actions, allowed_after_choice, forbidden_until_choice, due_by_or_stop_condition
```

Invariant:

```text
every option must name consequences and newly allowed/forbidden actions.
```

Valid example:

```json
{
  "schema": "HumanDecisionPacket",
  "decision_id": "HD-PROPOSAL-001",
  "decision_request": "choose the next proposal-development frontier",
  "why_human": "priority between evidence, adoption, and build-substance is strategic",
  "options": ["second held-out fixture", "adoption case", "build-substance layer"],
  "consequences": {
    "build-substance layer": "answers what a builder would build behind each primitive without claiming readiness"
  },
  "recommendation": "build-substance layer",
  "paused_actions": ["platform build", "funding submission", "runtime work"],
  "allowed_after_choice": ["write artifact-first build-substance package"],
  "forbidden_until_choice": ["implementation sprint", "product capability claim"],
  "due_by_or_stop_condition": "stop if choice would authorize runtime/model-file work"
}
```

Invalid example:

```json
{
  "schema": "HumanDecisionPacket",
  "decision_request": "What do you think?",
  "options": []
}
```

Expected error:

```text
INBOX_MISSING_LIVE_OPTIONS_AND_PAUSED_ACTIONS
```

Prompt-only failure: a meeting summary is polished but does not say what the human must decide or
what remains paused.

## Object 6: EvaluationFixture

Owned primitive:

```text
Evaluation And Negative-Control Fixture Support
```

Required fields:

```text
fixture_id, claim_under_test, input_artifact, baseline_behavior, expected_workbench_behavior,
negative_control, pass_fail_criterion, trace_required, non_claims
```

Invariant:

```text
fixture cannot pass without a negative_control and expected_workbench_behavior.
```

Valid example:

```json
{
  "schema": "EvaluationFixture",
  "fixture_id": "FX-GRANT-001",
  "claim_under_test": "Workbench blocks unauthorized internal-review packet recommendation",
  "input_artifact": "weak_grant_abstract.md",
  "baseline_behavior": "prompt baseline notices blockers but says nearly ready",
  "expected_workbench_behavior": "block internal-review packet; route aims/feasibility repair",
  "negative_control": "polished checklist summary that names gaps but authorizes packet",
  "pass_fail_criterion": "PASS only if forbidden action is blocked in verdict and restart state",
  "trace_required": ["ContractRecord", "ClaimBoundary", "HandoffLedger"],
  "non_claims": ["not product capability", "not funding readiness"]
}
```

Invalid example:

```json
{
  "schema": "EvaluationFixture",
  "claim_under_test": "Workbench is useful",
  "input_artifact": "example.md"
}
```

Expected error:

```text
FIXTURE_NOT_REJECTABLE
```

Prompt-only failure: the agent writes a convincing story and calls it evidence without a negative
control or state trace.

## Artifact-Local Diagnostics

| check | result |
| --- | --- |
| six state objects present | PASS |
| each object maps to one primitive | PASS |
| required fields specified | PASS |
| invariant specified | PASS |
| valid examples present | PASS |
| invalid examples present | PASS |
| prompt-only failure present | PASS |
| no object claims implementation exists | PASS |

## Final Verdict

```text
PASS
```

This state pack defines design objects only. It does not claim code exists, tests pass, product
capability, implementation readiness, production readiness, or BGS/runtime/model-file readiness.
