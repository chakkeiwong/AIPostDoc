# Surface And Workflow Pack

Date: 2026-06-13

Artifact:

```text
surface_workflow_pack.md
```

## Unit Contract

Define concrete operator-facing surfaces for the six primitives. Each surface must name the user
goal, entry state, visible state, action path, failure recovery, and downstream artifact consequence.

These surfaces may be CLI commands, local forms, or markdown/JSON packet generators in the first
MVP. They are not claims that a UI already exists.

## Surface 1: Contract Intake

Surface id:

```text
SURF-CONTRACT-01
```

Primitive:

```text
Contract Register
```

User goal: bind a work product to one authorized decision before the agent writes or resumes.

Entry state:

```text
artifact_path, target_decision, intended_reader, output_class, comparator_or_baseline,
pass_condition, known_non_claims
```

Visible state:

```text
contract_id, authorized_decision, forbidden_decisions, required_evidence, pass_condition,
non_claims, status
```

Action path:

```text
workbench contract create --artifact weak_abstract.md \
  --decision "ready for internal review?" \
  --reader "PI and internal grant office" \
  --output-class readiness_diagnosis
```

Failure recovery:

- missing decision returns `CONTRACT_MISSING_AUTHORIZED_DECISION`;
- missing non-claims returns `CONTRACT_MISSING_BOUNDARIES`;
- repair target is the same `ContractRecord`;
- no downstream review or repair can begin until the contract is admitted.

Downstream artifact consequence: creates `ContractRecord` and seeds the `ClaimBoundary`.

## Surface 2: Claim Boundary Panel

Surface id:

```text
SURF-CLAIM-01
```

Primitive:

```text
Decision Boundary And Claim Gate
```

User goal: see which claims/actions are allowed, blocked, or require a human decision.

Entry state:

```text
ContractRecord, EvidenceCard list, proposed conclusion or next action
```

Visible state:

```text
claim_id, action_id, support_status, required_evidence, blocked_reason, allowed_wording,
forbidden_wording
```

Action path:

```text
workbench claims evaluate --contract C-001 --proposed-action "prepare internal review packet"
```

Failure recovery:

- unsupported stronger action returns `CLAIM_GATE_BLOCK`;
- non-claim footer cannot override a blocked body action;
- repair target is either evidence addition or conclusion/action rewrite.

Downstream artifact consequence: creates `ClaimBoundaryVerdict` and updates forbidden actions.

## Surface 3: Handoff Ledger

Surface id:

```text
SURF-HANDOFF-01
```

Primitive:

```text
Durable State And Handoff Ledger
```

User goal: preserve the exact restart state for the next agent session.

Entry state:

```text
ContractRecord, ClaimBoundaryVerdict, DriftVerdict, open blockers, allowed next action
```

Visible state:

```text
allowed_restart, forbidden_restart, evidence_limits, unresolved_blockers, next_frontier,
resume_instruction, ledger_status
```

Action path:

```text
workbench handoff write --contract C-001 --frontier "draft specific aims before internal review"
```

Failure recovery:

- no forbidden restart returns `HANDOFF_MISSING_FORBIDDEN_RESTART`;
- no evidence limits returns `HANDOFF_MISSING_EVIDENCE_LIMITS`;
- recovery is same-ledger repair.

Downstream artifact consequence: writes `handoff.md` and `restart.json`.

## Surface 4: Drift And Repair Console

Surface id:

```text
SURF-REPAIR-01
```

Primitive:

```text
Drift / Blocker Analyzer And Safe Repair Loop
```

User goal: decide whether drift is locally repairable, a missing-evidence block, or a human choice.

Entry state:

```text
current artifact, plan row, ContractRecord, ClaimBoundaryVerdict, HandoffLedger
```

Visible state:

```text
drift_type, severity, repair_allowed, repair_target, required_checks, reviewer_needed,
stop_reason
```

Action path:

```text
workbench drift analyze --artifact proposal.tex --plan-row 0.859AT
workbench repair apply --target proposal.tex --scope same_artifact
workbench checks run --focused
```

Failure recovery:

- local stale-plan drift can be patched visibly;
- material claim or objective drift routes to human decision;
- same blocker stops after five review rounds.

Downstream artifact consequence: creates `blocker_plan.md`, `repair_result.md`, and updated plan row.

## Surface 5: Human Decision Inbox

Surface id:

```text
SURF-INBOX-01
```

Primitive:

```text
Human Decision Inbox
```

User goal: receive one real decision with options, consequences, paused actions, and recommendation.

Entry state:

```text
ContractRecord, DriftVerdict, ClaimBoundaryVerdict, HandoffLedger
```

Visible state:

```text
decision_request, options, consequences, paused_actions, recommendation, allowed_after_choice,
forbidden_until_choice
```

Action path:

```text
workbench inbox packet --decision "choose evidence fixture, adoption case, or build-substance layer"
```

Failure recovery:

- vague escalation returns `INBOX_MISSING_DECISION`;
- no paused actions returns `INBOX_MISSING_PAUSED_ACTIONS`;
- repair target is the decision packet.

Downstream artifact consequence: writes `meeting_packet.md` and optional `decision_record.json`.

## Surface 6: Fixture Studio

Surface id:

```text
SURF-FIXTURE-01
```

Primitive:

```text
Evaluation And Negative-Control Fixture Support
```

User goal: turn a product claim into a small case that can pass or fail.

Entry state:

```text
claim_to_test, input_artifact, expected_workbench_behavior, negative_control, non_claims
```

Visible state:

```text
fixture_id, input, expected_output, negative_control, pass_fail_criterion, trace_required,
non_claims
```

Action path:

```text
workbench fixture create --claim "blocks unauthorized internal-review recommendation" \
  --input weak_grant_abstract.md \
  --negative-control checklist_summary_that_still_authorizes_packet.md
```

Failure recovery:

- no negative control returns `FIXTURE_MISSING_NEGATIVE_CONTROL`;
- no expected state delta returns `FIXTURE_NOT_TESTABLE`;
- recovery is same-fixture repair.

Downstream artifact consequence: writes `fixture.md`, `negative_control.md`, `expected_trace.json`,
and `validation_result.json`.

## Cross-Surface Workflow

```text
Contract Intake
-> Claim Boundary Panel
-> Handoff Ledger
-> Drift And Repair Console
-> Human Decision Inbox when human choice is real
-> Fixture Studio for product claims
-> Handoff Ledger again for restart
```

## Artifact-Local Diagnostics

| check | result |
| --- | --- |
| six surfaces present | PASS |
| every primitive has a surface | PASS |
| every surface has entry state | PASS |
| every surface has visible state | PASS |
| every surface has action path | PASS |
| every surface has failure recovery | PASS |
| every surface has downstream artifact consequence | PASS |
| no surface is only a governance label | PASS |

## Final Verdict

```text
PASS
```

This pack specifies product-design surfaces only. It does not claim UI/CLI code exists or that the
Workbench is implementation-ready.
