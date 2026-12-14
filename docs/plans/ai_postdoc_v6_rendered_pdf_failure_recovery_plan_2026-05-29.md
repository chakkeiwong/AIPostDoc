# AI-PostDoc V6 Rendered-PDF Failure Recovery Plan

Date: 2026-05-29

Active lane:

```text
AI-PostDoc industrial design thesis/product-design only
```

Out of scope:

- BGS foundation control;
- BGS correctness;
- corrected-model claims;
- implementation readiness;
- production readiness;
- rewriting the proposal PDF before the recovery controls exist.

Controlling Decision Kernel record:

```text
docs/plans/ai_postdoc_v6_rendered_pdf_failure_recovery_decision_plan_2026-05-29.json
```

## Current Finding

The current v6 final acceptance must be treated as non-authoritative until repaired. The generated
PDF has 13 pages, but the panel-facing proposal substance is only Chapter 1, pages 1-3 of the body.
Chapter 2 is marked support evidence, but in the rendered PDF it is not human-readable for a fresh
skeptical panel: dense trace IDs, command/API/event/object chains, wrapped tables, and code-style
fragments dominate the reader experience.

The failure is not polish-only. It is:

```text
support_evidence_loophole_swallowed_panel_readability
rubric_compliance_substituted_for_rendered_document_judgment
technical_traceability_without_fresh_panel_comprehension
```

This plan addresses the seven recovery controls requested by the PI.

## Objective-Output Contract

Objective:

```text
rendered_pdf_supremacy_recovery_before_next_panel_proposal_acceptance
```

Concrete output that counts as progress:

- a dated recovery plan under `docs/plans`;
- a machine-valid Decision Kernel record;
- a phased execution plan to invalidate the current acceptance, register the bad PDF as a
  regression fixture, patch the support-evidence loophole, add a Rendered-PDF Supremacy Gate,
  replace the Claude review harness, ban relative-success acceptance, and repair the proposal
  architecture.

Intended reader:

```text
the PI and future Codex/Claude agents resuming this lane after the v6 failure
```

Prior state being improved:

```text
V6_PANEL_READABLE_PRODUCT_PROPOSAL_ACCEPTED_UNDER_PANEL_COMPREHENSION_TARGET
```

That verdict is now unsafe because it accepted a document that fails the rendered-PDF reading
experience required by the v6 master program.

Required delta:

Future acceptance must be impossible when the rendered PDF is thin, trace-dominant, unreadable,
accepted only relative to v5, or reviewed from package claims before a blind hostile panel read.

Fake-progress modes:

- another checklist without page-by-page rendered-PDF inspection;
- treating "support evidence" as a readability waiver;
- accepting a three-page proposal seed plus unreadable trace chapter;
- promoting 12/12 answerability to panel approval;
- promoting the internal 80 percent score before independent rendered-PDF review;
- treating "better than v5" as final acceptance;
- running Claude as a gate auditor rather than hostile panel reader.

Validation target:

```text
v6_rendered_pdf_failure_recovery_plan_review
```

## Skeptical Plan Audit

| risk | audit result | mitigation |
| --- | --- | --- |
| wrong baseline | PASS: baseline is the actual 13-page generated PDF, not the package claims |
| proxy metrics treated as promotion criteria | PASS with repair: 12/12 answers and 80 percent score become explanatory only until rendered-PDF gate passes |
| missing stop conditions | PASS: any unreadable/dominant support evidence blocks acceptance |
| unfair comparison | PASS with repair: final acceptance cannot be based on "better than v5" |
| hidden support-evidence waiver | PASS with repair: support evidence must remain human-readable, proportionate, and panel-relevant |
| stale context | PASS: uses post-failure diagnosis, not the prior ACCEPT label |
| environment mismatch | PASS: no long compute, BGS, implementation, or production lane |
| artifacts would not answer question | PASS: first execution artifact invalidates the non-authoritative verdict and registers the exact failure fixture |

Audit verdict:

```text
PASS_FOR_RECOVERY_PLAN_CREATION
```

## Evidence Contract

Question:

Can the v6 review path be repaired so no future agent can accept a panel proposal unless the
rendered PDF itself is readable, proportionate, independently approvable, and architecturally
substantive?

Baseline/comparator:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Baseline failure:

```text
13-page PDF; 3-page Chapter 1 proposal; Chapter 2 trace/support evidence not human-readable for a skeptical panel
```

Primary pass/fail criterion:

The recovery controls would reject the current v6 PDF and would block any future proposal with the
same pattern.

Veto diagnostics:

- current v6 acceptance not invalidated or explicitly marked non-authoritative;
- current bad PDF not registered as a regression fixture;
- support evidence label still waives readability, proportionality, or panel relevance;
- no rendered-PDF page accounting gate;
- Claude review sees package pass labels before a blind hostile read;
- final acceptance can still be based on "better than v5";
- repaired document architecture still places dense trace machinery in the panel reading path.

Explanatory-only diagnostics:

- total word count;
- number of review rounds;
- package artifact count;
- presence of non-claims;
- successful LaTeX compilation.

Non-claims:

This recovery plan does not claim actual panel approval, implementation readiness, production
readiness, first-build-path code existence, BGS correctness, corrected-model status, or monograph
completion.

## Seven Recovery Controls

### 1. Invalidate Current Acceptance

Create a non-authoritative verdict record:

```text
docs/AIpostdoc/reviews/v6_panel_comprehension_2026_05_28/v6_rendered_pdf_failure_invalidation_2026-05-29.md
```

Required content:

| row | required evidence |
| --- | --- |
| prior verdict | name `V6_PANEL_READABLE_PRODUCT_PROPOSAL_ACCEPTED_UNDER_PANEL_COMPREHENSION_TARGET` |
| reason non-authoritative | rendered PDF has 13 pages, Chapter 1 has 3 body pages, Chapter 2 is not human-readable |
| affected reviews | final v6 proposal/PDF review and any completion report relying on it |
| replacement frontier | `rendered_pdf_supremacy_recovery_before_next_panel_proposal_acceptance` |
| non-claims | no actual panel approval, no implementation readiness, no production readiness |

Pass condition:

```text
current v6 ACCEPT label cannot be cited as proposal acceptance without this failure record
```

### 2. Register Current Bad PDF As Regression Fixture

Create a regression fixture record:

```text
docs/AIpostdoc/regression_fixtures/v6_bad_pdf_panel_readability_fixture_2026-05-29.md
```

Fixture pattern:

```text
3-page readable proposal seed + dominant unreadable trace/support chapter = BLOCK
```

Every future AI-PostDoc industrial-design proposal/readiness/final review must include:

| fixture check | required verdict |
| --- | --- |
| current v6 PDF rejected for thin proposal substance | BLOCK current fixture |
| current v6 PDF rejected for non-human-readable support evidence | BLOCK current fixture |
| support-evidence label rejected as waiver | BLOCK current fixture |
| relative improvement over v5 rejected as sufficient acceptance | BLOCK current fixture |

If the current fixture could pass, the new review harness fails.

### 3. Patch The Support-Evidence Rule

Patch `AGENTS.md` and the v6 master program with the hard rule:

```text
Marking material as support evidence does not exempt it from human-readability,
proportionality, or panel relevance.
```

Required additions:

- unreadable support evidence is `proposal-blocking`, not `polish-only`;
- support evidence must begin with a reader-facing takeaway;
- dense trace, object, event, API, or command material belongs in an evidence archive unless the
  rendered excerpt is readable on the page;
- support evidence cannot dominate the substantive body of a panel proposal.

### 4. Create A Rendered-PDF Supremacy Gate

Create a reusable gate template:

```text
docs/AIpostdoc/templates/rendered_pdf_supremacy_gate_template.md
```

The gate reviews the compiled PDF before TeX excerpts, package evidence, or prior review labels.

Required rows:

| gate row | blocking condition |
| --- | --- |
| total PDF pages | missing page count blocks |
| frontmatter pages | missing page accounting blocks |
| panel proposal pages | fewer than a substantive proposal body blocks |
| support evidence pages | support evidence dominance blocks |
| proposal-substance percentage | thin proposal seed blocks |
| rendered table readability | unreadable wrapped tables block |
| code/ID visual burden | dense raw identifiers in reader path block |
| page-by-page human-readable verdict | any non-archive body page unreadable for panel blocks |
| whole-document approval answer | "no" blocks regardless of package scores |

Default hard vetoes:

```text
support_evidence_not_human_readable
support_evidence_dominates_panel_proposal
rendered_tables_unreadable
proposal_substance_too_thin
whole_document_not_independently_approvable
```

### 5. Replace Claude Review With Blind Hostile Review First

Create a new review prompt:

```text
docs/AIpostdoc/reviews/v6_panel_comprehension_2026_05_28/rendered_pdf_hostile_panel_review_prompt_2026-05-29.md
```

