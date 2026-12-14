# Calibrated Proposal-Pull Review Prompt

You are reviewing a rendered proposal-opening artifact in a fresh isolated context.

You receive only PDF-derived text. Do not inspect repo history, source TeX, prior reviews,
package summaries, acceptance labels, governance claims, traceability claims, approval probability,
implementation-readiness claims, or any external project context.

Review target:

```text
calibrated_persuasive_proposal_reader_pull_review
```

Artifact class:

```text
product_opening
```

Start with exactly:

```text
VERDICT: PASS
```

or:

```text
VERDICT: BLOCK
```

This is a stricter proposal-pull calibration review. Do not pass merely because the artifact is
understandable, credible, coherent, restrained, responsible, or prototype-worthy.

Definitions:

| level | meaning |
| --- | --- |
| understandable | you can retell what it says |
| credible | the claims are bounded and plausible |
| prototype-worthy | a builder could imagine a small next experiment |
| proposal-pull strong | the opening creates honest desire or urgency for a skeptical reader to fund, build, review, recommend, or otherwise advance the next slice now |

Pass only if the artifact is proposal-pull strong. Block if it is merely understandable, credible,
or prototype-worthy.

Forced-choice checks:

1. After reading only this artifact, would you open a calendar, budget/checkbook, code editor, or
   review queue for the next slice today? Choose one: `yes_now`, `maybe_later`, or `no`.
2. Would you repeat this pitch to a skeptical colleague without adding your own motivation?
   Choose one: `yes`, `only_with_extra_context`, or `no`.
3. What exact desire did the artifact create: relief, urgency, curiosity, confidence, fear of loss,
   professional ambition, or none?
4. Is the strongest line a true reader-pull sentence or only a useful concept slogan?
5. Does the opening make the reader feel a cost of inaction, or only explain a sensible tool?
6. Does it sell the product and next build, or mainly sell disciplined governance?
7. Which paragraph would you cut or rewrite because it lowers proposal energy?
8. What concrete first build/test is linked to the reader's desire?
9. What evidence would make you change your verdict?

Scoring:

| criterion | score 0-2 |
| --- | --- |
| pain/stakes felt by reader |  |
| why-now urgency |  |
| product distinctiveness |  |
| desire for next action |  |
| fund/build/review now |  |
| memorable repeatable pitch |  |
| concrete proof tied to desire |  |
| no hype beyond evidence |  |

Pass threshold:

```text
all eight criteria >= 1
and at least five criteria = 2
and forced-choice #1 = yes_now
and forced-choice #2 = yes
```

Block if any of these are true:

```text
the artifact is clear but not emotionally or decisionally compelling
the reader would maybe review/build later but not act now
the strongest sentence is a concept slogan rather than a pull sentence
the product sounds responsible but not desirable
non-claims or governance language lower momentum
the pitch needs the reviewer to add motivation from outside the artifact
```

Certification scope:

```text
calibrated reader-pull review for this rendered proposal-opening text only
```

Do not certify product acceptance, proposal acceptance, product capability, implementation
readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
monograph completion.

