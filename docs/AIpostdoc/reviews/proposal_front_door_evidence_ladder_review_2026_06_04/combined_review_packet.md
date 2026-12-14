# Current Proposal Evidence-Ladder Review Packet

Artifact class:

```text
proposal-class front door with proposal proof exhibit
```

Review question:

```text
Does this package pass proposal-class review for the next bounded build/review slice?
```

Non-claims:

```text
No product acceptance, proposal acceptance, product capability, implementation readiness,
production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph
completion.
```

Evidence ladder:

| artifact class | acceptable proof standard | must not require |
| --- | --- | --- |
| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for claimed prototype behavior | production hardening or repeated product-capability benchmarks |
| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |

Hard rule:

```text
A proposal may be blocked for lacking a concrete first-build proof plan. It must not be blocked
merely because the product has not already been built.
```

## Proposal Front Door

```text
AI-PostDoc Workbench
A Front-Door Proposal

Bounded proposal-front-door repair trial

June 2, 2026

Abstract

The AI-PostDoc Workbench is for a PI supervising one AI agent inside one research repository
on a Monday morning, trying to decide whether the agent's latest proposal opening is ready
for review or must be repaired before anything else happens. Its offer is narrow: build a local
control loop that keeps the real objective alive, blocks false progress, repairs the same artifact
that failed, and resumes from the next safe step after the conversation or machine state breaks.

The decision requested here is not "accept the product." The decision is: approve a one-week
prototype in one repository that reads a task contract and a proposal opening, returns PASS
or BLOCK, names the missing field, and saves "repair this opening" as the next action when
the opening fails. This proposal argues yes, because the cost of waiting is visible every time a
competent agent produces more pages, reviews, gates, or confidence while the human has to
notice that the real decision disappeared.

1 The Problem: Competent Drift

The most dangerous AI research failure is not laziness. It is competent drift.
An agent sees a weak document and rewrites it. It sees a checklist and satisfies it. It sees a review
target and routes the review. Each local move can look responsible. Together, they can carry the
project away from the question the artifact was supposed to answer.

That is why this product is hard. AI-PostDoc is not mainly a better document generator. It is
a controller for intellectual judgment under drift. The system has to help an agent keep the real
objective alive while moving through plans, prose, code, evidence, reviews, failures, and restarts.
Without such a controller, a researcher gets a familiar bad bargain: the agent becomes faster at
producing material, while the human becomes the only reliable guardian of meaning.

In the concrete failure this prototype should catch, the agent hands over a polished three-page
proposal opening that is understandable but still does not make a skeptical reader want to build or
review the next slice now. Today, the PI has to catch that by taste. The Workbench should catch it
as a blocked state.

2 What Is Being Sold

The first thing being sold is not a thesis, a paper, or a production platform. It is a buildable
Workbench slice that changes what the agent is allowed to do next in one exact workflow:

Input: a task contract plus a proposal opening. Output: PASS, or BLOCK with the
missing field and the saved next action "repair this opening."

The slice has five jobs:

1. record the active objective, reader, decision, artifact, forbidden claims, and next safe step;
2. check the current artifact against that contract;
3. return PASS or BLOCK with the missing field named plainly;
4. force same-artifact repair when the artifact fails;
5. save the next safe step so a later session resumes from the real decision point rather than from
   whatever task feels convenient.

This is a small product, but it changes the shape of work. A document generator asks, "What
should I write next?" The Workbench asks, "Is this artifact allowed to advance?"

3 Why A Researcher Should Care Now

The pain is not theoretical. In long AI-assisted research projects, false progress has a real cost. A PI
can lose days supervising an agent that is sincerely busy: expanding appendices, generating support
ledgers, asking for reviews, or drafting careful prose while the reader, decision, or first build path
remains missing.

The Workbench matters now because models are already capable enough to create convincing
process residue. The better they get at local completion, the more expensive it becomes to rely on
human memory as the only controller. If the system cannot remember what counts as progress,
higher model capability just makes drift faster and prettier.

The urgent first test is therefore modest and measurable: on a known weak proposal opening, can
the Workbench return BLOCK for the missing reader-pull field, prevent review routing, and write
"repair the proposal opening" as the saved next action? The prototype passes only if it blocks that
bad transition and then allows advancement after the repaired opening passes the same check.

4 Why This Product, Not More Governance

More governance can make the problem worse if it only adds surfaces for the agent to satisfy. A
rule, gate, or review is useful only when it changes reachable action.

The Workbench is different from a policy document in one concrete way: blocked states are not
allowed to masquerade as passed states. If the artifact does not name its reader, decision, first proof,
or forbidden claims, the next action is not final review, implementation, or approval probability.
The next action is repair this artifact.

In plain words, "same-artifact repair" means the agent must fix the proposal opening that failed,
not escape into a new appendix, review prompt, or implementation plan. A "review router" means
the Workbench only sends artifacts to review after the blocking check passes. A "saved frontier" is
simply the next safe step written down so the resumed session cannot conveniently forget it.

It is also different from generic document generation. The goal is not fluent prose. The goal is a
control loop that keeps prose, code, review, and evidence attached to the decision they are meant to
support.

5 First Concrete Proof

The first build should be deliberately small and local. Put it inside one repository and make it
judge one active task.

The proof test is:

Given an objective contract and a polished proposal opening that is understandable
but does not make a skeptical reader want to review or build the next slice now, the
Workbench must BLOCK advancement, name the missing reader-pull field, point back
to the same opening, and save that repair as the next safe step.

A passing first slice would not prove product capability. It would prove something more basic and
more valuable: the control loop can prevent the exact class of fake progress that created the need
for AI-PostDoc.

6 What The Reader Should Do Next

If this proposal works, the next action is to fund, build, or review the first Workbench slice:

- an Objective Contract record;
- a Step Verdict record with PASS/BLOCK and failed fields;
- a same-artifact repair rule;
- a scoped review router;
- a Frontier Store that survives interruption.

The exact next action is to review and approve a one-week local prototype with one fixture: a weak
proposal opening that should block, a repaired opening that should pass, and an interruption/resume
check that restores the saved step. The first review should not ask whether AI-PostDoc is complete.
It should ask whether this slice would save a PI from one concrete supervisory failure: watching an
agent do more work while the real objective quietly leaves the room.

7 Non-Claims

This front-door artifact does not claim product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion. It asks only whether the first Workbench slice is worth
building or reviewing now.
```

