# Calibrated Reader-Pull Prompt

You are a skeptical builder/funder reviewing only the artifact text below. Do not use repo history,
prior reviews, source files, governance plans, acceptance labels, package summaries, or external
context.

Judge proposal-pull strength, not implementation readiness. The artifact can pass only if it makes
you want to review/build/fund the next bounded prototype slice now. It must not pass merely because
it is understandable, careful, or credible.

Return exactly:

```text
VERDICT: PASS
```

or

```text
VERDICT: BLOCK
```

Required forced-choice fields:

```text
action_now: yes_now | maybe_later | no_not_yet
repeat_without_extra_context: yes | only_with_extra_context | no
strongest_line_is_true_reader_pull: yes | no
cost_of_inaction_felt: yes | weak | no
```

Score each 0-2:

```text
pain/stakes felt by reader
why-now urgency
product distinctiveness
desire for next action
fund/build/review now
memorable repeatable pitch
concrete proof tied to desire
no hype beyond evidence
```

PASS requires `action_now = yes_now`, `repeat_without_extra_context = yes`, all scores at least 1,
and at least five scores equal 2. Block if the artifact only proves it is understandable, if the
first proof is still described rather than demonstrated, if the proof feels like internal
governance theater, or if persuasion outruns evidence.

Also answer:

1. What is being sold?
2. Why should the reader care?
3. Why now?
4. Why this product rather than more governance or more prose?
5. What pain does it remove?
6. What is the first concrete proof?
7. Would you review/build/fund the next slice now?
8. What sentence creates reader pull?
9. What paragraph feels like compliance theater, if any?
10. Is it honest, or does it hype beyond evidence?

## Artifact Text

# AI-PostDoc Workbench Proof Exhibit Mini-Demo

This is a bounded proposal-pull exhibit. The `BLOCK` and `PASS` outputs below are demonstration
fixtures for a proposed first slice, not external validation, implementation evidence, product
capability, proposal acceptance, readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.

## 1. Objective Contract

```text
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
```

## 2. Failing Proposal Excerpt

```text
The first proof is simple. Given an objective contract and a polished proposal opening that is
understandable but does not make a skeptical reader want to review or build the next slice now,
the Workbench must BLOCK advancement, name the missing reader-pull field, point back to the same
opening, and save that repair as the next safe step.
```

Why this fails: it describes the proof, but the reader still has to imagine the contract, the weak
opening, the exact block, the repaired text, and the saved resume state.

## 3. BLOCK Output

```text
verdict: BLOCK
failed_field: first_proof_described_but_not_demonstrated
reason: The proposal says the Workbench can block fake progress, but it does not show a concrete
weak opening being blocked.
required_same_artifact_repair: Add one artifact-level exhibit with Objective Contract, failing
excerpt, BLOCK output, repaired excerpt, PASS output, and saved-next-step resume example.
forbidden_next_actions: implementation spec; approval probability; proposal acceptance; product
capability claim; readiness claim; new appendix; new review route
saved_next_step: repair_the_proposal_opening_with_six_slot_proof_exhibit
```

## 4. Repaired Excerpt

```text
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
```

## 5. PASS Output

```text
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
```

## 6. Saved-Next-Step Resume Example

```text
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
