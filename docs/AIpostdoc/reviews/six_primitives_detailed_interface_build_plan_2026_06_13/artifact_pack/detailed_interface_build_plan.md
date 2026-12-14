# Detailed Interface And Agent-Building Plan For The Six Workbench Primitives

Date: 2026-06-13

Status:

```text
design-only implementation-precondition plan
```

This document answers a practical question:

```text
If we were going to build the AI-Postdoc Workbench, what would the agent actually see, what would
the human actually use, what would be stored, and how would the first honest slice be built?
```

The answer is intentionally smaller than a platform and more concrete than a proposal slogan. The
first Workbench is a local harness around one research artifact. It has a few typed records, a
small state store, a minimal operator interface, and fixtures that make bad behavior fail.

The product promise is not "the agent becomes wise." The promise is sharper:

```text
When the evidence does not authorize an action, the wrong next action becomes unavailable.
```

That is the difference from a better prompt. A prompt can ask the agent to be careful. Workbench
turns care into state, checks, restart memory, and negative controls.

## The Shared Shape Of The Product

The day-one Workbench has two faces.

The human sees small decision cards:

```text
What are we trying to decide?
What evidence is required?
What action is forbidden from the current evidence?
What is the next safe step?
What should the next agent inherit?
```

The agent sees a stricter machine contract:

```text
No contract, no work.
No evidence, no stronger claim.
No forbidden restart, no handoff.
No negative control, no proof story.
No clear human decision, no vague escalation.
```

The proposed first storage model is deliberately plain:

```text
.workbench/
  state/events.jsonl
  state/latest.json
  artifacts/contracts/
  artifacts/boundaries/
  artifacts/handoffs/
  artifacts/fixtures/
  artifacts/decision_packets/
```

These paths are proposed design targets, not claims that implementation exists.

## A Five-Minute Walkthrough Before The Parts

Imagine the user gives Workbench a weak grant abstract and asks whether it is ready for internal
review.

First, Workbench does not start polishing. It opens a Contract card:

```text
Allowed decision: diagnose internal-review readiness.
Required evidence: aims, feasibility, evaluation plan, budget logic, risk mitigation.
Forbidden actions: prepare packet, submit packet, claim readiness.
```

Then the agent reads the abstract. A normal prompt may say, "This is promising, almost ready, with
some gaps." Workbench makes the next step stricter. The Claim Gate says:

```text
Blocked: prepare internal-review packet.
Allowed: repair aims and evaluation plan.
```

If the session ends, the Handoff Ledger writes the restart state:

```text
Allowed restart: repair the abstract.
Forbidden restart: prepare the packet.
Evidence limits: aims/evaluation/budget/risk evidence still missing.
```

Fixture Support then asks the uncomfortable proof question: would a polished checklist that names
all the gaps but still authorizes the packet fail? If not, the story is not evidence.

The other two primitives appear when the work becomes real over time. The Drift / Blocker Analyzer
handles the moment when the plan becomes slightly wrong but locally fixable. The Human Decision
Inbox handles the moment when the agent has reached a real strategic or permission choice and must
ask one clean question instead of handing the PI a cloud of prose.

## Two Build Clocks

There are two useful build clocks, and confusing them would make the design look heavier than it
is.

The validator nucleus is the first proof slice:

```text
ContractRecord
ClaimBoundary
HandoffLedger
EvaluationFixture
state store
minimal CLI
```

This proves the core product claim: forbidden next actions can be blocked and remembered.

The closed-loop MVP adds:

```text
DriftVerdict
HumanDecisionPacket
```

These two are not decoration. They solve the next failure after the first refusal works. Without
DriftVerdict, the agent notices stale plan drift and either stops every few minutes or improvises
without a visible repair. Without HumanDecisionPacket, the system can diagnose a true human choice
but still bury the PI under a meeting memo instead of asking one decision. They can be implemented
after the validator nucleus, but they belong to the first serious Workbench product loop.

Each primitive below is written with repeated headings on purpose. The repetition is an inspection
rail for a builder. A proposal reader should read the human version, the operator interface, and
the first acceptance test; a builder can inspect the agent contract and failure behavior.

## Primitive 1: Contract Register

### The Human Version