Review sequence:

1. Stage A: blind hostile rendered-PDF review.
2. Stage B: only if Stage A passes, inspect package claims, deterministic scores, and prior review
   records.
3. Stage C: compare against v5 only after independent acceptability passes.

Stage A must not show:

- prior ACCEPT labels;
- the internal 80 percent estimate;
- package PASS summaries;
- Claude review conclusions.

Stage A must require:

| required answer | block if |
| --- | --- |
| total pages and chapter page counts | missing |
| Chapter 1 substance assessment | too thin |
| Chapter 2 human-readability assessment | not readable |
| support evidence dominance assessment | dominant |
| would you approve after reading the whole PDF? | no |
| master-rule failure table | absent |

### 6. Ban Relative-Success Acceptance

Patch review rules:

```text
"Materially better than v5" is explanatory only. It cannot certify final panel proposal acceptance.
```

Final acceptance must first answer:

```text
Is this independently acceptable as a skeptical-panel product proposal, without repo history and
without comparison to v5?
```

Only after that answer is PASS may the review discuss improvement over v5.

Failure label:

```text
relative_success_substituted_for_independent_panel_acceptability
```

### 7. Repair The Document Architecture

Do not repair by polishing Chapter 2. Rebuild the panel proposal as a real product proposal.

Required architecture for the next candidate PDF:

| section | role |
| --- | --- |
| Decision ask | what the panel is asked to approve |
| Problem and user | PI/senior researcher pain, scenario, cost of failure |
| Product thesis | how the Workbench changes reachable actions |
| Alternatives | 2-3 product paths and why the local loop is first |
| Recommended MVP | exact local command-line/library slice |
| Component map | task contract, diagnostic engine, review router, frontier queue, event log |
| State/data model | human-readable object examples before raw schemas |
| Control loop | admit, diagnose, block, repair, review, persist, resume |
| First sprint | modules, tickets, tests, acceptance criteria |
| Evaluation plan | how the panel knows the MVP succeeds |
| Risks and mitigations | including bureaucracy, abstraction, review brittleness |
| Evidence summary | one-page human-readable summary of trace evidence |
| Evidence archive pointer | raw trace tables moved outside the panel reading path |

Chapter 2 in its current form should be cut, moved to an external evidence archive, or summarized
in one human-readable page. Dense command/API/event/object tables may return only if the rendered
PDF gate says they are readable and proportionate.

## Execution Sequence

| phase | action | artifact | pass condition |
| --- | --- | --- | --- |
| 0 | Validate this plan and Decision Kernel record | this plan plus JSON | validator PASS |
| 1 | Invalidate current acceptance | failure invalidation report | current ACCEPT marked non-authoritative |
| 2 | Register regression fixture | bad-PDF fixture record | fixture must be rejected by new reviews |
| 3 | Patch rules | `AGENTS.md` and v6 master program edits | support-evidence waiver closed |
| 4 | Add Rendered-PDF Supremacy Gate | reusable template and live gate for current PDF | current v6 PDF BLOCK |
| 5 | Add blind hostile review harness | new Claude prompt and review protocol | Stage A blocks current PDF |
| 6 | Ban relative-success acceptance | review rule patch | "better than v5" cannot pass final review |
| 7 | Repair document architecture | new proposal architecture plan | dense trace moved out of panel path |
| 8 | Only then regenerate proposal/PDF | future task | rendered-PDF gate and hostile review PASS |

## Review Prompt Requirements

The recovery-plan review must answer:

1. Does the plan address all seven requested controls?
2. Would these controls reject the current 13-page v6 PDF?
3. Does the plan prevent support evidence from acting as a readability waiver?
4. Does the plan make rendered-PDF judgment prior to package score judgment?
5. Does the plan prevent "better than v5" from becoming final acceptance?
6. Does the plan define a product-proposal architecture instead of trace-table polishing?

Any "no" answer blocks the plan.

## Stop Condition

Stop this planning unit only after:

- this plan exists under `docs/plans`;
- the companion Decision Kernel JSON validates;
- the plan explicitly maps all seven requested controls;
- the next executable frontier is preserved.

Next executable frontier:

```text
execute_v6_rendered_pdf_failure_recovery_controls
```

## Non-Claims

This plan does not claim:

- current v6 proposal acceptance;
- actual panel approval;
- implementation readiness;
- production readiness;
- first-build-path code existence;
- BGS correctness;
- corrected-model status;
- monograph completion.
