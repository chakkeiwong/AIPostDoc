# AI-PostDoc Industrial Design Master Program V6

Date: 2026-05-28

Status:

```text
supersedes v5 only for human-readable product proposal/PDF generation; preserves v5 worked trace as supporting evidence
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design only
```

Forbidden lanes:

- BGS foundation control;
- corrected-model claims;
- BGS correctness;
- implementation readiness;
- production readiness;
- unrelated governance lanes.

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Purpose

V5 made the AI Postdoc Workbench traceable and concrete, but it did not make panel comprehension an
explicit promotion criterion. V6 repairs that gap.

The v6 target is:

```text
a fresh critical panel reviewer, unfamiliar with the internal history, understands the AI Postdoc Workbench product proposal well enough to have at least a rubric-backed 75 percent estimated chance of approving it as a serious industrial product design proposal
```

## Core Rule

No thesis, PDF, proposal, product-design prose, appendix material, readiness report, or completion
report may claim proposal progress until the Panel Reviewer Comprehension Gate passes.

The gate is not a style review. It is a promotion gate. It can block a technically correct product
proposal if a fresh panel reviewer would not understand, value, or approve it.

Every v6 unit follows:

```text
unit contract -> create artifact -> diagnostic -> same-artifact repair -> rerun diagnostic
-> integrate only if no veto remains
```

Allowed unit diagnostic outcomes:

```text
PASS
BLOCK_WITH_SAME_ARTIFACT_REPAIR
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

Forbidden advancement cases:

- prose generation starts before all comprehension artifacts pass;
- a diagnostic is only commentary;
- review acceptance under v5 or another weaker target is treated as panel approval;
- an approval probability below 75 percent passes;
- internal trace IDs dominate the main reading path;
- implementation readiness, production readiness, PATH-A code existence, BGS correctness, or
  corrected-model status is claimed.

## Fresh Panel Reviewer Model

The simulated reviewer is deliberately low-context and critical:

- knows graduate-level research/software/product language;
- does not know the repo history, v2-v5 governance, BGS repair lineage, PATH-A shorthand,
  `TRACE-V5-001`, object IDs, defect IDs, or prior review targets;
- reads quickly and penalizes ambiguity, jargon, hidden assumptions, and unclear value;
- asks: "What is this product, who uses it, what pain does it solve, why approve this now, what is
  the MVP, what gets built first, and how do we know it is more than a rules-based document
  generator?"

The reviewer simulation fails if the proposal requires insider memory to answer those questions.

## Panel Reviewer Comprehension Gate

The gate package must exist before proposal/PDF prose:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/
```

Required artifacts:

```text
fresh_panel_reviewer_model.md
plain_language_product_narrative.md
two_minute_reviewer_explanation.md
reviewer_faq.md
vocabulary_translation_internal_term_demotion.md
low_context_product_walkthrough.md
product_value_approval_risk_rubric.md
panel_comprehension_test.md
approval_probability_estimate.md
proposal_generation_readiness_gate.md
```

Every artifact must include:

- unit contract;
- product content;
- diagnostic checklist with veto authority;
- same-artifact repair log, even if empty;
- final PASS/BLOCK verdict.

## Main-Path Vocabulary Rule

Internal terms are allowed only when they are introduced after a human translation.

Main-path prose must use human terms first:

| internal term | main-path human term |
| --- | --- |
| `ObjectiveContract` | task contract: what the researcher is trying to produce and how success is judged |
| `DefectResponse` | problem-to-product response row |
| `StepVerdict` | diagnostic result |
| `ReviewEvent` | recorded review decision |
| `FrontierItem` | saved next action |
| `TRACE-V5-001` | one worked example session |
| `PATH-A` | first build path |
| `EVAL-01` through `EVAL-07` | acceptance tests |

Raw IDs, event IDs, object versions, and trace chains may appear in evidence boxes, tables, or
supporting subsections, but they fail the gate if they dominate the opening, product value section,
MVP explanation, user walkthrough, or approval argument.

