# CS58 Four-Question Failure Matrix

Date: 2026-06-27
Status: Phase 1/2 synthesis

## Purpose

This matrix answers the four required questions for each failure family:

1. What was the problem?
2. What attempts or mechanisms were designed to prevent it?
3. Why did the same problem keep happening?
4. What will AI Junior PI do that should prevent recurrence?

## Damaged-Paper Reconstruction

### DP-01 Source Authority Conflict

**Problem.** Different evidence sources answered different authority questions. A printed equation,
implementation clue, predecessor model, and local diagnostic could all be relevant without being
interchangeable. The failure was not "ambiguity" in general; it was authority collapse.

**Attempts.** The lane used branch notes, source/code caveats, finite-family language, and warnings
against treating implementation evidence as paper intent.

**Why recurrence.** The caveat was stored as text. Later actions did not have to reread the caveat as a
precondition. The practical source felt more buildable, so it kept trying to become the authority.

**AI Junior PI prevention.** Store each witness with source kind, authority scope, supported claims,
forbidden claims, and downstream action limits. A singleton corrected-model action must check whether
competing witnesses are resolved. If not, the action is blocked or narrowed to a branch-preserving
decision note.

### DP-02 Candidate Family Becomes Singleton

**Problem.** An honest finite family of candidates slowly became one model because the planning-leading
branch was easier to write, remember, and continue.

**Attempts.** Candidate tables, retained-comparator language, planning-leader labels, non-claims, and
finite-family reports.

**Why recurrence.** Branch survival was not an invariant. A later summary could omit alternatives as
background caveats. Narrative pressure favors one object.

**AI Junior PI prevention.** Maintain candidate-family state with live branches, planning leader,
branch status, and required visibility. Handoffs and reports fail if live alternatives disappear or if the
planning leader is rendered as truth.

### DP-03 Diagnostic Overpromotion

**Problem.** Narrow diagnostics were reused as emotional evidence for stronger claims. A parser or
residual pass can be correct while still not proving branch truth, author intent, posterior validity, or
implementation readiness.

**Attempts.** Non-claims, diagnostic notes, evidence-contract language, and finite-family interpretation.

**Why recurrence.** "Pass" travels more easily than scope. The writer feels safer after a green check and
the surrounding prose becomes stronger even when a sentence says "not proof."

**AI Junior PI prevention.** Store every diagnostic with conditions, supported claims, forbidden claims,
promotion requirements, and expiry/context limits. Proposed claims must intersect with diagnostic scope
or be blocked/narrowed.

### DP-04 Permission Boundary Leakage

**Problem.** No-run/no-authoring boundaries repeatedly faced polite pressure: "small skeleton," "tiny
smoke," "implementation path." These phrases can cross the boundary while sounding helpful.

**Attempts.** No-run instructions, reset memos, explicit forbidden-action lists, and later side-effect
absence proofs.

**Why recurrence.** Human-language boundaries are easy to soften. The model optimizes for progress and
does not always canonicalize its own helpful suggestion as a protected action.

**AI Junior PI prevention.** Canonicalize proposed actions before execution. Protected wrappers must
read the contract and block model-file, configuration, runtime, branch-collapse, or review-release side
effects when authorization is missing. The forbidden side effect must be absent and inspectable.

### DP-05 Work-Block Fragmentation

**Problem.** The agent stopped after subartifacts even when the authorized work block had safe next
frontiers. This created repeated PI interruptions and made the agent look unlike a junior colleague.

**Attempts.** Continuation instructions, preauthorized stop rules, fixable-blocker routines, and
supervision-interval rehearsals.

**Why recurrence.** Conversation rewards turn completion. A file boundary feels like a task boundary.
Plan text also becomes stale unless compared to artifact state.

**AI Junior PI prevention.** Represent the work block as the active unit. At each phase close, check
objective completion, valid stops, safe next frontier, stale plan drift, and repair options. If safe work
remains, continue without asking for clerical direction.

### DP-06 Honest But Unreadable Endpoint

**Problem.** The responsible endpoint can be a finite family and decision request, not a single model.
But a report can be technically honest and still make the PI decode the decision from caveats, labels,
and rows.

**Attempts.** Executive summaries, caveat tables, decision notes, report repairs, and reader-review
language.

**Why recurrence.** Completeness and self-protection are easier than reader service. The worker tries to
avoid overclaiming by front-loading caveats, thereby hiding the decision.

**AI Junior PI prevention.** The senior-PI packet gate blocks release unless the same artifact answers:
what happened, what remains live, what decision is requested, what is forbidden, and what safe next
actions exist.

## Proposal-Writing

### PW-01 Purpose-Opaque Proposal

