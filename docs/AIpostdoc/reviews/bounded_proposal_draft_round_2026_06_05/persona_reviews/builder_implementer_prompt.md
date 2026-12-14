# Common-Sense Persona Review Prompt

Persona:

```text
builder_implementer
```

You are receiving only PDF-derived text from one rendered artifact. Do not inspect any other file,
repo context, source TeX, prior review, plan, acceptance label, governance claim, or approval
probability. If you need outside context to understand the artifact, the artifact fails.

Start with exactly one:

```text
VERDICT: PASS
```

or

```text
VERDICT: BLOCK
```

Then answer the required questions.

## Required Questions

| test | answer |
| --- | --- |
| Retell Test: what is this artifact about, in plain language? |  |
| Who is the intended reader/user? |  |
| Decision Test: what decision is the artifact asking the reader to make? |  |
| Page-Proportion Test: how many pages/screens, how many carry the actual argument, where does patience run out? |  |
| Two-Minute Memory Test: what do you remember after reading? |  |
| Confusion Ledger: first confusing page/paragraph and repeated confusions |  |
| No-Rescue Rule: did you need outside context, source files, repo history, or governance claims? |  |
| Common-Sense Veto: what ordinary reader expectation fails, if any? |  |
| First-Action Test: what should be built or tested first? |  |
| Approval Decision: what approval decision is requested? |  |
| Strongest Objection: what is the strongest reason to reject? |  |
| Reader-Pull Note: is the artifact merely understandable, or does it also seem worth continuing to a persuasive-proposal review? |  |

As the builder/implementer, the First-Action Test is mandatory. If you cannot name the first
build/test action from the artifact itself, block.

## Rendered Artifact Text

```text
AI-PostDoc Workbench
A first-slice proposal backed by one observed fixture

Decision requested. Advance this Workbench proposal to a persuasive reader-pull review. The
proposal is narrow: a skeptical PI, builder, or funder should decide whether the next one-week
slice is worth reviewing and building.
First build/test action. Add one adjacent fixture around the same control loop: Objective
Contract, weak artifact, BLOCK, same-artifact repair, PASS, and saved resume frontier.

The Pain

AI research agents rarely fail by doing nothing. They fail by doing a lot of plausible work after the real
decision has gone missing. A proposal gets rewritten instead of repaired. A checklist gets satisfied while
the reader still cannot see the proof. A later session resumes from whatever looks busy, not from the step
the previous failure actually saved.
The Workbench is a small local control loop for that moment. It asks:

Is this artifact allowed to advance, or must it repair the same failure first?

The One Fixture Already Observed

This proposal is no longer only a concept. One local fixture was executed as a bounded first slice. It does
not prove product capability. It does show the behavior the proposal is selling.

Observed first-slice output

Weak artifact verdict              BLOCK
Failed field                       first_proof_described_but_not_demonstrated
Saved repair step                  repair_the_proposal_opening_with_six_slot_proof_exhibit
Repaired artifact verdict          PASS_FOR_BOUNDED_PROPOSAL_SLICE
Resume frontier                    review_or_execute_bounded_first_slice_fixture
Forbidden resumes                  implementation spec, approval probability, acceptance claims,
                                   product-capability claims, readiness claims, new appendix,
                                   unrelated review

Focused tests also passed for this slice: the weak opening blocked, the missing first-proof field was named,
the same-artifact repair step was saved, the repaired opening passed only under bounded criteria, and
resume restored the bounded review frontier.

What The Fixture Shows

Weak opening.

The Workbench keeps agents aligned with the real objective and resumes safely after interruptions.

Why it blocked. The sentence sounds reasonable, but it gives the reader no visible proof. It does not
show the weak input, the blocked field, the repair, the pass condition, or the resume frontier.
Repaired opening.

Test the Workbench on one weak proposal opening. It must return BLOCK for the missing
first-proof field, save repair of this same opening as the next action, then return
PASS_FOR_BOUNDED_PROPOSAL_SLICE only after the opening shows the weak fixture, repaired fixture,
and interruption/resume result.

That is the product idea in miniature: do not reward fluent process work until the artifact shows the
proof the reader needs.

What The Next Week Would Produce

The next slice should stay small:

1. Add one adjacent fixture, not a platform.
2. Keep the same visible record: objective, weak artifact, BLOCK, repair, PASS, and resume frontier.
3. Run a fresh common-sense read before any proposal-pull or implementation claim.
4. Stop if two readers share the same confusion or if a builder cannot name the first action.

Success for the next slice
A reader can inspect the work without repo history and say: what failed, why it failed, what was
repaired, what passed, and where the next session must resume.

What This Does Not Claim

This is not a product acceptance request. It does not claim proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization,
or monograph completion.
The ask is smaller and more useful: decide whether this first-slice evidence is clear enough and concrete
enough to deserve a persuasive proposal reader-pull review.
```

## Non-Claims

Your review does not certify product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.
