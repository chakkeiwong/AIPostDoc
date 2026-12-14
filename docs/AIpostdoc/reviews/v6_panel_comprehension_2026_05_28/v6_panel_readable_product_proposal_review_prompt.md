# V6 Panel-Readable Product Proposal Review Prompt

Date: 2026-05-29

Review target:

```text
v6_panel_readable_product_proposal_review
```

Return exactly one first-line verdict:

```text
ACCEPT
BLOCK
INVALID_REVIEW_NO_LIVE_EVIDENCE
```

Do not return a progress note. If evidence is insufficient, return
`INVALID_REVIEW_NO_LIVE_EVIDENCE`.

## Artifacts Under Review

Generated proposal/PDF:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Generation report:

```text
docs/AIpostdoc/reviews/v6_panel_comprehension_2026_05_28/v6_panel_readable_product_proposal_generation_completion_report.md
```

Required package/review basis:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/panel_comprehension_test.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/approval_probability_estimate.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/proposal_generation_readiness_gate.md
docs/AIpostdoc/reviews/v6_panel_comprehension_2026_05_28/v6_panel_comprehension_package_claude_review.md
```

V5 comparator:

```text
docs/AIpostdoc/reviews/v5_worked_product_trace_2026_05_28/v5_worked_product_trace_thesis_pdf_claude_review.md
docs/AIpostdoc/learning_notes/ai_postdoc_product_proposal_failure_lesson_2026-05-29.md
```

## Embedded Live Evidence

### Generated PDF Facts

```text
pdfinfo: 13 pages
detex word count: 1,726 words
latexmk: PASS
appendix scan: PASS, no \appendix or Reader-Utility Appendix
```

Known build warnings:

```text
Underfull/overfull hbox warnings remain in the support-evidence chapter around long trace IDs and
code-like strings.
```

### V6 Opening Evidence

Generated TeX line anchors:

```text
lines 27-32: The proposal introduces the Workbench as a local research-control tool for a PI or
senior researcher, states the pain, and describes admission, checking, blocking, repair, scoped
review, and resume.

lines 34-39: The requested approval is narrow; MVP is a local command-line/library loop; production
web UI, broad retrieval, orchestration, automatic correction, deployment hardening, and
implementation-readiness claims are outside scope.

lines 41-45: The body opens with product, user, pain, workflow, MVP, first build path, value,
risks, and non-claims; worked example appears only afterward as support evidence; no actual panel
approval, code-existence, implementation readiness, production readiness, BGS correctness, or
corrected-model status is claimed.

lines 68-76: The first body chapter states the product in two sentences and says the approval
request is not deployed software, production readiness, corrected models, or actual panel
acceptance.

lines 80-97: User/pain/workflow explain the PI user, late critique after weak artifacts, blocked
diagnostic, same-artifact repair, scoped review, saved next action, and resume after outage.

lines 101-119: MVP and first build path are local and bounded; the first slice is task contracts,
problem-to-product rows, diagnostics, review records, frontiers, and two acceptance tests.

lines 123-130: The doc-generator distinction is explicit: a rules-based generator can imitate
headings and non-claims, but the Workbench changes reachable actions.

lines 141-145: Approval probability is the package's deterministic 80 percent estimate, allowed
only after package gates pass.

lines 155-158: Non-claims are explicit.
```

First body chapter text scan:

```text
no raw trace/object/event IDs or v6-denylist internal labels in lines 64-160
779 detex words in first body chapter
```

### Support Evidence Handling

Generated TeX line anchors:

```text
lines 162-177: Chapter 2 is titled "Support Evidence: A Worked Workbench Session"; it says the
trace is selective support evidence, not the proposal's front door; it repeats non-claims.

lines 185-198: the support chapter includes the v5 command transcript table.

lines 206-228: support evidence shows before/after repair and forbidden transition.

lines 301-310: support evidence shows EVAL-01 and EVAL-07 as acceptance fixtures, not executed
tests.