## Approval Probability Rubric

The approval probability estimate must be rubric-backed, not a casual opinion. It must score:

| dimension | required evidence | veto/floor |
| --- | --- | --- |
| product clarity | reviewer can state the product in two sentences | block if no |
| user and pain | reviewer can name the user and pain without repo context | block if no |
| value proposition | reviewer can explain why approval is worthwhile | block if no |
| MVP clarity | reviewer can name MVP and non-MVP | block if no |
| workflow clarity | reviewer can narrate one user workflow | block if no |
| build path | reviewer can name the first build path and first build slice | block if no |
| differentiation | reviewer can explain why this is not only a rules-based doc generator | block if no |
| evidence fit | v5 trace supports the proposal without becoming the main path | block if no |
| readability | jargon load is low enough for a fresh critical panel | score must be at least 4/5 |
| risk honesty | risks and non-claims are clear without deflating the proposal | score must be at least 4/5 |

Probability mapping:

```text
all blocking dimensions pass and average scored dimensions >= 4.2/5 -> estimated approval probability may be >= 75 percent
any blocking dimension fails -> estimated approval probability must be < 75 percent
average scored dimensions < 4.2/5 -> estimated approval probability must be < 75 percent
```

The estimate must name:

- assumed panel;
- evidence basis;
- approval drivers;
- rejection risks;
- sensitivity: what would reduce the estimate below 75 percent.

Deterministic probability function:

```text
dimension_score_average = mean(product clarity, user and pain, value proposition, MVP and non-MVP,
workflow clarity, build path, doc-generator differentiation, evidence fit, readability, risk
honesty)

estimated_approval_probability =
  min(90, max(0, 20 * dimension_score_average - 10))

approval_probability >= 75 percent is allowed only if:
  every blocking dimension is PASS;
  no dimension score is below 4;
  dimension_score_average >= 4.25;
  Phase 07 comprehension test is PASS;
  Phase 06 proposal-form sufficiency is PASS;
  Phase 08 persuasiveness integration is PASS.
```

Every dimension row must include proposal/PDF evidence, a skeptical objection, and a separate
rebuttal, regardless of score.

## Critical Comprehension Test

The panel comprehension test must contain answer keys for a fresh reviewer. A proposal cannot pass
unless the reviewer can answer, in plain language:

1. What is the AI Postdoc Workbench?
2. Who uses it?
3. What pain does it solve?
4. What is the MVP?
5. What is not in the MVP?
6. What does the user do first?
7. What happens after the system finds a weak step?
8. What is the first build path and why?
9. What gets built first?
10. How is this different from a rules-based document generator?
11. What evidence supports the product design?
12. What is not being claimed?

Any answer requiring private IDs, history of prior failed drafts, or repo-specific governance memory
is a comprehension failure.

Numeric pass threshold:

```text
12/12 required questions must have correct plain-language answers.
At least 10/12 answers must be answerable from the first half of the proposal/PDF.
0 answers may require raw trace IDs, object IDs, event IDs, or prior governance history.
If any of questions 1-5 or 8-10 fail, the whole comprehension test fails.
```

This threshold is independent of the approval probability estimate. A proposal can pass the
comprehension test but still fail the approval-probability rubric; it cannot pass the
approval-probability rubric if it fails the comprehension test.

End-to-end coherence gate:

The proposal must also pass a contiguous opening-slice test. A fresh reviewer must read one
contiguous opening span, with no cross-section hopping and no extra prompt beyond "read this and
explain the proposal," then summarize:

```text
problem -> user -> workflow -> MVP -> output -> payoff -> why approve now
```

The span must be quoted or page-bounded. If this reconstruction depends on scattered checklist
answers from distant sections, the comprehension gate fails.

Extractability-versus-persuasiveness rule:

Answer presence is not enough. The first half of the proposal must read as an integrated approval
case, not a dense FAQ or compliance checklist. If Phase 07 answers are technically extractable but
Phase 08/Phase 10 cannot show persuasive narrative integration across multiple sentences or
paragraphs, estimated approval probability must remain below 75 percent.

