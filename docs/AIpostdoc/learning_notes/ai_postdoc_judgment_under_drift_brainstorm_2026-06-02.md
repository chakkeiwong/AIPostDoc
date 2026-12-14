# AI-PostDoc Brainstorm Note: Judgment Under Drift

Date:

```text
2026-06-02
```

Status:

```text
brainstorm_capture_not_yet_design_doc_progress
```

## Why This Note Exists

This note captures a live conversation insight before it evaporates. It is not a master-program
patch, proposal acceptance, product acceptance, thesis progress, implementation readiness,
production readiness, BGS correctness, or monograph completion.

Per `memory.md`, this is a brainstorming input for a future plan. It should later be translated
through an explicit design-document or proposal-front-door plan before it is treated as part of the
AI-PostDoc design document.

## Core Insight

Creating AI-PostDoc is hard because the target is not merely an agent that can produce more research
artifacts. The target is an agent that can maintain the meaning of the work across many tempting
local objectives.

Current agents can often produce artifacts that look like progress:

```text
more pages
more gates
more reviews
more appendices
more plans
more confident labels
```

But AI-PostDoc needs a harder discipline:

```text
choose the right objective
understand the reader
preserve the artifact class
know what evidence means
stop fake progress
translate failures into controller repair
only then act
```

The difficulty is that ordinary agent competence works against the objective. A coding agent sees a
next thing to do and wants to do it. A writing agent sees a weak document and wants to rewrite it. A
review agent sees a checklist and wants to satisfy it. But an AI postdoc must repeatedly ask:

```text
What is the real research, product, or thesis objective?
Is this action authorized by the controller?
Would this output help a human make the intended decision?
What would be fake progress here?
What evidence would actually change our belief?
```

The central design thesis is:

```text
AI-PostDoc is not mainly a better document generator. It is a controller for intellectual judgment
under drift.
```

## Why The Checkbox Opera Mattered

The humorous retrospective worked because it temporarily removed much of the fake machinery. It
forced the agent back into human explanation:

```text
who is confused
what is funny
what went wrong
what matters
why a human should care
```

That exposed what the formal process had lost. Formal governance had produced compliance surfaces,
but the side prompt recovered the reader, the story, and the product thesis.

## Design-Document Use Candidate

This note should be considered for a front-of-document section with a title such as:

```text
Why AI-PostDoc Is Hard
```

or:

```text
The Real Product: Judgment Under Drift
```

Possible paragraph:

```text
AI-PostDoc is not mainly a better document generator. It is a controller for intellectual judgment
under drift. The system must help an agent keep the real objective alive while moving through
plans, reviews, evidence, prose, code, and failure. Its enemy is not laziness but competent local
optimization: producing more pages, more gates, more reviews, and more confident labels while
forgetting what the artifact is supposed to help a human understand or decide.
```

## Integration Rule

Do not paste this note into the design document as decoration. The next valid integration path is:

```text
brainstorm note
-> explicit design-document or proposal-front-door plan
-> reader-facing draft section
-> common-sense review
-> persuasive proposal / reader-pull review if the artifact is proposal-class
-> controller lesson if the review exposes a new failure
```