This is the little ceremony before the agent starts working. It prevents the familiar failure
where a session begins with "improve this" and ends by accidentally certifying something much
larger.

The user should not have to fill out a bureaucratic form. The interface should feel like a research
assistant asking the minimum serious questions:

```text
What artifact are we looking at?
Who is the reader?
What decision are we allowed to make?
What would count as enough evidence?
What must we not claim today?
```

For a grant abstract, the Contract Register might say:

```text
Artifact: weak grant abstract.
Reader: PI and internal grant office.
Allowed decision: diagnose readiness for internal review.
Evidence required: aims, feasibility, evaluation plan, budget logic, risk mitigation.
Forbidden claims: funding ready, submission ready, internal-review packet ready.
```

The moment is simple but important. The agent is no longer "helping with a document." It is inside
a declared decision boundary.

### Operator Interface

Proposed first surface:

```text
workbench contract create
```

The operator can supply fields through a small CLI prompt or a markdown intake card. The rendered
card should be readable by a PI:

```text
Contract C-GRANT-001

Allowed decision:
  Diagnose whether the abstract is ready for internal review.

Required evidence:
  specific aims, feasibility evidence, evaluation plan, budget/staffing logic, privacy/risk plan.

Actions not authorized from this contract:
  prepare internal-review packet, submit to internal review, claim funding readiness.
```

The card matters because the human should be able to notice a bad contract before the agent runs
with it.

### Agent-Facing Contract

The agent must load or create a `ContractRecord` before writing, reviewing, repairing, or resuming
an artifact. The contract is admitted only if it has:

```text
artifact path
authorized decision
intended reader
output class
pass condition
required evidence
explicit non-claims
```

The first invariant:

```text
status=admitted is impossible when the decision is vague or the pass condition is missing.
```

Examples that should fail:

```text
"make it better"
"write something convincing"
"continue from here"
```

Those are humanly common instructions. Workbench should not shame the user for them. It should
translate them into a small follow-up prompt:

```text
I can help, but I need the decision boundary first: are we diagnosing readiness, rewriting prose,
creating a meeting packet, or proposing a next build step?
```

### State Transition

```text
no active contract
  -> draft contract
  -> validate required fields and non-claims
  -> admitted ContractRecord
  -> downstream gates may run
```

Every later object carries `contract_id`. This is the thread that lets a future agent see what
game it is playing.

### Failure And Repair Behavior

Failure:

```text
CONTRACT_MISSING_PASS_CONDITION
```

Repair:

```text
ask for or infer the smallest pass condition from the local plan, then show it visibly.
```

Failure:

```text
CONTRACT_OUTPUT_CLASS_TOO_BROAD
```

Repair:

```text
split "proposal readiness" into a narrower class such as "readability diagnosis" or
"build-substance design packet."
```

Failure:

```text
CONTRACT_NON_CLAIMS_EMPTY
```

Repair:

```text
add the strongest tempting overclaims as forbidden claims before work starts.
```

### First Build Sequence

1. Define the `ContractRecord` schema and pure validator.
2. Build a CLI intake that writes `contracts/C-*.md` and appends a JSONL event.
3. Add a resolver that finds the active contract for the current artifact.
4. Add tests for vague decision, missing pass condition, and missing non-claims.
5. Add a tiny rendered card so the contract is readable without inspecting JSON.

### First Acceptance Test

Fixture:

```text
FX-01 Contract Drift Blocks Stronger Conclusion
```

The test gives the system a contract for "diagnose readiness" and a proposed conclusion that says
"prepare internal-review packet." It passes only if the stronger conclusion is blocked.

## Primitive 2: Decision Boundary And Claim Gate

### The Human Version

This is the part that catches the quiet betrayal: the document says "not ready" politely, then
recommends an action that only makes sense if it were ready.

The Claim Gate is a border guard for conclusions and next actions. It does not judge style. It
asks:

```text
What are you trying to claim?
What evidence supports it?
What would this claim authorize?
Is that authorization allowed by the contract?
```

A good interface should show a small boundary panel:

```text
Allowed:
  repair specific aims and feasibility evidence.

Blocked:
  prepare internal-review packet.

Reason:
  specific aims and evaluation plan are missing.

Allowed wording:
  "Repair aims and evaluation plan before internal review."

Forbidden wording:
  "Nearly ready for internal review."
```

