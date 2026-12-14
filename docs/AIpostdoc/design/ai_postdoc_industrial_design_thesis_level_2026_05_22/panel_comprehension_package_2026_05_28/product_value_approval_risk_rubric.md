# Product Value And Approval-Risk Rubric

## Unit Contract

Define why a critical panel should approve the proposal and what would make it reject the proposal.

## Product Value Proposition

The AI Postdoc Workbench is valuable because it changes the reachable behavior of an AI-assisted
research workflow. It blocks weak artifacts before they become polished output, forces repair of
the failed artifact, preserves review scope, and resumes the saved next action after interruption.

## User Pain And Value Chain

| user pain | product response | user-visible value |
| --- | --- | --- |
| Critique arrives after weak output already exists. | Blocking diagnostic result before prose or review can advance. | The user catches failure at the decision point. |
| Agents drift from product requirements into compliant prose. | Problem-to-product response row with required surface, component, API, ticket, and test fields. | Weaknesses become buildable requirements. |
| Review acceptance transfers to stronger claims. | Scoped review ledger with blocked claims. | Acceptance stays honest and usable. |
| Reboot loses the next safe action. | Saved frontier queue and append-only event log. | Work resumes from the same required unit. |

## Why This Is Not Merely A Document Generator

A document generator can produce headings, summaries, and checklists. The Workbench changes state
and permissions. A failed diagnostic makes review and final prose unavailable until the failed
artifact is repaired and rerun. The product therefore controls advancement, not just document
format.

## Why The MVP Is Worth Building First

The MVP isolates the core behavior with a small local loop. It does not need a production web app,
large retrieval system, or broad MCP orchestration to test whether task contracts, product response
rows, diagnostic blocking, scoped review, and frontier persistence can stop the known failure.

## Top Approval Drivers

1. Clear user: PI or senior researcher supervising AI agents.
2. Clear pain: late critique and polished fake progress.
3. Clear workflow: contract, row, diagnostic, repair, review, frontier.
4. Clear first build slice: local Workbench loop with two acceptance tests.
5. Clear evidence fit: v5 worked session supports the workflow without becoming the main path.

## Top Rejection Risks

| risk | mitigation or next evidence |
| --- | --- |
| Panel sees only governance prose. | Open with user pain and workflow; demote internal IDs to support evidence. |
| MVP seems too abstract. | Use module/function/test rows from the builder start packet as support. |
| Proposal overclaims implementation. | Preserve explicit non-claims and make first build path a proposal, not existing code. |
| Approval probability feels hand-wavy. | Use deterministic Phase 08 scoring with objections and rebuttals. |

## Required Value/Risk Evidence Table

| approval question | direct proposal/package quote | skeptical panel objection | answer or mitigation | verdict |
| --- | --- | --- | --- | --- |
| why this matters | "It blocks weak artifacts before they become polished output..." | Blocking may sound like process bureaucracy. | The same sentence ties blocking to a user-visible failure: weak artifacts becoming polished output. | PASS |
| why now | "The MVP isolates the core behavior with a small local loop." | Why not wait for a full platform? | The first local loop tests the core behavior without requiring production infrastructure. | PASS |
| why this Workbench/design | "contract, row, diagnostic, repair, review, frontier" | This could be a checklist. | The design gives state and permissions: failed diagnostics make advancement unavailable. | PASS |
| why feasible as MVP | "It does not need a production web app, large retrieval system, or broad MCP orchestration..." | The product may be too ambitious. | Scope is narrowed to one active project and local command-line/library behavior. | PASS |
| what risk remains | "Panel sees only governance prose" and "MVP seems too abstract." | The pitch may still feel internal. | V6 adds plain-language narrative, low-context walkthrough, vocabulary demotion, and v5 comparison. | PASS |

## Proposal-Form Sufficiency Table

| proposal field | direct proposal/package quote | skeptical panel objection | answer or mitigation | verdict |
| --- | --- | --- | --- | --- |
| requested action | "A panel should approve the product-design proposal..." | Approve what exactly? | Approval is for a product-design proposal and a first local build path, not production deployment. | PASS |
| concrete deliverable | "local command-line/library loop for one project" | Deliverable could be vague. | The MVP includes named objects: task contracts, product response rows, diagnostic results, review records, frontiers, event log. | PASS |
| bounded workplan | "The first slice builds task contracts, defect responses, blocking diagnostic verdicts, review records, saved frontiers..." | It may expand endlessly. | Non-MVP excludes production web app, broad retrieval, full orchestration, and automatic correction. | PASS |
| evaluation basis | "two acceptance tests: one test that blocks a missing product-response row, and one test that resumes the saved frontier" | Evaluation may be subjective. | Acceptance is behavior-based: block missing row and resume saved frontier. | PASS |
| scope rationale | "first build path is the local Workbench loop because it attacks the highest-value failure" | Why this slice first? | It targets the diagnosed failure with the smallest testable state loop. | PASS |

## Diagnostic Checklist

| veto check | result |
| --- | --- |
| why approve this unanswered | PASS |
| value stated as compliance rather than user outcome | PASS |
| MVP rationale absent | PASS |
| rejection risks missing or sanitized | PASS |
| doc-generator differentiation missing | PASS |
| rubric has no veto authority | PASS |
| value/risk evidence table absent or blank | PASS |
| proposal-form sufficiency table absent or BLOCK | PASS |

## Same-Artifact Repair Log

```text
No repair required after local diagnostic. The artifact states approval value, risks, mitigations,
doc-generator differentiation, proposal-form sufficiency, and non-claims.
```

## Final Verdict

```text
PASS
```

## Non-Claims

Approval-risk analysis is not actual panel approval.
