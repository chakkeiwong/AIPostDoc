# Two-Minute Reviewer Explanation

## Unit Contract

Create a short spoken-style explanation a panel reviewer could absorb in about two minutes.

## Explanation

The AI Postdoc Workbench is a local control tool for serious AI-assisted research work. Its user is
a PI or senior researcher who needs AI agents to produce thesis, proposal, or product-design
artifacts without drifting into polished fake progress. The pain is that current agents often give
good critique only after a weak artifact already exists. The Workbench changes the workflow: the
researcher starts with a task contract, the system checks the next artifact against that contract,
and a failed diagnostic blocks advancement until the same artifact is repaired and checked again.
The MVP is a local command-line/library loop for one project: task contracts, problem-to-product
response rows, blocking diagnostic results, scoped review records, a saved frontier queue, and an
append-only event log. The first build path is the local loop because it is the smallest way to
prove the product can stop the known failure: writing more prose while required product artifacts
are missing. A panel should approve this proposal now because the design turns AI Postdoc from
document rules into buildable research-control behavior with clear first tests. It is not claiming
production deployment, existing PATH-A code, BGS correctness, or implementation readiness.

## Required Explanation Checklist

| element | exact sentence or phrase | cold-reader takeaway | verdict |
| --- | --- | --- | --- |
| problem | "current agents often give good critique only after a weak artifact already exists" | The problem is late critique after weak output. | PASS |
| user | "a PI or senior researcher" | The user is a senior research supervisor. | PASS |
| workflow | "starts with a task contract... failed diagnostic blocks advancement until the same artifact is repaired" | Work proceeds by contract, diagnosis, repair, and rerun. | PASS |
| MVP boundary | "local command-line/library loop for one project" | The MVP is local and bounded. | PASS |
| buildability | "task contracts, problem-to-product response rows, blocking diagnostic results..." | The first build has concrete objects and tests. | PASS |
| why approve now | "smallest way to prove the product can stop the known failure" | The proposal asks approval for a focused proof of the core behavior. | PASS |
| non-claim | "It is not claiming production deployment, existing PATH-A code, BGS correctness, or implementation readiness." | The design is pre-implementation and scoped. | PASS |

## Diagnostic Checklist

| veto check | result |
| --- | --- |
| exceeds 150-250 word budget | PASS: 197 words |
| depends on prior thesis history | PASS: no |
| private vocabulary appears before human explanation | PASS: no |
| reviewer cannot repeat product/user/pain/MVP/build path | PASS |
| approval rationale missing | PASS |
| checklist absent or incomplete | PASS |
| non-claim absent or overpowers pitch | PASS |

## Same-Artifact Repair Log

```text
No repair required after local diagnostic. The explanation is short, plain, and covers product,
user, pain, workflow, MVP, build path, approval rationale, and non-claims.
```

## Final Verdict

```text
PASS
```

## Non-Claims

The explanation is a comprehension artifact, not evidence of implementation readiness.
