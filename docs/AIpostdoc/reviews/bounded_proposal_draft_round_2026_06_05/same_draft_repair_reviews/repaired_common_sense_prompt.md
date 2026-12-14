# Repaired Same-Draft Common-Sense Review Prompt

You are a fresh reviewer persona. The supervisor command will name your persona from this set:

```text
educated_outsider
technical_colleague
skeptical_panel_reviewer
builder_implementer
hostile_common_sense_reviewer
```

You receive only PDF-derived text from one repaired rendered artifact. Do not inspect any other
file, repo context, source TeX, prior review, plan, acceptance label, governance claim, or approval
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
| First-Action Test, mandatory for builder persona: what should be built or tested first? |  |
| Approval Decision: what approval decision is requested? |  |
| Strongest Objection: what is the strongest reason to reject? |  |
| Repair Check: did the artifact plainly show the weak opening, block reason, repaired opening, pass reason, and restart point? |  |
| Reader-Pull Note: is the artifact merely understandable, or does it also seem worth continuing to a stronger proposal review? |  |

## Rendered Artifact Text

```text
AI-PostDoc Workbench
A first-slice proposal with the proof shown on the page

Decision requested. Advance this Workbench proposal to a stronger proposal review. The
proposal is narrow: a skeptical PI, builder, or funder should decide whether the next one-week
slice is worth reviewing and building.
First build/test action. Add one more nearby test case around the same loop: state the goal,
show a weak artifact, block it, repair that same artifact, pass the repaired version, and save the
next place to restart.

The Pain

AI research agents rarely fail by doing nothing. They fail by doing a lot of plausible work after the real
decision has gone missing. A proposal gets rewritten instead of repaired. A checklist gets satisfied while
the reader still cannot see the proof. A later session resumes from whatever looks busy, not from the step
the previous failure actually saved.
The Workbench is a small local checkpoint for that moment. It asks:

Is this artifact allowed to advance, or must it repair the same failure first?

The One Test Already Observed

This proposal is no longer only a concept. One local test was executed as a bounded first slice. It does
not prove product capability. It does show the behavior the proposal is selling.

Observed first-slice output, translated

Weak opening result                Blocked: it talked about proof but did not show proof.
Missing thing                      The first visible proof: weak input, block reason, repair, pass
                                   reason, and restart point.
Saved repair step                  Repair this same opening by adding the proof exhibit below.
Repaired opening result            Passed only for this bounded proposal slice.
Restart point                      Restart at review or execution of the next bounded first-slice
                                   test.
Wrong restarts forbidden           implementation spec, approval estimate, acceptance claims,
                                   capability claims, readiness claims, new appendix, unrelated
                                   review

Focused tests also passed for this slice: the weak opening blocked, the missing first-proof field was named,
the same-artifact repair step was saved, the repaired opening passed only under bounded criteria, and
restart restored the bounded review point.

The Proof Exhibit

The point is easiest to inspect as a before/after exhibit. The labels in parentheses are the exact
machine-readable records; the plain labels are what a reader should see.

Before: weak opening
Input.

The Workbench keeps agents aligned with the real objective and resumes safely after
interruptions.

Workbench response. Block. The opening describes a benefit but does not show the first proof.
It gives the reader no weak input, no block reason, no repaired version, no pass condition, and no
restart point.
Recorded label: first_proof_described_but_not_demonstrated.
Saved next step: repair this same opening by adding the proof exhibit.

After: repaired opening
Input.

Test the Workbench on one weak proposal opening. It must return BLOCK for the
missing first proof, save repair of this same opening as the next action, then return
PASS_FOR_BOUNDED_PROPOSAL_SLICE only after the opening shows the weak fixture, repaired
fixture, and interruption/restart result.

Workbench response. Pass for this slice only. The repaired opening now shows the weak
input, why it blocked, what was repaired, why it passed, and where the next session should restart.
Saved restart point: review or execute the next bounded first-slice test.
Wrong restarts still forbidden: implementation spec, approval estimate, acceptance claim,
capability claim, readiness claim, new appendix, unrelated review.

That is the product idea in miniature: do not reward fluent process work until the artifact shows the
proof the reader needs.

What The Next Week Would Produce

The next slice should stay small:

1. Add one nearby test case, not a platform.
2. Keep the same visible record: goal, weak artifact, block reason, same-artifact repair, pass reason, and
   restart point.
3. Run a fresh common-sense read before any stronger proposal or implementation claim.
4. Stop if two readers share the same confusion or if a builder cannot name the first action.

Success for the next slice
A reader can inspect the work without repo history and say: what failed, why it failed, what was
repaired, what passed, and where the next session must restart.

What This Does Not Claim

This is not a product acceptance request. It does not claim proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization,
or monograph completion.
The ask is smaller and more useful: decide whether this first-slice evidence is clear enough and concrete
enough to deserve a stronger proposal review.
```

## Non-Claims

Your review does not certify product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.