## V5 Trace Handling

The v5 worked trace remains valuable, but it is support evidence, not the front door.

V6 proposal/PDF generation must:

- open with plain product value and user pain;
- introduce the Workbench before object names;
- use the v5 worked session as proof that the workflow can be made concrete;
- demote raw trace ID chains to evidence sections;
- avoid asking the panel to decode event lineage before understanding the product.

Full-body internal vocabulary density rule:

Internal IDs, raw object names, governance phase labels, trace IDs, and repair-history references
may appear only in explicitly marked evidence/support sections. They are forbidden in panel-facing
proposal prose unless translated in place and used sparingly.

The future proposal/PDF must run a full-body scan:

```text
panel-facing body internal-token density <= 1 internal token per 500 words
0 raw trace/object/event IDs outside marked evidence/support sections
0 unexplained governance phase labels outside marked evidence/support sections
```

Failure of any density rule blocks proposal generation or final review.

## Proposal-Form Sufficiency Gate

Panel comprehension is necessary but not sufficient. The proposal must also have a recognizable
fundable proposal shape.

Required proposal contract:

| proposal field | required evidence |
| --- | --- |
| requested action | what the panel is being asked to approve |
| concrete deliverable | what artifact or decision will exist after the proposed work |
| bounded workplan | what will be done first and what is out of scope |
| evaluation basis | how the panel will know the work succeeded |
| scope rationale | why this scope is appropriate now |

Any missing proposal-contract field blocks approval-probability estimates at or above 75 percent,
even if the proposal is understandable.

## Final V5 Comparison Template

The final panel approval review must compare the new proposal/PDF against the v5 PDF and the
human-readability diagnosis using this fixed template:

| comparison item | required v6 evidence | v5 failure being repaired | verdict |
| --- | --- | --- | --- |
| opening comprehension | first two pages explain product/user/pain/MVP without raw IDs | fresh reader understood less than half | PASS/BLOCK |
| main-path vocabulary | human terms appear before internal names; raw IDs are support only | private vocabulary dominated reader path | PASS/BLOCK |
| product value | proposal states why approve this now | traceability optimized over approval | PASS/BLOCK |
| low-context workflow | reviewer can narrate user action -> system response -> repair -> review/frontier | trace correct but too internal | PASS/BLOCK |
| MVP/build path | first build path and first slice are clear without repo history | product felt specified more than lived | PASS/BLOCK |
| doc-generator distinction | proposal explains why this is not only rules for a document generator | governance named as product risk | PASS/BLOCK |
| approval probability | rubric-backed estimate >= 75 percent with sensitivities | approval probability was 25-35 percent | PASS/BLOCK |
| non-claims | no implementation readiness, production readiness, BGS correctness, corrected-model status, or PATH-A code existence claim | target-scope confusion risk | PASS/BLOCK |

Any BLOCK row blocks the final review.

## Phase Sequence

| phase | subplan | output |
| --- | --- | --- |
| 1 | `docs/plans/ai_postdoc_industrial_design_v6_phase_01_fresh_panel_reviewer_model_gate_2026-05-28.md` | fresh reviewer model |
| 2 | `docs/plans/ai_postdoc_industrial_design_v6_phase_02_plain_language_product_narrative_gate_2026-05-28.md` | one-page plain narrative |
| 3 | `docs/plans/ai_postdoc_industrial_design_v6_phase_03_two_minute_reviewer_explanation_gate_2026-05-28.md` | two-minute explanation |
| 4 | `docs/plans/ai_postdoc_industrial_design_v6_phase_04_vocabulary_translation_internal_term_demotion_gate_2026-05-28.md` | vocabulary translation and demotion |
| 5 | `docs/plans/ai_postdoc_industrial_design_v6_phase_05_low_context_product_walkthrough_gate_2026-05-28.md` | low-context walkthrough |
| 6 | `docs/plans/ai_postdoc_industrial_design_v6_phase_06_product_value_approval_risk_gate_2026-05-28.md` | value proposition and approval-risk rubric |
| 7 | `docs/plans/ai_postdoc_industrial_design_v6_phase_07_panel_comprehension_test_gate_2026-05-28.md` | comprehension test |
| 8 | `docs/plans/ai_postdoc_industrial_design_v6_phase_08_approval_probability_estimate_gate_2026-05-28.md` | approval probability estimate |
| 9 | `docs/plans/ai_postdoc_industrial_design_v6_phase_09_proposal_generation_gate_2026-05-28.md` | proposal/PDF generation authorization gate |
| 10 | `docs/plans/ai_postdoc_industrial_design_v6_phase_10_final_panel_approval_review_gate_2026-05-28.md` | final panel approval review gate |

