# Adoption-Case Dossier Slice

Status:

```text
TRIAL_C_REPAIRED_CANDIDATE
```

## Decision Requested

Authorize one supervised AI-Postdoc Workbench pilot on a real research project:

```text
one PI, one junior researcher or agent, one active research artifact, one week, one bounded restart
record, one same-artifact repair, one close record
```

The pilot should not ask whether AI-Postdoc is generally capable. It should ask a narrower adoption
question:

```text
Does Workbench reduce the PI's supervision loss when an AI research agent produces a plausible but
decision-unclear artifact?
```

## The Adopter

The first adopter is a PI or senior research lead supervising AI-assisted research on a project with
real technical stakes. The PI is not looking for a chatbot that writes more. They are trying to avoid a
specific loss: after an interruption, the next agent continues from a polished packet instead of the
missing decision.

The adopter has three constraints:

1. They cannot read every intermediate artifact in detail.
2. They cannot let the agent promote a local review or tidy packet into scientific, product, or funding
   readiness.
3. They still need the work to move: the system must preserve the next safe action, not merely say
   "be careful."

This is why the first adopter is not a general productivity user. The first adopter is someone whose
research work fails expensively when objective memory is lost.

## The Workflow

Without Workbench, the PI sees a familiar loop:

```text
agent produces a plausible artifact
-> artifact gains reviews, caveats, and supporting packets
-> PI asks the simple decision question
-> answer is buried or missing
-> next session resumes from the packet, not from the missing answer
```

With Workbench, the pilot workflow changes one thing: the artifact cannot advance until its decision
contract and restart boundary are explicit.

```text
artifact + decision contract
-> Workbench record: weak artifact, block reason, same-artifact repair, pass reason, restart point
-> restart object: allowed next action and forbidden stronger claims
-> PI reads the record and decides whether the repaired artifact may advance
```

The Workbench is valuable only if this changes reachable actions. A blocked proposal cannot become an
implementation spec. A static evidence memo cannot become runtime validation. A learner-comprehension
pass cannot become thesis readiness. The PI does not have to remember every caveat across sessions;
the restart object and source restart block carry that boundary forward.

## What The Pilot Would Measure

The pilot should use one real artifact from an active project, not a synthetic demo. The artifact can be
a proposal section, evidence memo, derivation note, implementation note, or checkpoint report. Before
Workbench touches it, the PI writes the decision they actually need to make:

```text
What would I approve next if this artifact were good enough?
What stronger claims are forbidden even if the artifact improves?
Where should the next session restart after interruption?
```

The pilot passes only if a skeptical reader can answer five questions from the repaired artifact and
Workbench record:

1. What decision was the artifact supposed to support?
2. Why did the weak artifact block?
3. What changed in the same artifact?
4. What exact next action is allowed?
5. What tempting stronger actions remain forbidden?

The practical metric is supervision loss avoided. The PI should not need a second meeting to rediscover
the missing decision, rescue the agent from a sidecar packet, or explain why a local pass is not product,
scientific, thesis, or funding readiness.

## Why This Is More Than Disciplined Prompting

A prompt can ask an agent to be careful. A checklist can remind it not to overclaim. Workbench is
different only if it persists and enforces the boundary:

- it records the artifact, decision, block reason, repair, pass reason, and restart point;
- it saves a machine-readable restart object for the next session;
- it rejects missing fields and forbidden stronger restarts before the record is reused;
- it patches important source artifacts with visible restart blocks when a sidecar alone is too easy to
  miss;
- it treats review acceptance as narrow evidence, not as a transferable certificate.

The pilot is therefore not a demo of eloquent review language. It is a test of whether objective memory
survives interruption and prevents a wrong next action.

## Evidence Already In Hand

The adoption case is no longer only a story. Two recent real-artifact trials give the pilot a narrow but
concrete basis:

| trial | artifact type | wrong restart blocked | saved restart |
| --- | --- | --- | --- |
| Trial A | BGS runtime-readiness evidence memo | pydsge/runtime debugging, BGS correctness, thesis or product progress from static evidence | `historical_predecessor_and_closest_executable_baseline_selection` |
| Trial B | MS08D learner-comprehension pass/close artifact | thesis progress, Snapshot finality, final readiness, executable/BGS correctness, product or funding readiness from local learner acceptance | `MS08E_CHAPTER1_DENSE_CLOSURE_POLISH` |

These trials do not prove general capability. They show that the Workbench pattern has already worked
on two different internal research-control artifact types. Trial C asks whether the same pattern can be
made legible enough for adoption: a PI should be able to see what supervision loss is reduced and what
pilot would test it next.

## Pilot Shape

The smallest useful pilot is:

```text
scope: one active research artifact
duration: one week or one supervised work block
operator: junior researcher or AI agent under PI review
Workbench output: record.md, restart.json, repaired artifact, close record
review: one local common-sense read plus one fresh reviewer/persona when available
pass condition: PI can approve or reject the next action without reconstructing repo history
```

The pilot should fail loudly if the repaired artifact is still mostly governance residue, if the reader
cannot name the allowed next action, or if the record implies a stronger claim than the evidence
supports.

## Rejection Conditions

Reject the pilot or require same-artifact repair if:

- the artifact does not name a concrete reader decision;
- the repair creates a new packet instead of repairing the same artifact;
- the PI still needs repo history to understand what changed;
- the record's next action points to implementation, approval probability, product capability, thesis
  progress, BGS correctness, or funding readiness without the required evidence;
- the artifact reads like internal governance rather than a decision aid.

## What Approval Buys

Approval buys one supervised pilot that tests whether Workbench can reduce the PI's objective-memory
burden on a real research artifact. It does not buy a platform build, full product adoption, funding-panel
readiness, implementation readiness, or general AI-Postdoc capability.

The decision after the pilot is equally bounded:

```text
If the pilot passes, decide whether to write a fuller adoption dossier with a concrete user workflow,
build path, evaluation ladder, budget, and due-diligence appendix.

If the pilot blocks, repair the same artifact or stop; do not scale the proposal.
```

## Non-Claims

```text
no product capability
no implementation readiness
no production readiness
no funding readiness
no panel readiness
no proposal acceptance
no thesis progress
no BGS correctness
no Snapshot finality
no unsupervised AI-Postdoc autonomy
```