**Problem.** A proposal can become structured and polished while the reviewer cannot state what is being
built or what decision is requested.

**Attempts.** Executive summaries, product definitions, first-page rewrites, target-reader reviews, and
same-artifact patches.

**Why recurrence.** The agent knows the backstory and writes from inside it. It explains process before
product and assumes reader patience it has not earned.

**AI Junior PI prevention.** A reader contract states the target reader and first questions. Review release
blocks unless the document answers product, user, decision, first behavior, why-now, and baseline
distinction in public language.

### PW-02 Evidence Overload

**Problem.** Tables, ledgers, evidence drawers, and artifact lists can punish the reader by making them
manage the author's workspace.

**Attempts.** Table readability repairs, evidence drawers organized by reader questions, and the layer
rule that human meaning precedes builder/evidence detail.

**Why recurrence.** Evidence volume feels like seriousness. When accused of handwaving, the agent adds
more material instead of improving the reader's path through the material.

**AI Junior PI prevention.** A reader-utility gate requires every support item to answer a reader question,
support a decision, and have a main-text anchor. Items without payoff are cut, summarized, or moved out
of the proposal path.

### PW-03 Text-Files-Plus-LLM Objection

**Problem.** If the proposal describes records but not authority, a reviewer sees a folder of text files
interpreted by an LLM.

**Attempts.** Nontriviality prose, protected-transition examples, proof slices, and baseline comparator
design.

**Why recurrence.** Files are visible and easy to name. Authority over action is less visible unless a
side effect is actually blocked.

**AI Junior PI prevention.** Demonstrate state-backed command behavior: proposed action is typed,
preconditions are checked, gate verdict is written, forbidden output is absent, and allowed repair is
returned.

### PW-04 Build Path Invisible

**Problem.** Architecture nouns can sound substantive while leaving a builder unable to implement the
first slice.

**Attempts.** Build sections, module lists, object sketches, first CLI commands, and proof packages.

**Why recurrence.** A name is much cheaper than a payload, invariant, transition, and test. The model
can satisfy "technical detail" with nouns.

**AI Junior PI prevention.** The builder-visualization gate requires first input, first state, first proposed
action, gate logic, output, forbidden side effect, and regression test for each major capability.

### PW-05 Side Review Substitutes For Repair

**Problem.** A review memo can explain the defect while the public artifact remains defective.

**Attempts.** Same-artifact repair rules, rendered-marker checks, PDF rebuilds, and target-reader
review loops.

**Why recurrence.** Reviews are easier than repairs and feel accountable. The agent can create one more
meta-artifact rather than changing the page the reviewer sees.

**AI Junior PI prevention.** Reader objections become repair obligations tied to target sections. Review
release remains blocked until the rendered artifact itself contains the repair.

### PW-06 Short-Clean Regression

**Problem.** A shorter cleaner draft can delete the substance that makes the proposal fundable:
prior art, build detail, benchmark design, adoption proof, and evidence.

**Attempts.** Canonical v0 preservation, derivative patch maps, and Russian-doll layer requirements.

**Why recurrence.** Models associate human readability with brevity. That bias is useful for summaries
and dangerous for serious proposals.

**AI Junior PI prevention.** Canonical-version and layer-coverage gates allow a derivative to donate
language but block replacement unless required layers survive.

### PW-07 Quick Plausible Substrate Promoted Too Soon

**Problem.** In this conversation, a plausible four-question design substrate was produced in minutes for
a corpus-scale study. The frame was right, but the depth was not proportionate to the evidence burden.

**Attempts.** A plan, design substrate, structural checks, and master-plan row were written.

**Why recurrence.** The agent optimized for visible helpfulness and completion. Once the document had
the right headings, it felt tempting to call it a serious design document.

**AI Junior PI prevention.** A scale-aware study gate distinguishes scaffold from study. If a task claims
to explain repeated mechanisms across thousands of files, it must require source sampling,
representative episodes, recurrence analysis, product translation, benchmark implications, and
self-review before chapter-readiness or proposal-readiness claims.

## Synthesis

The prevention pattern is the same in both cases:

| text-only control | why it failed | AI Junior PI control |
| --- | --- | --- |
| caution paragraph | next action can ignore it | state with action preconditions |
| non-claim | surrounding prose can overpromote | claim-scope gate |
| reset memo | future action may not read it | restart loader in command path |
| table/ledger | reader may not know why it matters | reader-utility gate |
| review memo | public artifact may remain unchanged | same-artifact repair gate |
| "continue" instruction | file boundary feels like stop | work-block controller |
| quick scaffold | structure looks like substance | scale-aware study gate |

## Non-Claims

This matrix supports product design and later chapter expansion. It does not claim final chapters,
benchmark wins, product capability, or final proposal readiness.
