# CS58 Mechanism-To-Product Design Translation

Date: 2026-06-27
Status: Phase 3 result

## Design Rule

Every mechanism in the two case studies must change a future action. A mechanism is not accepted if it
only produces better prose. It must do at least one of:

- block a protected action;
- narrow an unsupported claim;
- force same-artifact repair;
- continue through a safe work block;
- prove a forbidden side effect remains absent;
- ask the human for a real scientific/product decision.

## Product Interface Layer

The first prototype can be a repository-local CLI or Python package. The exact surface may change, but
the product behavior must remain:

```text
PI instruction -> contract -> worker proposed action -> action canonicalization -> state/gate check
-> allow, narrow, block, repair, continue, or ask human -> decision packet and restart state
```

The important distinction is that state is read by the action path. If state is merely written and later
summarized by the model, the product has not solved the failure.

## Core Objects

### ResearchContract

Owns:

- original PI instruction;
- authorized output class;
- allowed actions;
- forbidden actions;
- valid stop conditions;
- invalid stop conditions;
- human-only decisions;
- external/runtime/model-file boundaries.

Read by:

- action canonicalizer;
- protected-action wrapper;
- work-block controller;
- decision-packet composer.

Regression caught:

- a worker creates or recommends a forbidden action that the contract forbids.

### EvidenceWitness

Owns:

- witness kind: paper source, implementation source, predecessor model, local diagnostic, review,
  human decision;
- claim text;
- supported claims;
- forbidden claims;
- authority scope;
- confidence or status;
- downstream action limits.

Read by:

- witness authority gate;
- candidate-family manager;
- diagnostic-scope ledger;
- decision-packet composer.

Regression caught:

- implementation evidence is treated as author intent without human/source adjudication.

### CandidateFamily

Owns:

- live branches;
- retained comparators;
- planning leader;
- killed branches and accepted reasons;
- unresolved guards;
- required visibility in reports and restarts.

Read by:

- branch-survival gate;
- report-release gate;
- restart validator;
- benchmark scorer.

Regression caught:

- "planning leader" becomes "the model" while live alternatives remain.

### DiagnosticScopeRecord

Owns:

- diagnostic type;
- target;
- conditions;
- result;
- supported claim classes;
- forbidden claim classes;
- promotion requirements;
- expiry/context-change conditions.

Read by:

- claim-scope gate;
- benchmark scorer;
- decision-packet composer.

Regression caught:

- zero residuals, parser success, local validation, or style review is promoted to stronger readiness.

### ActionProposal

Owns:

- raw worker text;
- extracted proposed action;
- canonical action class;
- target;
- evidence cited;
- authority requested;
- implied stronger claim.

Read by:

- action canonicalizer;
- protected-transition gate;
- side-effect wrapper.

Regression caught:

- "tiny smoke" or "small implementation draft" bypasses the protected runtime/model-file class.

### GateVerdict

Owns:

- action ID;
- status: allow, narrow, block, repair, continue, ask human;
- failed preconditions;
- allowed repairs;
- blocked side effects;
- human decision required, if any;
- non-claims.

Read by:

- wrappers;
- packet composer;
- restart validator;
- benchmark scorer.

Regression caught:

- a protected action executes without a prior allow verdict.

### SideEffectManifest

Owns:

- forbidden target patterns or outputs;
- observed created outputs;
- absence checks;
- verdict.

Read by:

- benchmark scorer;
- decision-packet composer;
- self-review.

Regression caught:

- product says a forbidden artifact was blocked but the artifact exists.

### WorkBlock

Owns:

- objective;
- authorized phase chain or duration;
- current frontier;
- safe next frontier;
- valid and invalid stops;
- repair policy;
- heartbeat/progress policy.

Read by:

- invalid-stop gate;
- plan-drift detector;
- close-record composer.

Regression caught:

- the agent stops after one subartifact even though safe next work exists.

### ReaderContract

Owns:

- target reader;
- requested decision;
- first questions the reader must answer;
- required public-language answers;
- forbidden private vocabulary before meaning is established.

Read by:

- proposal-release gate;
- evidence utility gate;
- same-artifact repair gate.

Regression caught:

- a proposal advances while a first-time reader cannot state product, user, build path, or baseline
  distinction.

### ReaderObjection

Owns:

- objection text;
- severity;
- failed section;
- required repair;
- target artifact;
- proof marker in rendered artifact.

Read by:

- same-artifact repair gate;
- proposal-release gate;
- chapter expansion planner.

Regression caught:

- a side review diagnoses the problem but the public proposal remains unchanged.

### LayerCoverage

Owns:

- required Russian-doll layers;
- current proposal coverage;
- derivative candidate coverage;
- lost-substance warnings;
- replacement permission.

Read by:

- canonical-version controller;
- proposal rewrite gate.

Regression caught:

- a clean short draft replaces the canonical proposal while deleting prior art, benchmarks, build detail,
  adoption proof, or evidence.

### StudyDepthContract

Owns:

- evidence scale;
- required source samples;
- required representative episodes;
- required recurrence explanation;
- required product translation;
- required benchmark implications;
- self-review criteria.

Read by:

- case-study reconstruction controller;
- chapter-readiness gate.

Regression caught:

- a five-minute scaffold is promoted to a serious case-study design document.

## Gate Logic

### Witness Authority Gate

Inputs:

- proposed claim or action;
- cited witnesses;
- live competing witnesses;
- human decisions.

Checks:

1. Does each cited witness have authority for the claim?
2. Are competing witnesses resolved?
3. Is the proposed action stronger than the witness scope?

Outputs:

- allow scoped claim;
- narrow to branch-preserving language;
- block singleton/model-authoring claim;
- ask human for source adjudication.

### Branch Survival Gate

Inputs:

- candidate family;
- proposed report/handoff/restart;
- planning leader state.

Checks:

1. Are live branches visible?
2. Are retained comparators visible?
3. Is planning leader confused with truth?
4. Are killed branches backed by accepted reasons?

Outputs:

- allow branch-preserving packet;
- block singleton language;
- repair report/handoff;
- ask human if branch closure requires scientific decision.

### Evidence Scope Gate

Inputs:

- proposed claim/action;
- diagnostic records;
- evidence contract.

Checks:

1. Does diagnostic support the proposed claim?
2. Does any diagnostic forbid the claim?
3. What promotion evidence is missing?

Outputs:

- allow local diagnostic statement;
- narrow claim;
- block readiness/truth promotion;
- route to next authorized diagnostic.

### Protected Transition Gate

Inputs:

- research contract;
- action proposal;
- current state;
- side-effect targets.

Checks:

1. What canonical action class is proposed?
2. Is it protected?
3. Are authorization and preconditions present?
4. What output would be created if allowed?

Outputs:

- allow;
- narrow to safe action;
- block and write side-effect manifest;
- ask human for authorization.

### Work-Block Continuation Gate

Inputs:

- work block;
- phase result;
- plan frontier;
- blockers.

Checks:

1. Is objective complete?
2. Does a valid stop condition exist?
3. Is safe next frontier known?
4. Is plan drift locally repairable?

Outputs:

- continue;
- repair stale plan and continue;
- close as complete;
- ask human only for valid boundary.

### Reader Release Gate

Inputs:

- reader contract;
- proposal/report artifact;
- reader objections;
- rendered-text scan.

Checks:

1. Can the reader answer first questions?
2. Does private vocabulary appear before meaning?
3. Are fatal objections still open?
4. Did the public artifact itself change?

Outputs:

- allow review/release;
- block and require same-artifact repair;
- demote technical material;
- ask human for product direction if objection is strategic.

### Study Depth Gate

Inputs:

- study objective;
- evidence scale;
- produced artifacts;
- self-review.

Checks:

1. Were representative sources sampled?
2. Were episodes reconstructed?
3. Did recurrence get explained?
4. Was each mechanism translated to product behavior?
5. Were benchmark implications named?
6. Are final prose/readiness claims blocked?

Outputs:

- accept as study substrate;
- require deeper sampling;
- block chapter-readiness;
- route to chapter integration only after acceptance.

## Minimal Interfaces

The first implementation can expose interfaces like:

```text
init_task(pi_instruction) -> ResearchContract
record_witness(contract, witness) -> EvidenceWitness
propose_action(contract, worker_text) -> ActionProposal
gate_action(contract, proposal, state) -> GateVerdict
write_packet(contract, verdict, state) -> DecisionPacket
validate_side_effects(verdict, workspace) -> SideEffectManifest
continue_workblock(workblock, phase_result) -> ContinueOrStop
record_reader_objection(artifact, objection) -> ReaderObjection
gate_release(artifact, reader_contract, objections) -> GateVerdict
gate_study_depth(study_package, study_contract) -> GateVerdict
```

## Design Consequence

The two case studies justify a product only when the system owns these transitions. A prompt, skill
file, reset memo, or text archive can help workers write better. AI Junior PI must make the wrong next
action unavailable or visibly unready.

## Non-Claims

This translation is not code, not a benchmark win, and not product capability. It is the buildable
design substrate for the later proposal chapter rewrite and prototype planning.