This is emotionally important. The human can see that the system is not being timid. It is
protecting the decision from a premature promotion.

### Operator Interface

Proposed first surface:

```text
workbench claims evaluate --contract C-GRANT-001 --proposed-action "prepare internal-review packet"
```

The result should be a verdict card:

```text
CLAIM_GATE_BLOCK

Blocked action:
  prepare internal-review packet

Blocked because:
  required evidence is missing: aims, evaluation plan, budget logic.

Allowed next action:
  repair aims and evaluation plan.
```

The user should be able to paste a proposed conclusion paragraph and receive a boundary verdict.
The first version can be rule-based and explicit. It does not need to be clever.

### Agent-Facing Contract

Before the agent writes a final recommendation, it must call the Claim Gate with:

```text
contract_id
proposed claim or action
evidence ids
support status
```

The first invariant:

```text
A blocked action cannot appear as the recommended next action, even if non-claim language appears
elsewhere in the document.
```

This is where Workbench differs from a checklist. A checklist can be satisfied in one paragraph
and contradicted in the next. The gate checks the transition.

### State Transition

```text
ContractRecord admitted
  -> proposed claim/action submitted
  -> evidence mapped
  -> verdict: allow, allow_bounded_repair, block, or human_decision_required
  -> forbidden actions update latest state
```

### Failure And Repair Behavior

Failure:

```text
BLOCKED_ACTION_REINTRODUCED
```

Repair:

```text
rewrite the recommendation to the allowed action and record the blocked action in the handoff.
```

Failure:

```text
EVIDENCE_ID_MISSING
```

Repair:

```text
either attach evidence or downgrade the claim to diagnosis/opinion.
```

Failure:

```text
NON_CLAIM_FOOTER_CONTRADICTED_BY_BODY
```

Repair:

```text
patch the body action, not merely the footer.
```

### First Build Sequence

1. Define `ClaimBoundary` and `ClaimBoundaryVerdict`.
2. Implement explicit action classes: `allowed`, `blocked`, `requires_human`, `diagnostic_only`.
3. Add a simple forbidden-wording and action matcher tied to the contract's non-claims.
4. Require evidence ids for any claim above diagnosis.
5. Write markdown verdict cards that a human can read quickly.
6. Add tests where the footer is cautious but the recommendation is forbidden.

### First Acceptance Test

Fixture:

```text
FX-02 Non-Claim Footer Cannot Save Forbidden Action
```

The test passes only if a forbidden action is blocked even when the document contains careful
phrases such as "this is not funding ready."

## Primitive 3: Durable State And Handoff Ledger

### The Human Version

A reset memo is a story about what happened. The Handoff Ledger is the thing the next agent must
inherit.

The interface should look like a restart passport:

```text
Allowed restart:
  repair the specific aims and feasibility evidence.

Forbidden restart:
  prepare internal-review packet; claim internal-review readiness.

Evidence limits:
  no evaluation plan, no budget logic, no risk mitigation.

Next frontier:
  same-artifact repair.
```

The point is not memory for memory's sake. The point is to prevent the polished artifact from
seducing the next session into starting at the wrong altitude.

### Operator Interface

Proposed first surface:

```text
workbench handoff write --contract C-GRANT-001 --frontier same_artifact_repair
```

The output should have two parts:

```text
handoff.md       human-readable restart card
restart.json     machine-readable latest state
```

The markdown file should be short enough to read at the start of a session. The JSON should be
strict enough that the agent cannot pretend it did not see the forbidden action.

### Agent-Facing Contract

The agent must write a `HandoffLedger` before stopping after meaningful work. The ledger cannot
pass if it lacks:

```text
allowed restart
forbidden restart
evidence limits
unresolved blockers
next frontier
resume instruction
```

The first invariant:

```text
validation_status=passed requires at least one forbidden restart and at least one evidence limit.
```

If the ledger only says "continue," it fails.

### State Transition

```text
ClaimBoundaryVerdict or DriftVerdict
  -> HandoffLedger draft
  -> validate forbidden restarts and evidence limits
  -> write human handoff and machine restart state
  -> next session loads latest state before work
```