lines 337-340: support chapter repeats that it does not claim PATH-A code existence, EVAL
execution, implementation readiness, production readiness, BGS correctness, corrected-model status,
Phase 7 acceptance, or monograph completion.
```

### Phase 07/08/09 Basis

Phase 07 package result:

```text
12/12 correct plain-language answers.
10/12 answerable from the first half.
0 answers require raw IDs or prior governance history.
Critical questions Q01-Q05 and Q08-Q10 all PASS.
```

Phase 08 package result:

```text
dimension_score_average = 4.5
estimated_approval_probability = 80 percent
every blocking dimension PASS
no score below 4
Phase 06 proposal-form sufficiency PASS
Phase 07 comprehension test PASS
persuasiveness integration PASS
```

Phase 09/package review result:

```text
v6 panel-comprehension package accepted as a pre-proposal generation gate; next step may create the
panel-readable proposal/PDF only under Phase 09 and Phase 10, with no implementation-readiness or
actual-panel-approval claim.
```

### V5/V6 Comparison Evidence

V5 review accepted only under:

```text
v5_worked_product_trace_thesis_pdf_review
```

V5 opening diagnosis:

```text
The v5 abstract remained product-first but immediately said the body adds TRACE-V5-001, command
output, visible state, blocked actions, before/after object versions, API failure payloads,
persisted event rows, EVAL fixture results, and the first builder function/test.
```

Failure lesson:

```text
fresh_human_reader_understands_less_than_half
panel_approval_probability_estimated_25_to_35_percent
technical_traceability_without_fresh_panel_comprehension
```

V6 repaired opening:

```text
The v6 title, abstract, reader contract, and first body chapter explain product, user, pain,
workflow, MVP, first build path, value, risks, and non-claims before trace IDs. The support trace
appears only in Chapter 2.
```

## Required V5 Comparison Template

Fill this table in the review result:

| comparison item | v5 quote or diagnosis | v6 quote | why v6 is materially more understandable/approvable | verdict |
| --- | --- | --- | --- | --- |
| opening comprehension | required | required | required | PASS/BLOCK |
| main-path vocabulary | required | required | required | PASS/BLOCK |
| product value | required | required | required | PASS/BLOCK |
| low-context workflow | required | required | required | PASS/BLOCK |
| MVP/build path | required | required | required | PASS/BLOCK |
| doc-generator distinction | required | required | required | PASS/BLOCK |
| approval probability | required | required | required | PASS/BLOCK |
| non-claims | required | required | required | PASS/BLOCK |

## Required Review Evidence Table

Fill this table in the review result:

| artifact | inspected section heading | line range or exact excerpt anchor | gate claim checked | verdict |
| --- | --- | --- | --- | --- |
| v6 master program/package basis | Phase 07/08/09 embedded evidence | required | required | PASS/BLOCK |
| Phase 07 comprehension test | embedded Phase 07 result | required | required | PASS/BLOCK |
| Phase 08 approval probability estimate | embedded Phase 08 result | required | required | PASS/BLOCK |
| proposal/PDF under review | generated TeX/PDF embedded evidence | required | required | PASS/BLOCK |
| v5 comparator evidence | embedded v5 diagnosis and review scope | required | required | PASS/BLOCK |

## Required Adversarial Objection Table

Fill this table in the review result:

| phase/artifact | skeptical panel objection | approval/comprehension risk if unanswered | proposal-grounded answer | verdict |
| --- | --- | --- | --- | --- |
| plain-language narrative | required | required | required | PASS/BLOCK |
| two-minute explanation/opening | required | required | required | PASS/BLOCK |
| vocabulary demotion | required | required | required | PASS/BLOCK |
| walkthrough | required | required | required | PASS/BLOCK |
| value/risk/proposal form | required | required | required | PASS/BLOCK |
| comprehension test | required | required | required | PASS/BLOCK |
| approval probability | required | required | required | PASS/BLOCK |
| support evidence typography | required | required | required | PASS/BLOCK |

## Blocking Rules

Return `BLOCK` if:

- approval probability is below 75 percent;
- Phase 06 proposal-form sufficiency is absent or failing;
- Phase 07 contiguous opening-slice coherence is absent or failing;
- Phase 08 deterministic probability calculation is absent or overridden;
- the proposal opening requires raw trace IDs or repo history;
- the proposal reads as extractable answers but not an integrated approval case;
- the support chapter's internal vocabulary dominates the proposal's main path;
- any v5 comparison row is BLOCK;
- actual panel approval is claimed;
- implementation readiness, production readiness, PATH-A code existence, BGS correctness, or
  corrected-model status is claimed.

If `ACCEPT`, state this scope:

```text
v6_panel_readable_product_proposal_review accepted: the regenerated PDF is materially more
understandable and approvable than v5 under the v6 panel-comprehension target, with an internal
rubric-backed 80 percent approval estimate and no implementation-readiness or actual-panel-approval
claim.
```

If `BLOCK`, classify each blocker as:

```text
proposal-blocking
comprehension-blocking
approval-probability-blocking
polish-only
out-of-scope
```
