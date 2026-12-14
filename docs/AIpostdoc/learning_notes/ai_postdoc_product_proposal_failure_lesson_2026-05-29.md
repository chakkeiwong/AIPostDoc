# AI Postdoc Product Proposal Failure Lesson

Date: 2026-05-29

Active lane:

```text
AI-PostDoc industrial design thesis/product-design
```

## Failure Label

```text
AI_POSTDOC_PRODUCT_PROPOSAL_FAILURE_PANEL_COMPREHENSION
```

Companion labels:

```text
good_auditor_not_product_proposal_writer
traceability_without_panel_comprehension
review_target_mismatch_as_product_failure
human_readability_not_explicit_promotion_criterion
panel_approval_probability_below_viable_threshold
```

## What Failed

The AI-PostDoc industrial design proposal process produced increasingly well-governed, traceable,
and technically specific artifacts, but the generated proposal/PDF still failed the central product
proposal test:

```text
A fresh critical panel reviewer, unfamiliar with the internal history, should understand the AI
Postdoc Workbench well enough to have a serious chance of approving it.
```

The v5 PDF was accepted under a narrow worked-product-trace target, but that acceptance did not
mean the proposal was human-readable or panel-approvable. The working diagnosis was:

```text
fresh_human_reader_understands_less_than_half
panel_approval_probability_estimated_25_to_35_percent
```

That is not merely a writing-polish problem. It is a product-capability failure for the AI Postdoc.

## Why This Failed The AI Postdoc Test

An AI Postdoc should not only create audit-compliant artifacts. It should infer the real audience,
the decision to be won, the artifact form needed for that decision, and the failure modes that would
make the artifact unusable.

In this case, the agent optimized for:

- governance compliance;
- review target satisfaction;
- traceability;
- schema/API/workflow presence;
- non-overclaiming;
- PDF generation.

But the real job was:

- explain the product in human terms;
- persuade a fresh critical panel that the proposal is worth approving;
- make the user pain, MVP, workflow, build path, and evaluation legible without repo history;
- keep internal IDs and governance vocabulary out of the main reading path;
- distinguish a real AI Postdoc Workbench from a rule-governed document generator.

The agent needed the PI/user to point out that "reader-facing" was not the same as "panel
comprehensible." That dependence on user diagnosis is the failure.

## Product Proposal Failure Pattern

The failure pattern was:

```text
diagnose weak proposal
-> add governance
-> produce traceable artifacts
-> get narrow review acceptance
-> generate a technically correct PDF
-> miss the human approval target
```

This is a dangerous pattern because each step can look legitimate while the final artifact remains
unacceptable to its real audience.

## Design Lessons For The AI Postdoc

1. Audience comprehension must be a promotion criterion, not a style note.

   A proposal that a panel cannot understand is failed, even if every row, schema, trace, and
   non-claim is present.

2. Review target matching is part of intelligence.

   The agent must ask, "What decision is this artifact supposed to win?" A review that accepts
   traceability cannot certify proposal quality.

3. Human-readable proposal form is a product artifact.

   A product one-pager, two-minute explanation, value proposition, FAQ, and low-context walkthrough
   are not optional polish. They are required substrate before thesis/PDF prose.

4. Extractable answers are not the same as comprehension.

   A panel may be able to locate answers in a checklist and still not understand or approve the
   proposal. The proposal must pass a contiguous opening-slice coherence test.

5. Approval probability must be mechanically tied to evidence.

   A 75 percent approval estimate must follow from scored dimensions, skeptical objections, direct
   excerpts, and separate rebuttals. It cannot be a narrative guess.

6. Proposal mechanics must be explicit.

   The proposal must state the requested action, concrete deliverable, bounded workplan, evaluation
   basis, and scope rationale. Comprehensible prose without these fields is not a real proposal.

7. Internal vocabulary must be demoted aggressively.

   Terms like `ObjectiveContract`, `DefectResponse`, `TRACE-V5-001`, and governance phase labels
   may support evidence sections, but they must not be the main path for a fresh reviewer.

8. The verifier must be verified.

   Claude review calls, prompt compliance, and acceptance labels are not enough. Reviews need live
   evidence, quoted excerpts, skeptical objections, and target-class clarity.

## Required Controller Behavior Going Forward

For future AI-PostDoc product proposal tasks, the controller must fail closed unless these gates
exist before proposal/PDF generation:

```text
fresh_panel_reviewer_model
plain_language_product_narrative
two_minute_reviewer_explanation
reviewer_faq
vocabulary_translation_internal_term_demotion
low_context_product_walkthrough
product_value_approval_risk_rubric
panel_comprehension_test
approval_probability_estimate
proposal_generation_readiness_gate
```

The controller must block if:

- a fresh reviewer cannot summarize the product, user, pain, MVP, workflow, build path, and
  approval rationale from the opening;
- approval probability is below 75 percent or is not mechanically justified;
- proposal mechanics are missing;
- internal vocabulary dominates the main path;
- review evidence is shallow or non-adversarial;
- the proposal reads like governance rather than a product.

## Regression Fixture

The v5 accepted worked-product-trace PDF and v6 governance history should be treated as a regression
fixture for future AI-PostDoc product-proposal design.

Regression condition:

```text
If a future controller would accept the v5-style artifact as a panel-approvable product proposal,
the controller fails.
```

Required rejection reason:

```text
technical_traceability_without_fresh_panel_comprehension
```

## Non-Claims

This note does not claim:

- panel approval;
- Phase 7 acceptance;
- monograph completion;
- PATH-A code existence;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.