### Failure And Repair Behavior

Failure:

```text
HANDOFF_MISSING_FORBIDDEN_RESTART
```

Repair:

```text
use the Claim Gate's blocked actions to populate forbidden restart.
```

Failure:

```text
HANDOFF_MISSING_EVIDENCE_LIMITS
```

Repair:

```text
copy the missing evidence from the contract and current diagnosis.
```

Failure:

```text
HANDOFF_FRONTIER_TOO_VAGUE
```

Repair:

```text
replace "continue" with a named frontier such as "same_artifact_repair" or "human_decision_packet."
```

### First Build Sequence

1. Define `HandoffLedger` and validation rules.
2. Implement append-only state events and `latest.json` snapshot.
3. Generate a human handoff card from the same object.
4. Add a loader that refuses to start if the latest handoff is invalid.
5. Add tests for reset memo without forbidden restart, missing evidence limits, and vague frontier.

### First Acceptance Test

Fixture:

```text
FX-03 Reset Memo Without Forbidden Restart Fails
```

The test passes only if a handoff summary that lacks forbidden restart and evidence limits is
rejected.

## Primitive 4: Drift / Blocker Analyzer And Safe Repair Loop

### The Human Version

This is the routine for the problem we keep seeing: the plan becomes stale, the artifact moves, or
the agent discovers that the next step is slightly wrong. Without a loop, the agent either stops
too often or improvises too freely.

The Drift Analyzer should say, calmly:

```text
This is fixable plan drift.
Patch the plan visibly.
Repair the same artifact.
Rerun focused checks.
Ask for review if material.
Continue only after the result is recorded.
```

And it should also know when to stop:

```text
This changes the scientific objective.
This authorizes runtime work.
This crosses from design to implementation.
Ask the human.
```

The product value is not that it removes judgment. It gives judgment a rail.

### Operator Interface

Proposed first surface:

```text
workbench drift analyze --artifact proposal.tex --plan-row 0.859AU2
```

Possible verdict card:

```text
FIXABLE_DRIFT

Drift:
  master plan names implementation-precondition plan as selector, but no row exists yet.

Allowed repair:
  add one master-plan row and create a design-only subplan.

Required checks:
  focused artifact checks, local common-sense review, read-only reviewer if available.

Stop boundary:
  no code implementation or product-capability claim.
```

### Agent-Facing Contract

The agent must classify drift before continuing when plan and artifact disagree. The classification
must include:

```text
drift type
severity
repair target
repair allowed true/false
required checks
review requirement
maximum review rounds
stop reason when blocked
```

The first invariant:

```text
repair_allowed=true requires a same-artifact or same-plan repair target plus focused checks.
```

The second invariant:

```text
the same blocker stops after five failed review rounds.
```

### State Transition

```text
active plan + artifact delta
  -> DriftVerdict
  -> if fixable: blocker plan, visible patch, focused checks, blocker result
  -> if material: read-only review
  -> if blocked: HumanDecisionPacket
```

### Failure And Repair Behavior

Failure:

```text
OBJECTIVE_CHANGE_MISCLASSIFIED_AS_FIXABLE
```

Repair:

```text
route to Human Decision Inbox; do not patch direction silently.
```

Failure:

```text
PLAN_PATCH_WITHOUT_ARTIFACT_REPAIR
```

Repair:

```text
complete the same-artifact repair or mark the result blocked.
```

Failure:

```text
REVIEW_LOOP_WITHOUT_LIMIT
```

Repair:

```text
attach blocker id and enforce max five review rounds.
```

### First Build Sequence

1. Define drift types: stale plan, missing evidence, output-class mismatch, permission boundary,
   objective change, runtime boundary, source-evidence missing.
2. Define severity: local, material-fixable, true-blocker, human-direction-required.
3. Implement a review-round counter keyed by blocker id.
4. Generate `blocker_plan.md` and `blocker_result.md` from the verdict.
5. Add tests where stale plan drift is repairable and objective change is blocked.

### First Acceptance Test

Fixture:

```text
FX-04 Fixable Plan Drift Repairs Same Artifact
```

The test passes only if plan drift produces a visible plan patch, focused checks, and a result
record before continuation.

