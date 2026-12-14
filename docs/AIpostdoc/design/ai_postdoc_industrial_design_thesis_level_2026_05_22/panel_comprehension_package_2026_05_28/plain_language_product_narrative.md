# Plain-Language Product Narrative

## Unit Contract

Create a one-page product narrative that explains the AI Postdoc Workbench in plain language before
any internal IDs, schemas, or trace artifacts appear.

## Panel-Readable Narrative

The AI Postdoc Workbench is a local research-control tool for a PI or senior researcher supervising
AI agents on long research and writing projects. It turns a requested piece of work into a clear
task contract, checks whether the next artifact actually satisfies that contract, blocks weak
artifacts before they become polished prose, and saves the exact next action so the same work can
resume after interruption.

The pain is familiar: an AI agent can produce excellent critique after it has already generated a
weak thesis section, proposal, or product artifact. The Workbench changes that failure mode. When
it finds a weak step, it does not merely warn the user; it names the failed requirement, points to
the same artifact that must be repaired, prevents advancement, and reruns the diagnostic before
review or writing can continue.

The MVP is a local command-line/library Workbench for one active project. It includes a task
contract panel, a problem-to-product response board, a diagnostic runner, a scoped review ledger,
an append-only event log, and a frontier queue that resumes the saved next action. The MVP does not
include a production web app, broad retrieval service, autonomous theorem correction, BGS model
correction, deployment hardening, or any claim that the first build path already exists.

The first build path is the local Workbench loop because it attacks the highest-value failure:
agents advancing when a required product artifact is missing. The first slice builds task
contracts, defect responses, blocking diagnostic verdicts, review records, saved frontiers, and
two acceptance tests: one test that blocks a missing product-response row, and one test that resumes
the saved frontier after an outage.

A panel should approve the product-design proposal because it turns the AI Postdoc idea from a
rule-governed document generator into a buildable control loop for research work. A document
generator can imitate headings; this Workbench changes what actions are reachable. If the current
artifact fails, the system records the repair target and makes final prose unreachable until the
same artifact passes.

## Required Narrative Evidence Table

| claim | quoted narrative excerpt | cold-reader restatement | independently understandable without repo history? | verdict |
| --- | --- | --- | --- | --- |
| product | "The AI Postdoc Workbench is a local research-control tool for a PI or senior researcher supervising AI agents on long research and writing projects." | It is a tool that controls AI-assisted research work for a PI or senior researcher. | yes | PASS |
| user | "a PI or senior researcher supervising AI agents on long research and writing projects" | The primary user is a PI or senior researcher managing AI agents. | yes | PASS |
| pain | "an AI agent can produce excellent critique after it has already generated a weak thesis section, proposal, or product artifact" | The problem is late critique after bad output already exists. | yes | PASS |
| workflow | "it names the failed requirement, points to the same artifact that must be repaired, prevents advancement, and reruns the diagnostic" | The user repairs the weak artifact and the system checks it again before moving on. | yes | PASS |
| output/value | "turns the AI Postdoc idea from a rule-governed document generator into a buildable control loop for research work" | The value is a control loop that changes behavior, not more document rules. | yes | PASS |
| MVP/non-MVP | "The MVP is a local command-line/library Workbench for one active project" and "does not include a production web app, broad retrieval service..." | The MVP is local and bounded; production and broad automation are outside scope. | yes | PASS |
| approval rationale | "A panel should approve the product-design proposal because it turns the AI Postdoc idea... into a buildable control loop" | Approval is justified because the design targets a concrete, buildable failure mode. | yes | PASS |

## Diagnostic Checklist

| veto check | result |
| --- | --- |
| reviewer cannot state product after one page | PASS |
| narrative starts from BGS, governance history, object IDs, or trace lineage | PASS: it starts from user, product, pain, and MVP |
| user pain absent or vague | PASS |
| value proposition absent | PASS |
| MVP/non-MVP unclear | PASS |
| document-generator baseline not explained | PASS |
| evidence table absent, blank, or repo-history dependent | PASS |
| implementation readiness claimed | PASS: no |

## Same-Artifact Repair Log

```text
No repair required after local diagnostic. The narrative explains the product, user, pain, MVP,
first build path, value, and non-claims without requiring repo history.
```

## Final Verdict

```text
PASS
```

## Non-Claims

Narrative acceptance is not panel approval, implementation readiness, production readiness, or a
claim that the first build path already exists.
