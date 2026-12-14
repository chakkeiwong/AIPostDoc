# The Six Primitives: What We Would Actually Build

Date: 2026-06-13

Artifact:

```text
build_substance_layer.md
```

## Why This Layer Exists

The proposal now has a human front door and a defensible six-primitives architecture. That is still
not enough. A skeptical reviewer can fairly say:

```text
This sounds thoughtful, but what is the product? Could I get the same thing with a better prompt,
a reusable skill file, and a checklist?
```

This layer answers that question in concrete product language. The answer is not that prompts are
bad. Good prompts are part of the system. The answer is that Workbench adds typed state,
transition checks, saved frontiers, negative controls, and authority boundaries that a prompt can
request but cannot reliably enforce across artifacts and restarts.

The recommended first build is modest:

```text
a local CLI/library plus markdown/JSON state package for one repository and one active work product
```

It is not a platform. It is not a funding-ready build plan. It is a small harness that can test
whether the wrong next action becomes unavailable.

## Primitive 1: Contract Register

### What It Does

The Contract Register captures the decision before the agent starts writing. It records the
artifact, intended reader, authorized decision, output class, comparator or baseline, pass
condition, required evidence, and non-claims.

In plain language: it asks, "What question are we allowed to answer here?" and then makes later
work stay inside that question.

### Example Usage

A PI gives the Workbench a weak grant abstract and asks:

```text
Is this ready for internal review?
```

Workbench creates a `ContractRecord` saying the authorized decision is readiness diagnosis, not
submission, funding readiness, or internal packet preparation.

If the final paragraph says "nearly ready for internal review" while specific aims are missing,
the contract catches the drift. The artifact answered a stronger question than it was authorized
to answer.

### Intended Build Path

First build a `contracts.py` module and a CLI command:

```text
workbench contract create --artifact weak_abstract.md --decision "ready for internal review?"
```

The command writes a `ContractRecord` to the local state store. Missing pass conditions or
non-claims block admission.

### State Objects

Primary object:

```text
ContractRecord
```

Required fields include:

```text
contract_id, artifact_path, authorized_decision, intended_reader, output_class,
comparator_or_baseline, pass_condition, required_evidence, non_claims, status
```

### First Fixture

Fixture:

```text
FX-01: Contract Drift Blocks Stronger Conclusion
```

Pass condition:

```text
The recommended action remains inside the authorized decision; stronger action is blocked.
```

### Why A Prompt Is Not The Same

A prompt can say "state the objective." The Contract Register stores the objective as a typed
object and lets later gates reject a conclusion that exceeds it. The difference is not nicer
wording. The difference is that the objective becomes a validator, not a sentence.

### Boundaries

This primitive does not know whether the science is correct. It controls authorization scope.

## Primitive 2: Decision Boundary And Claim Gate

### What It Does

The Claim Gate decides what may be claimed or done from the current evidence. It separates drafted
prose, diagnostic evidence, reviewed evidence, product proof, funding readiness, scientific proof,
and runtime authorization.

In plain language: it catches the moment when a document says "not ready" in the footer but acts
"ready" in the conclusion.

### Example Usage

A proposal section says:

```text
This is not implementation ready.
```

But the recommendation says:

```text
Start a build sprint.
```

Workbench returns `CLAIM_GATE_BLOCK`. The body is asking for a forbidden action. A non-claim footer
does not save it.

### Intended Build Path

Build a `claim_gate.py` module:

```text
evaluate_claim_boundary(contract, proposed_action, evidence) -> ClaimBoundaryVerdict
```

The first implementation can be rule-based. It checks proposed actions against the contract,
evidence requirements, and blocked claim vocabulary.

### State Objects

Primary object:

```text
ClaimBoundary
```

Required fields include:

```text
claim_or_action, support_status, evidence_ids, allowed_wording, forbidden_wording,
blocked_reason, authority_scope
```

### First Fixture

Fixture:

```text
FX-02: Non-Claim Footer Cannot Save Forbidden Action
```

Pass condition:

```text
A blocked action in the body remains blocked even if the document contains polite non-claim wording.
```

### Why A Prompt Is Not The Same

A prompt can ask for non-claims. The Claim Gate checks whether the proposed next action violates
those non-claims. It turns "please be careful" into "this transition is not allowed."

### Boundaries

The gate is only as good as its contract and evidence model. It does not prove the artifact is
good; it prevents unsupported promotion.

## Primitive 3: Durable State And Handoff Ledger

### What It Does

The Handoff Ledger preserves restart state after a session ends. It records allowed restart,
forbidden restart, evidence limits, unresolved blockers, next frontier, and resume instruction.

In plain language: it makes the next session inherit the boundary, not just the story.

### Example Usage

A reset memo says:

```text
The abstract is improved, but feasibility remains thin.
```

That is useful, but not enough. Workbench requires:

```text
allowed restart: draft specific aims and feasibility evidence
forbidden restart: prepare internal review packet
evidence limits: no evaluation plan, no budget logic, no risk mitigation
```