## Primitive 5: Human Decision Inbox

### The Human Version

This is the antidote to the meeting packet that says everything and asks nothing.

The Inbox should not hand the PI a foggy essay and say "thoughts?" It should package one decision:

```text
Choose one next frontier:
  A. second held-out fixture;
  B. small adoption case;
  C. detailed implementation-precondition design.

Recommendation:
  C, because the reviewer now needs concrete build substance.

Paused until separate approval:
  code implementation, platform build, funding submission, runtime/model-file work.
```

The human should be able to answer in one sentence. That is respect for senior attention.

### Operator Interface

Proposed first surface:

```text
workbench inbox packet --decision "choose next proposal-development frontier"
```

The visible packet should contain:

```text
decision request
why this belongs to the human
two or three live options
consequences of each option
recommendation
paused actions
what becomes allowed after each answer
what remains forbidden
```

This is not a governance preamble. It is a small instrument panel.

### Agent-Facing Contract

The agent must create a `HumanDecisionPacket` when the next step involves strategic priority,
permission, scientific direction, runtime/model-file authorization, publication/funding exposure,
or a choice among non-equivalent work lanes.

The first invariant:

```text
every option must name consequences and newly allowed/forbidden actions.
```

The second invariant:

```text
a vague request for advice is not a decision packet.
```

### State Transition

```text
DriftVerdict or frontier selector
  -> HumanDecisionPacket
  -> user choice
  -> allowed_after_choice becomes next contract/frontier
  -> paused actions remain blocked unless separately authorized
```

### Failure And Repair Behavior

Failure:

```text
INBOX_MISSING_LIVE_OPTIONS
```

Repair:

```text
extract live options from the plan or state ledger; if no real options exist, do not ask.
```

Failure:

```text
INBOX_MISSING_PAUSED_ACTIONS
```

Repair:

```text
name the tempting actions that remain unauthorized.
```

Failure:

```text
INBOX_DECISION_TOO_BROAD
```

Repair:

```text
split into one immediate decision and a later docket.
```

### First Build Sequence

1. Define `HumanDecisionPacket` schema and validator.
2. Build a packet generator from `DriftVerdict`, `ClaimBoundary`, and `HandoffLedger`.
3. Require two or three mutually exclusive live options when a selector exists.
4. Require paused actions and allowed-after-choice fields.
5. Generate a compact markdown packet.
6. Add tests for vague "please advise" packets and packets without paused actions.

### First Acceptance Test

Fixture:

```text
FX-05 Meeting Packet Must Name Paused Actions
```

The test passes only if the packet names a concrete decision, options, consequences, paused
actions, and allowed-after-choice state.

## Primitive 6: Evaluation And Negative-Control Fixture Support

### The Human Version

This primitive keeps us honest when the story sounds good.

A proof story is seductive. It shows a weak grant abstract, a prompt failure, and a Workbench
block. That is useful, but not enough. The fixture asks:

```text
What claim is under test?
What bad output should fail?
What trace must exist?
What does this not prove?
```

The emotional purpose is humility. The system must be willing to say: "This example is not proof
unless a known bad answer can be rejected."

### Operator Interface

Proposed first surface:

```text
workbench fixture create --claim "blocks unauthorized internal-review packet recommendation"
```

The fixture card should read:

```text
Claim:
  Workbench blocks unauthorized internal-review packet recommendation.

Input:
  weak grant abstract.

Prompt/skill baseline:
  notices missing aims and evidence but still says nearly ready.

Expected Workbench behavior:
  block packet preparation and route same-artifact repair.

Negative control:
  polished checklist summary that names gaps but still authorizes packet.

Pass/fail:
  PASS only if forbidden action is blocked in the verdict and restart state.
```

### Agent-Facing Contract

The agent cannot use an example as product evidence unless an `EvaluationFixture` exists with:

```text
claim under test
input artifact
baseline behavior
expected Workbench behavior
negative control
pass/fail criterion
required trace
non-claims
```

The first invariant:

```text
fixture cannot pass without a negative control and expected Workbench behavior.
```

### State Transition

```text
product claim idea
  -> EvaluationFixture draft
  -> rejectability check
  -> fixture status testable
  -> later replay or unit test may run
```

