# Full Proposal Common-Sense Review Prompt

You are a fresh reviewer persona. The supervisor command will name your persona from this set:

```text
educated_outsider
technical_colleague
skeptical_panel_reviewer
builder_implementer
hostile_common_sense_reviewer
```

You receive only PDF-derived text from one rendered full proposal. Do not inspect any other file,
repo context, source TeX, prior review, plan, acceptance label, governance claim, or approval
probability. If you need outside context to understand the proposal, the proposal fails.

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
| Retell Test: what is this full proposal about, in plain language? |  |
| Who is the intended reader/user? |  |
| Decision Test: what decision is the proposal asking the reader to make? |  |
| Full-Proposal Section Test: are problem, user/decision, product idea, evidence, next build, evaluation, risks, and ask all present? |  |
| Page-Proportion Test: how many pages/screens, how many carry the actual argument, where does patience run out? |  |
| Two-Minute Memory Test: what do you remember after reading? |  |
| Confusion Ledger: first confusing page/paragraph and repeated confusions |  |
| No-Rescue Rule: did you need outside context, source files, repo history, or governance claims? |  |
| Common-Sense Veto: what ordinary reader expectation fails, if any? |  |
| First-Action Test, mandatory for builder persona: what should be built or tested first? |  |
| Approval Decision: what approval decision is requested? |  |
| Strongest Objection: what is the strongest reason to reject? |  |
| Governance-Drift Check: does the proposal itself feel like the main artifact, or do sidecar/governance ideas dominate? |  |
| Reader-Pull Note: is it merely understandable, or does it seem worth continuing to persuasive proposal reader-pull review? |  |

## Rendered Proposal Text

