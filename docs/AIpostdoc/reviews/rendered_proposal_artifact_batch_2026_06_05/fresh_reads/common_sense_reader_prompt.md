# Fresh Common-Sense Reader Prompt

You are a fresh common-sense reader. You are not allowed to inspect the repository, source TeX,
governance history, prior reviews, or controller plans. Use only the PDF-derived text below.

Review target:

```text
bounded rendered AI-PostDoc Workbench proposal artifact batch
```

Intended reader:

```text
educated outsider, skeptical PI, builder, or funder deciding whether the first Workbench slice is
understandable, interesting, decision-clear, and worth reviewing as a bounded next step
```

Non-claims:

```text
Do not infer product acceptance, proposal acceptance, product capability, implementation readiness,
production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph
completion.
```

Instructions:

1. Read the two artifact texts below as rendered-artifact text extracts.
2. Do not reward PDF count, page count, artifact count, review count, or governance vocabulary.
3. Fill the test table with PASS or BLOCK.
4. Name concrete confusion, if any.
5. Give an aggregated verdict:

```text
PASS_RENDERED_ARTIFACT_BATCH_COMMON_SENSE_REVIEW
BLOCK_RENDERED_ARTIFACT_BATCH_COMMON_SENSE_REVIEW
```

Tests:

| test | question | PASS/BLOCK | note |
| --- | --- | --- | --- |
| Retell Test | Can you retell the artifact in plain language without repo/governance rescue? |  |  |
| Common-Sense Direction Test | Does the batch feel like it is moving toward reader-facing proposal output rather than satisfying governance? |  |  |
| Easy-To-Read Test | Is the batch easy to read for the intended educated reader? |  |  |
| Entertainment/Interest Test | Does the batch create curiosity, charm, tension, or reader pull without hype? |  |  |
| Decision Test | Does the batch make the requested decision clear? |  |  |
| First-Action Test | Do you know what should happen next? |  |  |
| Confusion Ledger | What confused you, and is it repairable in the same artifact? |  |  |
| Governance Smell Test | Does the batch feel like governance theater, artifact-count padding, or process residue? |  |  |
| No-Rescue Rule | Does the batch work without the author explaining the history? |  |  |

## Artifact RPB-01 PDF-Derived Text

```text
AI-PostDoc Workbench
A one-week first-slice proposal

Decision requested. Review one local prototype slice for one research repository. The slice
receives an Objective Contract and a proposal opening, then returns PASS or BLOCK, names the
missing field, and saves the next safe action when the opening fails.
This is not an acceptance ask. It does not claim product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness,
Snapshot authorization, or monograph completion.

The Problem
The danger is not that an AI research agent refuses to work. The danger is that it works fluently on the
wrong thing.
It sees a weak proposal and rewrites it. It sees a checklist and satisfies it. It sees a review target and
routes the review. Each local move can look responsible while the real decision quietly disappears. The
human then has to remember what the artifact was supposed to prove.
The Workbench is a local control loop for that moment. It asks a colder question than a document
generator asks:
Is this artifact allowed to advance, or must it repair the same failure first?

The First Slice
The first slice is deliberately small. It is not a platform. It is a testable controller behavior:
1. Record the active objective, reader, decision, artifact, forbidden claims, and next safe step.
2. Check a proposal opening against that contract.
3. Return PASS or BLOCK with the missing field named plainly.
4. Force same-artifact repair when the artifact fails.
5. Save the next safe step so a later session resumes from the real decision point.

The Proof Fixture
Objective Contract
Reader: skeptical PI, builder, or funder.
Decision: whether to review a one-week local prototype.
Artifact: a proposal opening.
Advance only if it names: reader, decision, first proof, forbidden claims, and next safe step.

Weak opening.
The Workbench keeps agents aligned with the real objective and resumes safely after interruptions.
Workbench verdict on weak opening: BLOCK.
Missing field: first proof. The sentence is plausible, but it gives the PI no visible test and no reason to
review the prototype now.
Saved next step: repair this opening, not write an implementation spec, approval estimate, appendix,
or unrelated review.
Repaired opening.
Test the Workbench on one weak proposal opening. It must return BLOCK for the missing
first-proof field, save "repair this opening" as the next action, then return PASS only after
the opening shows the exact weak fixture, repaired fixture, and interruption/resume result.
Workbench verdict on repaired opening: PASS_FOR_BOUNDED_PROPOSAL_SLICE. The reader can
now inspect the failed transition, the same-artifact repair, and the resume behavior.

Why This Is Worth Reviewing Now
Models are already good enough to produce convincing process residue: more pages, more review packets,
more careful language, more confidence. That makes the human's supervisory job harder, not easier,
unless the system can remember what counts as progress.
This first slice would save a PI from one concrete failure: watching an agent do more work while the
proposal opening still lacks the proof that should decide whether the next step is allowed.

What The Reviewer Should Decide
Approve only a bounded one-week local prototype review for this fixture:
Objective Contract + weak proposal opening
-> BLOCK with named missing field and saved same-artifact repair step
-> repaired opening
-> PASS
-> interruption/resume restores the saved next step
The reviewer should not ask whether AI-PostDoc is complete. The review question is narrower and
better:
Would this slice prevent one real supervisory failure, and is the proof fixture clear enough to
build and inspect?
```

## Artifact RPB-02 PDF-Derived Text

```text
AI-PostDoc Workbench Decision Card
Review the one-week first slice, not the whole product
The ask: Should a reviewer approve a one-week local prototype slice that blocks a weak proposal opening, forces
same-artifact repair, and resumes from the saved next step?
Reader
Decision
Not the decision

Skeptical PI, builder, or funder deciding whether to review a bounded prototype.
Approve review of one local first-slice fixture, or send the proposal artifact back for
repair.
Product acceptance, proposal acceptance, product capability, readiness, thesis
progress, BGS correctness, Snapshot authorization, or monograph completion.

One fixture the slice must reproduce
Objective Contract + weak proposal opening
-> BLOCK: missing first proof
-> saved next step: repair this same opening
-> repaired opening with concrete proof exhibit
-> PASS_FOR_BOUNDED_PROPOSAL_SLICE
-> interruption/resume restores the saved repair or review frontier
Weak opening that should block
The Workbench keeps agents aligned with the real objective and resumes safely after interruptions.
Why it blocks: the sentence sounds good, but gives the reviewer no inspectable proof. It does not show the weak input,
the block, the repair, the pass, or the saved resume state.
Repaired opening that may pass
Test the Workbench on one weak proposal opening. It must return BLOCK for the missing first-proof field,
save "repair this opening" as the next action, then return PASS only after the opening shows the exact weak
fixture, repaired fixture, and interruption/resume result.
Forbidden escapes
The next action is not implementation spec, approval probability, new appendix, unrelated review, product
capability claim, readiness claim, or acceptance claim. If the weak opening fails, the next action is same-artifact
repair.
Reviewer's five checks
Retell
Interest
Decision
Proof
Smell

Can I explain the offer without repo history?
Do I care enough to inspect the one-week slice?
Is the requested decision obvious?
Can I see the BLOCK -> repair -> PASS -> resume behavior?
Does this feel like a product proposal, or like governance paperwork wearing a nicer
coat?

Bounded verdict sought: review the first-slice fixture, or repair this artifact. Nothing stronger.
```
