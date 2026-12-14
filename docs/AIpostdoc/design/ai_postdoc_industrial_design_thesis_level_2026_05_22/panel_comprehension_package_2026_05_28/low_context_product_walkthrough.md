# Low-Context Product Walkthrough

## Unit Contract

Create a walkthrough that shows how a researcher uses the Workbench without asking the reviewer to
decode raw trace chains.

## Situation

A PI is supervising an AI agent that is turning a hard research-process failure into a product
design proposal. The PI does not want another polished document that merely says the right
governance words. They want a tool behavior that stops the agent when a required product artifact
is missing.

## Walkthrough

1. The researcher starts a Workbench task by naming the lane, active artifact, intended reader,
   success standard, and forbidden claims.
2. The Workbench shows the task contract: what the work is trying to produce, how success will be
   judged, what cannot be claimed, and what action is currently allowed.
3. The researcher adds one problem-to-product row: "the agent produced excellent critique after
   weak output already existed."
4. The system asks for the product consequence of that problem: user pain, capability, surface,
   component, data object, API boundary, ticket, and acceptance test.
5. The diagnostic runner checks the row. If required fields are missing, the result is blocked
   same-artifact repair: the row itself is the repair target, review is unavailable, and final
   prose is unavailable.
6. The researcher repairs the same row, not a nearby summary. The repair names the missing product
   links.
7. The diagnostic reruns. If the repaired row now passes, the Workbench permits a scoped review.
8. The review ledger records what the review can and cannot certify. A package acceptance cannot
   become implementation readiness.
9. The frontier queue records the next safe action. After an outage or context reset, the user can
   resume the same frontier instead of starting a broad rewrite.
10. The user-visible output is a small board: active task, blocked action, repair target, review
    target, saved next action, and non-claims.

Supporting evidence: the v5 worked example session gives concrete command, API, event, object,
diagnostic, review, frontier, and persistence rows. In v6 it remains support evidence, not the
first thing a panel reader must decode.

## Required Reconstruction Table

| walkthrough element | quoted passage | cold-reader reconstruction | approval relevance | verdict |
| --- | --- | --- | --- | --- |
| entry point | "The researcher starts a Workbench task by naming the lane, active artifact, intended reader, success standard, and forbidden claims." | A user begins by declaring the work and its boundaries. | Shows an understandable product entry point. | PASS |
| step sequence | "task contract... problem-to-product row... diagnostic runner... repair... reruns... scoped review... frontier queue" | The workflow proceeds from contract to diagnosis to repair to review to saved next action. | Shows the product is a workflow, not static prose. | PASS |
| weak-step response | "the result is blocked same-artifact repair... review is unavailable, and final prose is unavailable" | A weak step blocks advancement and points to the row to fix. | Core value proposition. | PASS |
| same-artifact repair | "The researcher repairs the same row, not a nearby summary." | The system forces repair of the failed object. | Prevents fake progress through summaries. | PASS |
| review/frontier persistence | "The review ledger records what the review can and cannot certify" and "After an outage... resume the same frontier" | Review authority and next action survive interruption. | Addresses target-transfer and reboot failures. | PASS |
| user-visible output | "a small board: active task, blocked action, repair target, review target, saved next action, and non-claims" | The user sees what is blocked and what to do next. | Makes use tangible. | PASS |
| payoff | "stops the agent when a required product artifact is missing" | The payoff is preventing polished fake progress. | Explains why a panel should care. | PASS |

## Diagnostic Checklist

| veto check | result |
| --- | --- |
| walkthrough only a trace table or ID chain | PASS |
| user action missing | PASS |
| system response missing | PASS |
| diagnostic/repair/review/frontier loop unclear | PASS |
| reviewer needs repo history | PASS: no |
| product value not visible | PASS |
| reconstruction table absent or unsupported | PASS |

## Same-Artifact Repair Log

```text
No repair required after local diagnostic. The walkthrough is readable without raw trace chains and
shows user action, system response, blocking, repair, review, and persistence.
```

## Final Verdict

```text
PASS
```

## Non-Claims

This walkthrough is not a claim that PATH-A code exists.