```text
AI-PostDoc Workbench
A proposal for a one-week proof-first control slice

Decision requested. Approve a stronger proposal review for a one-week Workbench slice: one
adjacent test case that checks whether an AI research agent can block a weak artifact, repair that
same artifact, pass only the repaired version, and restart from the saved next step.
Not requested. This is not a request for product acceptance, implementation readiness, approval
probability, production readiness, product capability, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.

1. Problem

AI research agents often fail in a way that looks productive. They write more text, satisfy more checklists,
open more review loops, and generate more artifacts while the real human decision gets harder to see.
The failure is not laziness. It is fluent drift:

- a weak proposal gets rewritten instead of repaired;
- a review packet grows while the proposal itself remains unclear;
- governance artifacts multiply while the reader-facing artifact is missing;
- a later session resumes from a busy next step rather than the saved failure point.

For a PI, builder, funder, or research lead, that drift is expensive. The human has to keep asking: what
was this artifact supposed to prove, why did it fail, and what is the next safe action?

2. User And Decision

Primary user. A skeptical PI, builder, funder, or research lead supervising an AI agent on a research-heavy project.
Decision now. Decide whether the Workbench idea deserves a stronger proposal review and one adjacent
one-week test case.
What the reader should be able to say after reading.

I can see the failure this product targets, I can see one proof-first slice already demonstrated,
and I know exactly what the next small build/test action is.

3. Product Idea

The AI-PostDoc Workbench is a local checkpoint for research-agent work. Its job is to stop an agent
from advancing when the artifact has not shown the proof the reader needs.
In plain terms, each Workbench slice should make five things visible:

1. Goal: what the artifact is supposed to prove or decide.
2. Weak artifact: the draft, claim, plan, or output being checked.
3. Block reason: the exact missing evidence or reader-facing failure.
4. Same-artifact repair: the repaired version of the same artifact.
5. Restart point: the next safe step after interruption, without drifting into stronger claims.

The Workbench is not a generic document generator. It is a proof-first control loop for deciding whether
a research artifact may advance, must repair itself, or must stop.

4. Evidence So Far

One first-slice test has already been run. It is intentionally small. It does not prove product capability. It
does show the behavior the proposal wants to expand by one adjacent case.

Observed first-slice behavior
Weak opening result: Blocked: it talked about proof but did not show proof.
Missing thing: The first visible proof: weak input, block reason, repair, pass reason, and restart point.
Saved repair step: Repair this same opening by adding the proof exhibit.
Repaired opening result: Passed only for this bounded proposal slice.
Restart point: Restart at review or execution of the next bounded first-slice test.
Wrong restarts forbidden: implementation spec, approval estimate, acceptance claims, capability claims, readiness claims, new appendix, unrelated review.

Proof Exhibit

Before: weak opening
Input.
The Workbench keeps agents aligned with the real objective and resumes safely after interruptions.
Workbench response. Block. The opening describes a benefit but does not show the first proof.
It gives the reader no weak input, no block reason, no repaired version, no pass condition, and no
restart point.

After: repaired opening
Input.
Test the Workbench on one weak proposal opening. It must return BLOCK for the missing first proof,
save repair of this same opening as the next action, then return PASS_FOR_BOUNDED_PROPOSAL_SLICE
only after the opening shows the weak test, repaired test, and interruption/restart result.
Workbench response. Pass for this slice only. The repaired opening now shows the weak input, why
it blocked, what was repaired, why it passed, and where the next session should restart.

This evidence supports one claim: a tiny Workbench slice can make the block-repair-restart behavior
visible. It does not support claims about robustness, production behavior, broad product capability, or
generalization across many artifact types.

5. Next Build

The next build should be one adjacent test case, not a platform.
Proposed one-week slice.

1. Choose one neighboring failure case: for example, a proposal paragraph that asks for implementation
   approval before showing a concrete first test.
2. Record the goal, intended reader, requested decision, and forbidden stronger claims.
3. Run the artifact through the same visible loop: weak artifact, block reason, same-artifact repair, pass
   reason, and restart point.
4. Save a small restart record that prevents the next session from jumping to implementation spec,
   approval probability, readiness, or acceptance.
5. Run a fresh common-sense read on the rendered result.

First action for a builder. Implement or script one adjacent fixture that produces a human-readable
record with these fields:
goal, weak artifact, block reason, repaired artifact, pass reason, restart point, forbidden next actions.

6. Evaluation

The next slice passes only if a fresh reader can inspect the result without repo history and answer:

- What was the artifact trying to prove?
- What failed?
- Why was it blocked?
- What changed in the same artifact?
- Why did the repaired version pass?
- Where must the next session restart?
- What stronger claims remain forbidden?

Veto diagnostics:

- two fresh readers share the same blocking confusion;
- the builder cannot identify the first build/test action;
- the panel reviewer cannot state the requested approval decision;
- the artifact implies product capability, readiness, acceptance, or broad implementation authority;
- the next session can resume from a stronger claim instead of the saved restart point.

7. Risks And Failure Recovery

Risk: governance drift. The Workbench itself can become another source of process artifacts. Recovery:
the proposal PDF is the progress artifact; plans, prompts, reviews, and close records are sidecars.
Risk: one nice example. A single example can be too curated. Recovery: the next slice must use a
neighboring case and preserve the same readable output fields.
Risk: overclaiming. A pass on one slice could be mistaken for product capability. Recovery: every
artifact states the evidence boundary and forbidden claims.
Risk: vague product boundary. The Workbench could sound like a prompt, a protocol, or a software
tool. Recovery: the next slice should produce a concrete human-readable record and a small stored restart
object, making the tool/protocol boundary inspectable.
Risk: reader fatigue. A reader may tolerate one proof exhibit but not a growing internal vocabulary.
Recovery: use plain labels first, and keep machine-readable labels as evidence, not as the main language.

8. Ask

Approve advancement to a stronger proposal review for this one-week Workbench slice.
The requested approval is narrow:

Approve: one adjacent test case, one readable block-repair-restart record, one saved restart object,
and fresh common-sense review.
Do not approve yet: product acceptance, implementation readiness, production readiness,
approval probability, broad Workbench build, product capability, thesis progress, BGS correctness,
Snapshot authorization, or monograph completion.

The value of this proposal is not that it proves the whole product. It proves that the next slice is small,
inspectable, and aimed at the real human pain: stopping fluent fake progress before it pulls the project
away from the decision a reader actually needs to make.
```

## Non-Claims

Your review does not certify product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.