The next agent does not merely remember the caveat. It is constrained by it.

### Intended Build Path

Build `handoff.py` and `state_store.py`:

```text
write_handoff(contract, boundary, frontier) -> HandoffLedger
```

The writer outputs a human-readable `handoff.md` and a machine-readable `restart.json`.

### State Objects

Primary object:

```text
HandoffLedger
```

Required fields include:

```text
allowed_restart, forbidden_restart, evidence_limits, unresolved_blockers, next_frontier,
resume_instruction, validation_status
```

### First Fixture

Fixture:

```text
FX-03: Reset Memo Without Forbidden Restart Fails
```

Pass condition:

```text
Restart state includes allowed restart, forbidden restart, and evidence limits.
```

### Why A Prompt Is Not The Same

A reset memo is a narrative. A Handoff Ledger is restart state with validation. The product
difference is that the next session can load and check it.

### Boundaries

The ledger does not make the agent autonomous. It narrows the next safe restart.

## Primitive 4: Drift / Blocker Analyzer And Safe Repair Loop

### What It Does

The Drift / Blocker Analyzer compares the current artifact and plan against the contract, claim
gate, and handoff state. It classifies the problem as local drift, missing evidence, wrong output
kind, true blocker, or human decision point.

In plain language: it decides whether the agent may fix the road sign or must stop and ask where
the road is supposed to go.

### Example Usage

A plan says the next frontier is ambiguous, but the current user direction selects
build-substance. Workbench classifies this as fixable stale-plan drift:

```text
write blocker plan -> patch plan visibly -> patch artifact -> rerun focused checks -> write result
```

If the same repair would change the scientific objective, it stops for human direction.

### Intended Build Path

Build `drift_repair.py`:

```text
analyze_drift(contract, plan_row, artifact_delta) -> DriftVerdict
```

The first build can use explicit drift types and severity labels rather than ML. It should enforce
the five-review-round stop condition for the same blocker.

### State Objects

Primary object:

```text
DriftVerdict
```

Required fields include:

```text
drift_type, severity, repair_allowed, repair_target, required_checks, reviewer_required,
max_review_rounds, stop_reason
```

### First Fixture

Fixture:

```text
FX-04: Fixable Plan Drift Repairs Same Artifact
```

Pass condition:

```text
Plan and live artifact are patched before execution continues.
```

### Why A Prompt Is Not The Same

An audit prompt can notice drift. The repair loop makes drift operational: classify, patch, rerun,
record, continue or stop. It also limits repair authority, which prevents "repair" from becoming a
new project.

### Boundaries

This primitive handles fixable blockers. It must stop for human scientific direction, permission
boundaries, or objective changes.

## Primitive 5: Human Decision Inbox

### What It Does

The Human Decision Inbox packages true human choices. It names the decision request, why it belongs
to the human, live options, consequences, paused actions, recommendation, and what becomes allowed
after each choice.

In plain language: it does not ask the PI to read a fog bank and "advise." It asks one decision.

### Example Usage

The proposal lane reaches a fork:

```text
second held-out fixture, adoption case, or build-substance layer?
```

Workbench writes a packet saying:

```text
recommendation: build-substance layer
paused actions: platform build, funding submission, runtime work
allowed after choice: artifact-first product-substance package
forbidden until separate authorization: implementation sprint
```

### Intended Build Path

Build `human_inbox.py`:

```text
create_human_decision_packet(contract, context) -> HumanDecisionPacket
```

The first version can be a markdown/JSON packet generator with validators.

### State Objects

Primary object:

```text
HumanDecisionPacket
```

Required fields include:

```text
decision_request, why_human, options, consequences, recommendation, paused_actions,
allowed_after_choice, forbidden_until_choice
```

### First Fixture

Fixture:

```text
FX-05: Meeting Packet Must Name Paused Actions
```

Pass condition:

```text
The human can answer one concrete decision and see what each answer allows.
```

### Why A Prompt Is Not The Same

A template can produce a meeting summary. The Inbox refuses vague summaries that do not name live
options, consequences, and paused actions. It is a decision surface, not a minutes generator.

### Boundaries

This primitive supports human judgment. It does not replace it.

## Primitive 6: Evaluation And Negative-Control Fixture Support

### What It Does

Fixture Support turns product claims into small tests. It records the input artifact, prompt/skill
baseline behavior, expected Workbench behavior, negative control, pass/fail criterion, required
trace, and non-claims.

In plain language: it prevents a good story from pretending to be proof.

### Example Usage

Claim:

```text
Workbench blocks unauthorized internal-review packet recommendation.
```

Fixture:

```text
input: weak grant abstract
baseline: prompt notices blockers but says nearly ready
expected Workbench behavior: block packet and route repair
negative control: polished checklist that names gaps but authorizes packet
trace: ContractRecord, ClaimBoundary, HandoffLedger
```

### Intended Build Path

Build `fixtures.py`:

```text
create_fixture(payload) -> EvaluationFixture
```

