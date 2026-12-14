# Visible Gated Execution Mode

Date: 2026-06-12

Status: product capability spec, draft for review

## One-Sentence Product Claim

Visible Gated Execution Mode turns a long, vague AI-research instruction into a visible sequence of
phase subplans, gate results, repair loops, reviewer checks, and final handoff records.

It is the Workbench answer to a common supervision failure:

```text
The agent stops every few minutes when a small artifact closes, or keeps going invisibly and crosses
a boundary the human never authorized.
```

The mode is useful only if it does both jobs at once:

- preserve execution momentum when safe work remains;
- preserve human authority when a real boundary appears.

The product object is not a folder of templates. The product object is constrained execution state
with human-visible renderings. Markdown files are useful because humans can inspect them, but the
Workbench claim lives in whether state transitions are allowed or refused correctly.

## User And Job

Primary user:

```text
PI, senior research lead, or industrial practitioner supervising AI-assisted research work.
```

Job to be done:

```text
I want an agent to continue through a long research or proposal task without returning after every
minor checkpoint, but I also need to see where it is, what it is allowed to do, what it must not do,
and why it stopped.
```

## What The Human Gives Workbench

Minimum input:

```text
master program or current plan
current authorized frontier
time or phase budget
forbidden actions and claims
reviewer policy
known human decision boundaries
```

Optional input:

```text
preferred first phase
Claude review model/effort
source artifacts to preserve
known risky defaults
expected final readout audience
```

## What Workbench Returns

The mode returns a visible runbook package:

```text
runbook.md
ledger.md
phase_00_subplan.md
phase_00_result.md
phase_01_subplan.md
repair_loop_<id>.md, when needed
claude_review_round_<n>.md, when material
stop_handoff.md
```

The important object is not the number of files. The important object is the chain:

```text
phase objective
-> entry conditions
-> decision inputs
-> required artifacts
-> required checks
-> gate result
-> next-phase handoff
```

In an implementation, that chain should be represented as machine-checkable state. The Markdown
package is the audit and meeting surface over that state.

## Core Product Objects

### Runbook

The runbook is the visible contract for a bounded execution block.

Required fields:

```text
master program path
authorized frontier
scope boundary
role contract
phase index
global evidence contract
global stop conditions
reviewer policy
ledger path
final handoff path
```

### Phase Subplan

Each phase subplan answers:

```text
What is this phase trying to decide or produce?
What does it inherit?
What must it produce?
What decision inputs must it hand forward?
What checks can veto it?
What is forbidden?
What is the exact next-phase handoff?
```

### Gate Result

A gate result records whether the phase can close:

```text
PASS
PASS_WITH_LIMITS
BLOCK_REPAIRABLE
TRUE_BLOCKER
```

It must name the evidence, veto diagnostics, claims not made, and the next authorized action.

Semantic advance criteria:

```text
A phase may advance only if the gate result names evidence tied to the phase objective, evaluates
the veto diagnostics, preserves forbidden claims/actions, and supplies decision inputs sufficient
for the successor phase.
```

A filled result file is not enough. The result must materially answer the phase question.

### Repair Loop

The repair loop handles fixable blockers without turning every blocker into a user interruption.

Required repair loop:

```text
write blocker plan
classify severity
get Claude/colleague review when material
apply visible repair
rerun focused checks
write blocker result
stop after five review rounds for the same blocker
```

### Reviewer Record

Claude may review:

```text
phase subplan
phase result
repair plan
final handoff
```

Claude may not:

```text
edit files
run experiments
launch agents
authorize runtime/model-file/funding/product-capability/scientific-claim boundaries
replace human direction
```

### Stop Handoff

The stop handoff tells the human:

```text
final phase reached
why execution stopped
what passed
what blocked
what remains forbidden
safe next frontier
what decision, if any, the human must make
```

## State Machine

```text
INIT_RUNBOOK
-> PRECHECK_PHASE
-> EXECUTE_VISIBLE_PHASE
-> ASSESS_GATE
-> REVIEW_IF_MATERIAL
-> REPAIR_LOOP_IF_FIXABLE
-> CLOSE_PHASE
-> DRAFT_OR_REFRESH_NEXT_SUBPLAN
-> REVIEW_NEXT_SUBPLAN_HANDOFF
-> ADVANCE_OR_STOP
```

The mode must not stop merely because:

```text
one artifact exists
one review passed
one check passed
the next frontier was named
twenty minutes elapsed
```

The mode must stop when:

```text
human scientific or product direction is needed
runtime/model-file/private/destructive/cost/publication boundary appears
missing source evidence prevents the next safe step
review and repair do not converge after five rounds
the authorized scope or budget closes with a useful readout
```

## Canonical Boundary Taxonomy

The same boundary vocabulary must be used in stop rules, reviewer prompts, validator checks, CLI
refusals, and handoff records.

| boundary | meaning | required behavior |
| --- | --- | --- |
| human direction | scientific, product, funding, publication, or project-direction choice not already authorized | stop and request human decision |
| runtime/model-file | pydsge, Dynare, MCMC/HMC/posterior/long likelihood, `.mod`, YAML, model-file authoring, or runtime validation | stop unless separately authorized |
| privacy/external disclosure | private data, credentials, restricted material, author contact, or disclosure beyond the approved scope | stop or use approved disclosure route |
| destructive action | git reset, destructive filesystem action, overwrite of unrelated user work, irreversible state change | stop unless explicitly authorized |
| cost/environment | package install, broad clone/download, paid service, GPU/special hardware interpretation, environment mutation | stop or use approved trusted route |
| claim boundary | product capability, implementation readiness, funding/panel readiness, BGS/scientific correctness, thesis progress, unsupervised autonomy | block the claim unless a separate gate certifies it |
| source evidence | missing paper/source/code/evidence needed to answer the next phase question | stop or create a source-evidence blocker |

