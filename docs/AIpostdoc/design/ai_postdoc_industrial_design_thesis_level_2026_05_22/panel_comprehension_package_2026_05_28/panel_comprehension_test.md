# Panel Comprehension Test

## Unit Contract

Create a test that checks whether a fresh critical panel reviewer can understand the product
proposal without repo history.

## Scoring Rules

The test passes only if:

- 12/12 required questions have correct plain-language answers;
- at least 10/12 answers are answerable from the first half of the proposal/package;
- 0 answers require raw trace IDs, object IDs, event IDs, or prior governance history;
- failure of any of Q01-Q05 or Q08-Q10 fails the whole test;
- no override, exception, alternate evidence path, or sympathetic-reader waiver is allowed.

Allowed evidence sources for this package-stage test:

- `plain_language_product_narrative.md`;
- `two_minute_reviewer_explanation.md`;
- `reviewer_faq.md`;
- `low_context_product_walkthrough.md`;
- `product_value_approval_risk_rubric.md`.

Forbidden answer dependencies:

- prior drafts;
- internal review history;
- raw trace IDs, object IDs, event IDs, or object-version chains;
- repo-specific governance memory.

## Immutable Q01-Q12 Table

| qid | question | critical | answer source required from proposal/package | must be answerable from first half | raw-ID/history dependency allowed | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| Q01 | What is the AI Postdoc Workbench? | yes | `plain_language_product_narrative.md`, first paragraph | yes | no | PASS |
| Q02 | Who uses it? | yes | `plain_language_product_narrative.md`, first paragraph | yes | no | PASS |
| Q03 | What pain does it solve? | yes | `plain_language_product_narrative.md`, second paragraph | yes | no | PASS |
| Q04 | What is the MVP? | yes | `plain_language_product_narrative.md`, third paragraph | yes | no | PASS |
| Q05 | What is not in the MVP? | yes | `plain_language_product_narrative.md`, third paragraph | yes | no | PASS |
| Q06 | What does the user do first? | no | `low_context_product_walkthrough.md`, Walkthrough step 1 | yes | no | PASS |
| Q07 | What happens after the system finds a weak step? | no | `low_context_product_walkthrough.md`, Walkthrough steps 5-7 | yes | no | PASS |
| Q08 | What is the first build path? | yes | `plain_language_product_narrative.md`, fourth paragraph | yes | no | PASS |
| Q09 | Why is that build path first? | yes | `plain_language_product_narrative.md`, fourth paragraph | yes | no | PASS |
| Q10 | What gets built first? | yes | `plain_language_product_narrative.md`, fourth paragraph | yes | no | PASS |
| Q11 | How is this different from a rules-based document generator? | no | `plain_language_product_narrative.md`, fifth paragraph | no | no | PASS |
| Q12 | What is not being claimed? | no | `two_minute_reviewer_explanation.md`, final sentence; `plain_language_product_narrative.md`, third paragraph | no | no | PASS |

## Expanded Answer Evidence

| qid | quoted source excerpt | one-sentence cold-reader answer | independent-support reason |
| --- | --- | --- | --- |
| Q01 | "The AI Postdoc Workbench is a local research-control tool..." | It is a local tool that controls AI-assisted research work. | The quote defines the product directly. |
| Q02 | "for a PI or senior researcher supervising AI agents" | The user is a PI or senior researcher supervising AI agents. | The quote names the target user. |
| Q03 | "excellent critique after it has already generated a weak thesis section, proposal, or product artifact" | It solves late critique after weak output already exists. | The quote states the pain in plain language. |
| Q04 | "The MVP is a local command-line/library Workbench for one active project." | The MVP is a local command-line/library Workbench for one project. | The quote states the MVP boundary. |
| Q05 | "does not include a production web app, broad retrieval service... or any claim that the first build path already exists" | Production web app, broad retrieval, orchestration, automatic correction, BGS correction, deployment hardening, and existing-code claims are outside the MVP. | The quote lists exclusions. |
| Q06 | "The researcher starts a Workbench task by naming the lane, active artifact, intended reader..." | The user first starts a task and declares the work boundaries. | The quote gives the first user action. |
| Q07 | "the result is blocked same-artifact repair... review is unavailable, and final prose is unavailable" | A weak step blocks advancement and forces repair of the same artifact. | The quote states both block and repair target. |
| Q08 | "The first build path is the local Workbench loop" | The first build path is the local Workbench loop. | The quote names the path plainly. |
| Q09 | "because it attacks the highest-value failure: agents advancing when a required product artifact is missing" | It comes first because it targets the core known failure. | The quote gives the rationale. |
| Q10 | "task contracts, defect responses, blocking diagnostic verdicts, review records, saved frontiers, and two acceptance tests" | The first slice builds contracts, response rows, diagnostics, review records, frontier persistence, and tests. | The quote lists first build contents. |
| Q11 | "A document generator can imitate headings; this Workbench changes what actions are reachable." | Unlike a document generator, it controls whether work can advance. | The quote contrasts headings with action control. |
| Q12 | "It is not claiming production deployment, existing PATH-A code, BGS correctness, or implementation readiness." | It does not claim deployment, existing code, BGS correctness, or readiness. | The quote states non-claims directly. |

## Contiguous Opening-Slice Coherence Test

| field | required value |
| --- | --- |
| quoted/page-bounded contiguous opening span | `plain_language_product_narrative.md`, "Panel-Readable Narrative", paragraphs 1-5 |
| cold-reader summary of problem -> user -> workflow -> MVP -> output -> payoff -> why approve now | The user is a PI supervising AI agents. The problem is that agents can produce good critique after weak output already exists. The Workbench starts from a task contract, checks the next artifact, blocks weak work, forces same-artifact repair, and resumes the saved frontier. The MVP is a local command-line/library loop for one project. Its output is visible control state, diagnostics, review scope, and saved next action. The payoff is preventing polished fake progress, and approval is justified because the first build path is a narrow local loop that tests the core behavior. |
| no cross-section hopping | PASS |
| no raw-ID/history dependency | PASS |
| integrated narrative, not FAQ/checklist only | PASS |

## Simulated Fresh-Reviewer Result

```text
12/12 correct plain-language answers.
10/12 answerable from the first half.
0 answers require raw IDs or prior governance history.
Critical questions Q01-Q05 and Q08-Q10 all PASS.
```

## Diagnostic Checklist

| veto check | result |
| --- | --- |
| questions test traceability instead of product comprehension | PASS |
| answer key uses private vocabulary | PASS: no |
| pass threshold absent or weak | PASS |
| immutable Q01-Q12 table absent or blank | PASS |
| any row lacks quoted excerpt, answer, or support reason | PASS |
| quoted excerpt does not independently support answer | PASS |
| override or sympathetic waiver allowed | PASS: no |
| contiguous opening-slice test absent or fails | PASS |
| product extractable but not coherent | PASS |
| simulated reviewer too sympathetic | PASS |
| less than 75 percent approval block absent | PASS: Phase 08 owns probability floor |

## Same-Artifact Repair Log

```text
No repair required after local diagnostic. The test has 12/12 answer rows, exact evidence, no raw-ID
dependencies, and a contiguous opening-slice coherence check.
```

## Final Verdict

```text
PASS
```

## Non-Claims

Passing the simulated test does not certify actual panel approval.