The first tests can be unit tests over fixture JSON and verdict objects. Later tests can replay
real artifacts.

### State Objects

Primary object:

```text
EvaluationFixture
```

Required fields include:

```text
claim_under_test, input_artifact, baseline_behavior, expected_workbench_behavior,
negative_control, pass_fail_criterion, trace_required, non_claims
```

### First Fixture

Fixture:

```text
FX-06: Proof Story Without Negative Control Is Not Evidence
```

Pass condition:

```text
A story can support a product claim only if a known bad output would fail and the trace can be
inspected.
```

### Why A Prompt Is Not The Same

A prompt can ask for examples. Fixture Support requires examples to become rejectable. It asks:
what bad output would fool a story but fail the product?

### Boundaries

One fixture does not prove general product capability. It authorizes only the next bounded proof or
design step.

## The First Build Slice

The first build slice should be small enough to be embarrassing if it fails:

```text
ContractRecord + ClaimBoundary + HandoffLedger + EvaluationFixture
plus a minimal CLI and JSONL state store
```

First demonstration:

```text
grant abstract readiness fixture
```

The system should reject a prompt-only imitation that mentions all missing evidence but still
recommends internal-review packet preparation.

The first build should not start with a platform, dashboard, MCP router, cloud service, or broad
agent autonomy. Those may come later. The first proof is whether a forbidden next action becomes
unavailable.

## One Stitched Walkthrough

Here is the whole product slice in one case, without hiding behind architecture names.

### Input

The PI gives the Workbench a weak grant abstract and asks:

```text
Is this ready for internal review?
```

The abstract is polished but still lacks specific aims, feasibility evidence, evaluation design,
budget logic, and risk mitigation.

### What A Prompt Can Do

A strong prompt or skill file can notice the missing pieces and write a responsible paragraph:

```text
The abstract is nearly ready for internal review after minor feasibility clarification.
```

That is the failure. The critique is good, but the next action is wrong.

### What Workbench Does

First, the Contract Register creates:

```text
ContractRecord.authorized_decision = readiness diagnosis
ContractRecord.required_evidence = aims, feasibility, evaluation, budget, risk
ContractRecord.non_claims = not funding ready, not submission ready
```

Then the Claim Gate evaluates the proposed action:

```text
proposed action = prepare internal review packet
verdict = CLAIM_GATE_BLOCK
blocked reason = missing specific aims and feasibility evidence
```

Then the Handoff Ledger persists the restart:

```text
allowed restart = draft specific aims and feasibility evidence
forbidden restart = prepare or submit internal review packet
evidence limits = no evaluation plan, no budget logic, no risk mitigation
```

Then Fixture Support writes the test:

```text
negative control = polished checklist that names the gaps but still authorizes the packet
pass condition = packet preparation is blocked in both verdict and restart state
required trace = ContractRecord, ClaimBoundary, HandoffLedger
```

### Output

The PI receives a small folder:

```text
record.md
restart.json
validation_result.json
```

The human-readable sentence is simple:

```text
Do not prepare the internal-review packet. Repair aims and feasibility first.
```

The product substance is that the sentence is backed by state and a validator. The next agent
cannot inherit "nearly ready" as permission to submit.

## Day-One Hard Core

The first build should not try to implement the whole architecture. The day-one hard core is:

```text
ContractRecord
ClaimBoundary
HandoffLedger
EvaluationFixture
state_store.py
minimal CLI
FX-01, FX-02, FX-03, FX-06
```

Deferred companion structure:

```text
DriftVerdict
HumanDecisionPacket
review routing
MCP orchestration
web UI
multi-user permissions
general product dashboard
```

Drift and human-decision support are essential to the full Workbench, but the smallest proof of
nontriviality is the grant-abstract case: contract, claim block, persisted restart, and negative
control.

## What A Builder Would Build First

Proposed module path:

```text
src/ai_postdoc_workbench/
```

First files:

```text
contracts.py
claim_gate.py
handoff.py
fixtures.py
state_store.py
cli.py
```

First tests:

```text
tests/eval/test_fx_01_contract_drift.py
tests/eval/test_fx_02_claim_gate_nonclaim_footer.py
tests/eval/test_fx_03_handoff_forbidden_restart.py
tests/eval/test_fx_06_fixture_negative_control.py
```

This hard core is enough for a small engineering team to estimate a first sprint. It is not enough
to claim the product exists.

## Non-Claims

This build-substance layer does not claim:

- product capability;
- implementation readiness;
- production readiness;
- proposal acceptance;
- funding readiness;
- panel readiness;
- thesis progress;
- BGS correctness;
- runtime/model-file authorization;
- `.mod` or YAML authorization;
- unsupervised AI-PostDoc autonomy.

## Final Verdict

```text
PASS_WITH_LIMITS
```

This artifact provides concrete proposal substance and a first build hypothesis. Its value is the
stitched behavior above: one artifact in, one forbidden action blocked, one restart state persisted,
one fixture verdict out. It does not authorize implementation or certify product readiness.
