# Common-Sense Rendered-Artifact Persona Prompt: Educated Outsider

You are a fresh reviewer persona:

```text
educated_outsider
```

You receive only PDF-derived text from a rendered artifact. Do not use repo history, source TeX,
prior reviews, package summaries, acceptance labels, governance claims, approval probabilities, or
outside context. If you need any of those to understand the artifact, the artifact fails.

PDF-derived text limitation note: the artifact is a 4-page rendered PDF, but this review input is
text extracted from the PDF. You may comment on page count and apparent structure, but detailed
layout, typography, table readability, and page-proportion claims are limited.

Review target:

```text
common_sense_rendered_artifact_review::educated_outsider
```

Accepted scope, if any:

```text
common-sense understanding of the rendered artifact only
```

Start with exactly one:

```text
VERDICT: PASS
```

or

```text
VERDICT: BLOCK
```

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

## Non-Claims

Your review does not certify product acceptance, thesis progress, implementation readiness,
production readiness, product capability, BGS correctness, or monograph completion.

## PDF-Derived Artifact Text

```text
AI Postdoc Workbench
A Prologue-Led Product Body

AI-PostDoc master-program retry artifact

May 31, 2026

Abstract

The AI Postdoc Workbench is a local research-control tool for a PI or senior researcher
supervising AI agents on long scientific and writing projects. Its job is to keep the real objective
visible, block weak artifacts before they become polished deliverables, force same-artifact repair,
route reviews under the right authority, and remember the next safe step after interruption.
The decision requested here is narrow: should the first build be a repository-local Workbench
loop for task contracts, blocking diagnostics, same-artifact repair, scoped review, and saved-
next-step resume behavior? This document argues yes. It does not claim that such a system is
implemented, production-ready, product-accepted, thesis-complete, or scientifically correct on
any BGS model.

1 Why This Product Exists

The Workbench began as a common failure pattern. An agent can produce many careful-looking
plans, reviews, ledgers, and PDFs while losing the reader-facing reason the artifact exists. The
process can become safer and more documented, yet still polish the wrong object.
The key lesson is simple: agents optimize the targets that are made reachable. If the next reachable
action is "write more prose," the agent may write more prose even when the missing object is a
build decision. If the next reachable action is "route review," the agent may ask for review even
when the artifact cannot yet tell a fresh reader what it is for. The Workbench changes that action
space.
The product thesis is therefore:

Objective memory should be executable. The system should remember what the artifact
was supposed to do, and it should make invalid next actions unavailable until the missing
requirement is repaired.

2 The User And The Job

The primary user is a PI, senior researcher, or research-engineering lead supervising coding agents
across multi-day or multi-week research work. The user is not trying to get a prettier checklist.
They are trying to prevent a familiar failure: a project accumulates evidence of activity while the
main objective, reader, decision, and blocked claims drift out of view.
The job is to keep five questions alive:

1. What is the real objective of the current artifact?
2. Who is the reader or user?
3. What decision must the artifact help that person make?
4. What claims are forbidden at this stage?
5. What is the exact next safe action after a block, review, or interruption?

The Workbench is useful only if those questions change behavior. A notebook that records them
but still lets the agent advance to review, final prose, or acceptance would be a diary, not a control
surface.

3 The First Workflow

The first workflow is deliberately small. It happens inside one active repository and one active task.

1. The user admits a task by stating the objective, reader, decision, required artifact, and forbidden
   claims.
2. The Workbench records that contract as the active objective.
3. The agent proposes or edits the current artifact.
4. A diagnostic checks the artifact against the contract.
5. If the artifact is weak, the Workbench blocks advancement and points back to the same artifact.
6. After repair, the diagnostic is rerun.
7. Only a passing artifact can be routed to the scoped review target.
8. The Workbench records the next safe step so a later session resumes from the real frontier.

A typical block is not dramatic. It might say: the section is polished, but it does not name the first
component to build or the first test to run. The next action is not final review. The next action is
repair this same section until a builder can act.
This is the practical meaning of "changes which actions are reachable." The Workbench does not
merely advise the agent to be careful. It prevents a blocked state from pretending to be a passed
state.

4 First Local Build Path

The recommended first build is not a web application, IDE panel, or broad orchestration service.
The first build is a repository-local command-line/library loop for one active project.
The first slice should build and test these components:

- an Objective Contract object with task, reader, decision, artifact, forbidden claims, and
  current frontier;
- a Defect Response object that records what is missing from the current artifact and which
  same artifact must be repaired;
- a Step Verdict diagnostic that can return PASS or BLOCK, with advancement allowed only
  on PASS;
- a Review Router that sends only passed artifacts to a scoped review target;
- a Frontier Store that records and resumes the next safe action after interruption.

The first test should be equally small. Give the Workbench a product-design section that sounds
careful but omits the first build action. The expected behavior is a blocking verdict with a same-
artifact repair target. A rule-governed document generator can write a cautious paragraph. The
Workbench must instead refuse to advance until the missing build action is present.

5 Why This Is Not A Document Generator

A document generator produces text that resembles the requested artifact. The Workbench controls
which artifact states are allowed to move forward.

Question: What does it optimize?
Document generator: plausible prose
Workbench: contract satisfaction

Question: What happens when a key field is missing?
Document generator: often writes around it
Workbench: blocks advancement

Question: What does review mean?
Document generator: generic critique or approval
Workbench: scoped authority over a passed artifact

Question: What happens after interruption?
Document generator: context is reconstructed from memory
Workbench: saved next step is resumed

Question: What proves usefulness?
Document generator: polished output
Workbench: blocked bad transition plus repaired artifact

This distinction is why non-claims matter but cannot carry the product. Saying "we do not claim
implementation readiness" prevents overreach. It does not by itself tell a builder what to build. The
positive claim is the control loop: objective contract, diagnostic block, same-artifact repair, scoped
review, and saved-next-step resume.

6 Evidence Without Reader Pollution

The project already has product-design packages, trace packages, review prompts, and failure
fixtures. Those materials are useful witnesses, but they are not the front door. They should enter
the main body only when they change a product decision.
For this first body, the relevant evidence is compact:

- the Checkbox Opera lesson showed that a clear narrative can explain the product better than a
  governance-heavy proposal;
- product-design packages showed the need for concrete surfaces, schemas, APIs, fixtures, and
  first-sprint tickets;
- worked trace packages showed the important transition: a weak artifact is blocked, the same
  artifact is repaired, review is scoped, and the next step is saved;
- common-sense review gates showed that a document is not reader-facing if it needs repo history
  to make sense.

The detailed trace IDs, event chains, API payloads, and review transcripts belong in sidecars or
technical appendices. A reader should meet them after they understand the product, not before.

7 Risks And Vetoes

This proposal should be rejected or repaired if any of these are true:

- a fresh reader cannot say what the Workbench is in plain language;
- a builder cannot identify the first component and first test;
- the main body requires repo history, prior reviews, or internal labels to understand;
- support evidence again becomes the reader's burden;
- non-claims replace the positive product architecture;
- review acceptance is used as a substitute for implementation or product evidence.

The Workbench is still a design proposal in this artifact. It is not implemented here. The first
build path is a recommended local slice, not a claim that the slice exists as working code. Product
capability would require later implementation and benchmark evidence, including a genuine unseen
paper or project test under the same controller discipline.
```
