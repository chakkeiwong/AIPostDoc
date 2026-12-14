# Product Thesis One-Page Narrative

## Unit Contract

Create the product-first narrative that controls the title, abstract, opening, and first chapters of
the next generated thesis/PDF.

## Narrative

The thesis is an industrial design proposal for the **AI Postdoc Workbench**. The Workbench is a
stateful research operating console for AI-assisted scientific projects. Its first product problem
is not writing better prose. Its first product problem is preventing an agent from advancing when a
diagnostic has found a missing product artifact, a false claim, an unresolved frontier, or a review
scope mismatch.

The MVP is **PATH-A**, a repository-local CLI/library for one active project. PATH-A does three
things first: admits an `ObjectiveContract`, turns one defect into a complete `DefectResponse`, and
returns a `StepVerdict` that either permits advancement or blocks with a same-artifact repair
target. It persists the resulting `FrontierItem` so the system resumes the correct work after a
review, outage, or context reset.

The core user is a PI or senior researcher supervising long-running modeling and writing work with
AI agents. The secondary user is a research engineer implementing the first Workbench slice. The
thesis should let the PI understand the product and let the engineer see what to build first.

The case study is supporting evidence, not the product's identity. The BGS run matters because it
exposed product failures: good diagnostics did not control execution, review acceptance drifted
across targets, unreadable appendix material looked like progress, inherited chapter templates
survived by inertia, and missing schemas/APIs/tests were hidden by polished prose. Each retained
case chapter must therefore answer one question: what product decision does this evidence justify?

The next PDF should open as a product design document. It should show the Workbench architecture,
the end-to-end workflow from user action to persisted frontier, concrete schema/API/test examples,
EVAL fixtures, and a first-sprint plan. It should then show selected evidence chapters only where
they support product decisions. Archive completeness, page count, and old chapter coverage receive
zero credit.

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Product is AI Postdoc Workbench | PASS |
| BGS does not control title/abstract/opening | PASS |
| MVP and non-MVP boundary present | PASS |
| Case evidence appears as support, not identity | PASS |
| Implementation readiness not claimed | PASS |

## Same-Artifact Repair Log

```text
No repair required.
```

## Final Verdict

```text
PASS
```