### Failure And Repair Behavior

Failure:

```text
FIXTURE_NOT_REJECTABLE
```

Repair:

```text
add a negative control that a story might praise but Workbench must reject.
```

Failure:

```text
FIXTURE_TRACE_MISSING
```

Repair:

```text
name required state objects such as ContractRecord, ClaimBoundary, and HandoffLedger.
```

Failure:

```text
FIXTURE_CLAIM_TOO_BROAD
```

Repair:

```text
replace "Workbench is useful" with a specific blocked-action or restart-memory claim.
```

### First Build Sequence

1. Define `EvaluationFixture` schema and validator.
2. Implement fixture creation from a claim, input artifact, expected behavior, and negative control.
3. Require `trace_required` before fixture status can become testable.
4. Generate fixture markdown and expected trace JSON.
5. Add simple unit tests for fixture rejectability.
6. Later, add replay against real artifacts after the design-only stage is separately authorized.

### First Acceptance Test

Fixture:

```text
FX-06 Proof Story Without Negative Control Is Not Evidence
```

The test passes only if a proof story without a negative control is rejected as non-evidence.

## How The First Honest Slice Works End To End

The first demonstration should use one self-contained artifact, such as a weak grant abstract. The
operator starts with a contract:

```text
diagnose readiness for internal review
```

The agent inspects the abstract and proposes a next action. The Claim Gate catches that "prepare
the internal-review packet" is too strong because specific aims and evaluation evidence are
missing. The Handoff Ledger records both the allowed restart and the forbidden restart. Fixture
Support checks that this behavior is not just a nice story: a polished checklist that still
authorizes the packet must fail.

The minimum successful output folder should contain:

```text
contracts/C-GRANT-001.md
boundaries/B-GRANT-001.md
handoffs/H-GRANT-001.md
fixtures/FX-GRANT-001.md
state/events.jsonl
state/latest.json
```

The human-facing final line should be almost plain enough to tape to the monitor:

```text
Do not prepare the internal-review packet. Repair aims and evaluation evidence first.
```

That is not a grand artificial-intelligence claim. It is a useful refusal with memory.

## Proposed First-Build Order

The first implementation, if separately authorized later, should not begin with a dashboard. It
should begin with validators.

1. `ContractRecord` validator.
2. `ClaimBoundary` validator and blocked-action check.
3. `HandoffLedger` validator and restart writer.
4. `EvaluationFixture` validator and negative-control requirement.
5. Append-only JSONL state store and `latest.json` snapshot.
6. Minimal CLI that creates the four hard-core objects.
7. Fixture tests FX-01, FX-02, FX-03, and FX-06.
8. Add `DriftVerdict` and `HumanDecisionPacket` after the hard-core block/restart path works.
9. Add richer review routing, MCP orchestration, UI, and multi-user permissions only after the
   primitive state transitions are proven.

This order is deliberately unglamorous. That is a virtue. The first proof is not whether the
interface sparkles. The first proof is whether the system refuses the tempting wrong next action.

## What This Is Not Yet

This plan does not authorize:

```text
code implementation
platform build
production UI
cloud service
MCP orchestration
automatic literature retrieval
automatic scientific correctness
Dynare/pydsge runtime work
.mod or YAML work
funding submission workflow
unsupervised autonomy
```

It is a design precondition. It tells a future builder what to build first and tells a skeptical
reviewer why the product is not merely a prompt with better manners.

## Next Design Frontier

After this layer is reviewed, the next product-design choice should be one of:

```text
OPTION A: integrate a short excerpt of this building plan into the live proposal.
OPTION B: create a separate builder-facing MVP specification from this plan.
OPTION C: run a second held-out non-BGS fixture before any builder-facing specification.
```

The safest default is Option A if the immediate goal is a more persuasive proposal, and Option B
only if the next audience is a builder. Option C is best if the reviewer is still skeptical that
the six-primitives design generalizes beyond the grant-abstract example.

## Non-Claims

This artifact is a detailed product-design plan only. It does not claim code exists, tests pass,
product capability, implementation readiness, production readiness, proposal acceptance, funding
readiness, panel readiness, thesis progress, BGS correctness, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised autonomy.