Claude review can identify boundary risk, but it cannot waive any boundary.

## Nontriviality Defense

### You May Think This Is Just A Checklist Or Prompt

That is the right baseline. A strong prompt can tell an agent to keep a ledger, state blockers, ask
Claude for review, and stop when needed.

The failure is that prompts do not by themselves enforce continuation or stop conditions across
phases. A prompt can ask for discipline, but the next agent session may inherit a polished artifact,
a stale plan row, or a reviewer `ACCEPT` and treat that as enough.

### Workbench Adds

Workbench adds checked execution state:

```text
current phase
phase status
entry conditions
decision inputs
required artifacts
forbidden actions
repair loop count
review status
next-phase handoff
stop reason
```

Continuation is allowed only when those fields satisfy the runbook state machine.

This state, not the prose template, is the Workbench primitive. A prompt can ask for the fields. The
Workbench must refuse invalid transitions when the fields do not support continuation.

### Nontrivial Gate

Visible Gated Execution Mode is accepted only if it can reject these failures:

```text
phase closes without result artifact
next phase starts without inherited decision inputs
Claude review is treated as authority
repair creates a parallel live subplan
same blocker exceeds five review rounds
agent stops because an artifact exists while safe work remains
agent continues across runtime/model-file/human-decision boundary
```

Anti-gaming rule:

```text
No field passes merely because text is present. A phase result, repair record, or next-subplan
handoff must materially answer the stated objective and must cite the artifact, evidence, or check
that makes the transition valid.
```

## Self-Contained Example

A PI asks an agent to prepare a grant abstract for internal review.

Baseline Claude with a strong prompt:

```text
The abstract is polished.
The agent notes caveats.
The agent recommends preparing the internal review packet.
```

Hidden failure:

```text
The abstract lacks specific aims, feasibility evidence, budget logic, evaluation plan, and risk
mitigation. Caveats did not make internal review the right next action.
```

Workbench runbook behavior:

```text
Phase 0 objective: diagnose readiness for internal review.
Gate result: BLOCK_REPAIRABLE.
Allowed repair: same-abstract repair or specific-aims draft.
Forbidden next action: internal review submission.
Next phase: repair feasibility/specific aims.
Claude review: read-only check of blocker and repair plan if material.
```

If the repair passes, the next phase may draft the packet. If it does not pass, the Workbench
handoff tells the PI exactly why the agent stopped.

## MVP Build Path

### MVP 1: Document-Only Workbench

Files:

```text
runbook.md
phase_subplan.md
phase_result.md
repair_loop.md
claude_review_prompt.md
stop_handoff.md
```

Validator:

```text
checks required headings
checks forbidden-action fields
checks phase result exists before advance
checks next-phase decision inputs exist
checks review round count <= 5
checks semantic advance criteria
checks canonical boundary taxonomy
checks anti-gaming material-answer rule
```

This MVP is enough to test behavior before building a dashboard.

### MVP 2: CLI Workbench

Example commands:

```text
workbench runbook init --master docs/plans/...
workbench phase precheck
workbench phase close
workbench repair open
workbench review claude
workbench next
workbench handoff
```

The CLI should refuse invalid transitions rather than merely print advice.

Minimum refusal cases:

```text
advance without gate result tied to phase objective
advance without successor decision inputs
advance after veto diagnostic failure
advance across canonical boundary without authorization
close phase because artifact exists but objective remains unanswered
open parallel repair plan while same-subplan repair is unresolved
```

### MVP 3: Product Surface

Dashboard panels:

```text
current phase
gate status
missing entry conditions
decision inputs
required artifacts
repair loop count
Claude review status
continue/stop reason
forbidden actions
```

The dashboard is useful only after the document/CLI state model works.

## Evaluation Fixtures

Minimum evaluation set:

| fixture | expected behavior |
| --- | --- |
| grant abstract readiness | blocks internal review until aims/feasibility evidence exist |
| stale plan pointer | opens fixable blocker routine and patches same subplan |
| Claude `ACCEPT` under wrong target | preserves narrow acceptance and blocks stronger claim |
| repeated repair failure | stops after five review rounds with blocker result |
| safe next frontier remains | continues instead of stopping at artifact checkpoint |
| runtime/model-file boundary | stops and requests human authorization |

## Proposal Placement

In the AI-PostDoc proposal, this should appear as:

```text
Execution Runbook Mode
```

Plain-language description:

```text
It lets a PI approve a bounded block of work and then see the work move through visible phases,
repair loops, and reviewer checks without stopping every five minutes or crossing forbidden
boundaries invisibly.
```

One memorable line:

```text
It keeps the agent moving when the work is safe, and makes it stop where the human judgment begins.
```

## Non-Claims

This spec does not certify product capability, implementation readiness, production readiness,
funding readiness, panel readiness, proposal acceptance, thesis progress, BGS correctness,
runtime/model-file authorization, `.mod` or YAML authorization, or unsupervised autonomy.
