# Reviewer FAQ

## Unit Contract

Give a fresh critical panel reviewer direct plain-language answers to the most likely questions
without making the FAQ the only comprehension path.

## FAQ

### What is the AI Postdoc Workbench?

It is a local control tool for AI-assisted research work. It admits a task, checks whether the next
artifact meets the task contract, blocks weak artifacts, routes scoped review, and resumes the
saved next action after interruption.

### Who uses it?

The primary user is a PI or senior researcher supervising AI agents on long research, writing, or
product-design projects.

### What pain does it solve?

It prevents good critique from arriving only after weak prose or weak product artifacts have
already been generated. The Workbench stops the bad step at the moment a required artifact fails.

### What is the MVP?

The MVP is a local command-line/library loop for one active project: task contracts, product
response rows, blocking diagnostics, scoped review records, saved frontiers, and an append-only
event log.

### What is not in the MVP?

The MVP excludes production deployment, a full web app, broad retrieval, full MCP orchestration,
automatic model correction, BGS correction, and any implementation-readiness claim.

### Why is this not just a rules-based document generator?

A document generator can imitate headings and checklists. The Workbench owns state: when a
diagnostic fails, review and final prose become unreachable until the same artifact is repaired and
passes.

### Why approve this now?

The first build path is narrow enough to build and test, and it targets the central failure already
observed in the case study: agents advancing while a required product artifact is missing.

## Diagnostic Checklist

| veto check | result |
| --- | --- |
| FAQ replaces main narrative | PASS: FAQ is supplemental; Phase 02 and Phase 03 are the main path |
| FAQ relies on internal IDs | PASS: no |
| MVP and non-MVP unclear | PASS |
| doc-generator distinction missing | PASS |
| implementation readiness claimed | PASS: no |

## Same-Artifact Repair Log

```text
No repair required after local diagnostic. The FAQ supports, but does not substitute for, the
integrated narrative.
```

## Final Verdict

```text
PASS
```