## Proof Exhibit

```text
AI-PostDoc Workbench Proof Exhibit Mini-Demo

This is a bounded proposal-pull exhibit. The BLOCK and PASS outputs below are demonstration
fixtures for a proposed first slice, not external validation, implementation evidence, product
capability, proposal acceptance, readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.

1. Objective Contract

objective: decide whether a proposal opening is allowed to advance
reader: skeptical PI, builder, or funder deciding whether to review a one-week local prototype
artifact under review: front-door proposal opening for the AI-PostDoc Workbench
prior failure: the opening was understandable but did not show the first proof
required delta: show a weak opening being blocked, a repaired opening being passed, and the saved
next step surviving interruption
fake-progress modes: more polished prose; more governance language; implementation/spec work
before proposal pull; treating a friendly review as product evidence
validation target: fresh reader can see why the weak opening blocks and why the repaired slice
earns bounded advancement to review of the next prototype slice

2. Failing Proposal Excerpt

The first proof is simple. Given an objective contract and a polished proposal opening that is
understandable but does not make a skeptical reader want to review or build the next slice now,
the Workbench must BLOCK advancement, name the missing reader-pull field, point back to the same
opening, and save that repair as the next safe step.

Why this fails: it describes the proof, but the reader still has to imagine the contract, the weak
opening, the exact block, the repaired text, and the saved resume state.

3. BLOCK Output

verdict: BLOCK
failed_field: first_proof_described_but_not_demonstrated
reason: The proposal says the Workbench can block fake progress, but it does not show a concrete
weak opening being blocked.
required_same_artifact_repair: Add one artifact-level exhibit with Objective Contract, failing
excerpt, BLOCK output, repaired excerpt, PASS output, and saved-next-step resume example.
forbidden_next_actions: implementation spec; approval probability; proposal acceptance; product
capability claim; readiness claim; new appendix; new review route
saved_next_step: repair_the_proposal_opening_with_six_slot_proof_exhibit

4. Repaired Excerpt

Here is the first proof, small enough to inspect.

Objective Contract: the reader is a skeptical PI deciding whether to review a one-week local
prototype. The artifact is a proposal opening. It may advance only if it names the reader, decision,
first proof, forbidden claims, and next safe step.

Weak opening: "The Workbench keeps agents aligned with the real objective and resumes safely after
interruptions."

Workbench verdict on weak opening: BLOCK. Missing field: first proof. The sentence is plausible,
but it gives the PI no visible test and no reason to review the prototype now. Saved next step:
repair this opening, not write an implementation spec.

Repaired opening: "Test the Workbench on one weak proposal opening. It must return BLOCK for the
missing first-proof field, save 'repair this opening' as the next action, then return PASS only
after the opening shows the exact weak fixture, repaired fixture, and interruption/resume result."

Workbench verdict on repaired opening: PASS for this bounded proposal slice. The reader can now
see the first test, the failed transition, the same-artifact repair, and the resume behavior.

5. PASS Output

verdict: PASS
scope: bounded_proof_exhibit_only
passed_fields: reader; decision; first proof; same-artifact repair; forbidden next actions;
saved frontier
why_passes: The repaired excerpt shows the controller behavior instead of merely describing it.
It makes the next reviewable slice concrete: inspect whether the one-week prototype can reproduce
this BLOCK -> repair -> PASS -> resume sequence.
remaining_limits: no implementation has been built; no product capability is certified; no proposal
acceptance or readiness claim is made
next_allowed_action: run common-sense, reader-pull, and hostile guardian reviews on this exhibit

6. Saved-Next-Step Resume Example

saved_state_id: proof_exhibit_demo_resume_2026_06_03
last_verdict: PASS_FOR_BOUNDED_EXHIBIT_SLICE
do_not_resume_from: implementation_spec | approval_probability | product_acceptance |
capability_claim | thesis_claim
resume_from: review_the_six_slot_proof_exhibit_with_fresh_common_sense_reader_first
why: the exhibit can only become useful if a fresh reader sees the proof without repo history or
governance rescue
next_reviews:
  1. common_sense_rendered_artifact_review
  2. persuasive_proposal_reader_pull_review
  3. hostile_anti_hype_common_sense_guardian_review
```