## Review Targets

Plan review:

```text
panel_comprehension_governance_repair_plan_review
```

Governance review:

```text
v6_panel_comprehension_governance_review
```

Adversarial loophole review:

```text
v6_panel_comprehension_loophole_review
```

Future package review:

```text
v6_panel_comprehension_package_review
```

Future final proposal/PDF review:

```text
v6_panel_readable_product_proposal_review
```

## Review Evidence Surface Requirement

Every v6 review result that can authorize advancement must include a live-inspection evidence
section. A review that says the gate exists without showing inspected evidence is non-authoritative.

Required review evidence table:

| artifact | inspected section heading | line range or exact excerpt anchor | gate claim checked | verdict |
| --- | --- | --- | --- | --- |
| v6 master program | required | required | required | PASS/BLOCK |
| relevant v6 subplan | required | required | required | PASS/BLOCK |
| package artifact under review, when present | required | required | required | PASS/BLOCK |
| generated proposal/PDF text, when present | required | required | required | PASS/BLOCK |

Fail-closed rules:

- if any required artifact cannot be inspected, the review verdict is `BLOCK`;
- if any required line range, section heading, or exact excerpt anchor is missing, the review verdict
  is `BLOCK`;
- if a review relies only on artifact filenames, summaries, or prior acceptance, it is
  non-authoritative;
- if a Claude response reports tool-read or file-inspection failure, the review loop must patch the
  prompt, embed the relevant artifact text or digest, and rerun rather than accepting;
- for loophole review, any inability to inspect live governance is itself
  `BLOCKING_LOOPHOLES_FOUND`.

Substantive evidence rule:

```text
An excerpt anchor is not enough by itself.
Every review row that supports comprehension, approval probability, vocabulary demotion, value, or
v5 comparison must include a short quoted excerpt or exact proposal/PDF text fragment, a
plain-language reviewer interpretation, and a verdict explaining why the quoted text does or does
not satisfy the gate without background inference.
```

This rule prevents a review from passing by pointing at a section whose title sounds right while the
body remains unclear.

Adversarial live-evidence protocol:

Every advancement-authorizing v6 review must include at least one substantial skeptical panel
objection per relevant phase and a proposal-grounded answer. Absence of adverse objections is a
review failure, not a sign that the artifact is perfect. Objections must be capable of materially
weakening comprehension or approval if unanswered.

## Loophole Handling

If the loophole review finds a way to satisfy v6 governance while still producing a proposal that a
fresh critical panel would not understand or approve, classify each loophole:

```text
proposal-blocking
comprehension-blocking
approval-probability-blocking
polish-only
out-of-scope
```

Any `proposal-blocking`, `comprehension-blocking`, or `approval-probability-blocking` loophole must
patch the same governance artifact and rerun review.

## Next Frontier After Governance Convergence

If v6 plan review, governance review, and loophole review converge, the next executable frontier is:

```text
create_v6_panel_readable_product_proposal_and_pdf
```

That future frontier must first create the Panel Reviewer Comprehension Gate package and review it.
Only then may it edit `build_thesis_monograph.py` or generate a new proposal/PDF.

## Non-Claims

V6 governance acceptance does not claim:

- panel approval;
- Phase 7 acceptance;
- monograph completion;
- PATH-A code existence;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.
