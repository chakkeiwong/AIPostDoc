# AI-PostDoc V6 Panel Comprehension Governance Repair Plan

Date: 2026-05-28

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

## Step 0 Decision Kernel / Objective Contract

Objective:

```text
v6_panel_comprehension_before_product_proposal_or_pdf_generation
```

Concrete output that counts as progress:

- a reviewed governance repair plan that makes fresh-panel comprehension and approval probability
  an explicit pre-prose gate;
- a reviewed v6 master program and subplans that supersede v5 only for human-readable
  proposal/PDF generation;
- a separate adversarial loophole review loop that tries to satisfy the governance while still
  producing a proposal that a fresh critical panel would not understand or approve;
- a preserved next frontier named `create_v6_panel_readable_product_proposal_and_pdf`, not a hidden
  thesis rewrite.

Intended reader:

```text
fresh critical panel reviewer, not repo insider
```

This reader has no obligation to know the AI-PostDoc repair history, v2-v5 governance lineage,
trace IDs, internal defect IDs, BGS history, or prior review targets.

Prior artifact/state being improved:

```text
V5_WORKED_PRODUCT_TRACE_THESIS_PDF_ACCEPTED_FOR_READER_FACING_PRODUCT_DESIGN_TARGET
```

The v5 PDF is accepted under a narrow worked-product-trace target, but the PI/user diagnosis is
that a fresh human reader understands less than half of it and that the estimated panel approval
probability is only about 25-35 percent.

Required new capability:

Future agents must generate product proposal/PDF prose only after a Panel Reviewer Comprehension
Gate passes. The gate must force plain-language explanation, product value, vocabulary translation,
low-context walkthrough, panel comprehension testing, and a rubric-backed approval-probability
estimate of at least 75 percent.

Fake-progress modes:

- treating "reader-facing" or "traceable" as equivalent to "fresh reviewer can understand";
- polishing v5 prose without lowering private vocabulary load;
- preserving long internal IDs on the main reading path;
- writing a correct product trace that still requires repo history;
- using Claude acceptance under a narrow target as a proxy for panel approval;
- creating more governance files without creating a hard pre-prose comprehension gate;
- generating thesis/PDF/proposal prose before comprehension artifacts pass;
- making a 75 percent approval estimate as an unsupported opinion;
- treating page count, word count, PDF existence, or review count as product-proposal quality.

Anti-success modes:

- the proposal is technically correct but a panel reviewer cannot retell the product in plain
  language;
- a reviewer cannot answer why this product should be approved instead of deferred;
- a reviewer sees a documentation/governance system rather than a product with user pain, workflow,
  value, MVP, build path, and evaluation;
- a sympathetic simulated reviewer masks the fact that a critical panel would reject the proposal;
- internal terms re-enter the main path as untranslated nouns;
- the v5 worked trace remains the main reader experience instead of supporting evidence.

Quality standard:

The governance must fail closed unless a fresh critical panel reviewer can understand the AI
Postdoc Workbench well enough to have a rubric-backed estimated approval probability of at least
75 percent as a serious industrial product design proposal. The proposal may remain pre-implementation,
but it must be comprehensible, persuasive, concrete about the MVP, and honest about non-claims.

Validation/review targets:

```text
panel_comprehension_governance_repair_plan_review
v6_panel_comprehension_governance_review
v6_panel_comprehension_loophole_review
```

Stop condition:

Stop only when:

- the plan review accepts, the v6 governance review accepts, and the adversarial loophole loop finds
  no proposal-blocking, comprehension-blocking, or approval-probability-blocking loopholes within
  the declared review budget; or
- max 5 rounds are reached for the active review loop, with unresolved blockers recorded and the
  same-unit frontier preserved; or
- a permission, safety, or review-infrastructure blocker leaves no independent safe same-unit work.

Selected action:

Create and review the v6 plan, execute it by creating the v6 master program and ten subplans, run a
governance review loop, then run an adversarial loophole review loop. Do not rewrite the thesis or
edit `build_thesis_monograph.py` in this task. If governance converges, preserve the next executable
frontier:

```text
create_v6_panel_readable_product_proposal_and_pdf
```

Why this is the right lane:

The requested work is a product-design governance repair for the AI Postdoc Workbench proposal. It
does not require BGS correctness, corrected-model claims, PATH-A code, implementation readiness, or
production readiness.

## Candidate Actions And Branch Scores

| branch | action | contract satisfaction | risk | decision |
| --- | --- | --- | --- | --- |
| A | Polish v5 PDF wording directly | low | bypasses the missing governance gate and can repeat private-vocabulary failure | prune |
| B | Rewrite the thesis immediately from intuition | low | prose begins before comprehension artifacts pass | prune |
| C | Add a v6 Panel Reviewer Comprehension Gate and review it adversarially before any proposal rewrite | high | governance work must still be tested for loopholes | select |
| D | Treat v5 Claude acceptance as sufficient and move to implementation planning | wrong target | confuses traceability with panel approval and crosses lanes | prune |

Selected branch:

```text
C: v6 panel-comprehension governance repair -> review -> loophole review -> preserve proposal/PDF frontier
```

## Skeptical Plan Audit

| risk | audit result | action |
| --- | --- | --- |
| wrong lane | PASS: outputs are plans, governance, review prompts/results, and reset state for the industrial design product proposal lane | continue |
| confusing reader-facing with human-readable | PASS: v6 distinguishes v5 reader-facing traceability from panel comprehension and approval | continue |
| optimizing for traceability rather than approval | PASS: approval probability and product value are explicit gates | continue |
| keeping internal IDs on the main reading path | PASS: vocabulary demotion and low-context walkthrough gates must demote raw ID chains to support evidence | continue |
| assuming reviewer knows repo history | PASS: intended reader is a fresh critical panel reviewer with no repo history | continue |
| using Claude acceptance as panel approval | PASS: reviews are internal validation only and may not claim panel approval | continue |
| generating more prose before comprehension artifacts pass | PASS: proposal/PDF generation is a later frontier after gate acceptance | continue |
| treating 75 percent approval probability as casual opinion | PASS: approval probability must be rubric-backed, with risk factors and rejection triggers | continue |
| no adversarial loophole review | PASS: Part C requires a separate loophole loop with blocking classifications | continue |
| no convergence loop | PASS: each review loop runs until ACCEPT/no blockers or max 5 rounds | continue |
| appendix restored | PASS: v6 preserves v4/v5 no-appendix policy | continue |
| implementation readiness claimed | PASS: non-claims are hard vetoes | continue |
| accidental edits to unrelated dirty files | PASS: this task edits only v6 plan/governance/review/reset artifacts | continue |
| artifacts would not answer the question | PASS: the required gates directly target comprehension, persuasion, approval risk, and jargon demotion | continue |

Audit verdict:

```text
PASS
```

Execution may begin after plan review acceptance.

## Evidence Contract

Engineering/product question:

Can the governance be repaired so future agents cannot advance from a technically correct but
human-unreadable product trace to a proposal/PDF without first proving panel comprehension and a
rubric-backed approval probability of at least 75 percent?

Baseline/comparator:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Baseline verdict:

```text
V5_WORKED_PRODUCT_TRACE_THESIS_PDF_ACCEPTED_FOR_READER_FACING_PRODUCT_DESIGN_TARGET
```

Baseline diagnosis:

```text
reader_facing_not_equal_panel_comprehensible
fresh_human_reader_understands_less_than_half
product_trace_correct_but_too_internal
review_target_optimized_for_traceability_not_panel_approval
private_vocabulary_and_ids_dominate_reader_path
panel_approval_probability_estimated_25_to_35_percent
human_readability_not_explicit_promotion_criterion
```

Primary pass/fail criterion:

The repaired governance forces Panel Reviewer Comprehension artifacts before proposal/PDF prose and
would have blocked the v5 PDF as insufficiently human-readable for a fresh critical panel reviewer.

Veto diagnostics:

- no Panel Reviewer Comprehension Gate;
- no fresh-reviewer simulation;
- no plain-language product narrative;
- no vocabulary translation/internal-term demotion;
- no 2-minute reviewer explanation;
- no reviewer FAQ;
- no low-context product walkthrough;
- no product value proposition;
- no approval-probability rubric;
- no panel comprehension test;
- no critical-panel loophole review;
- internal trace IDs dominate the main reading path;
- estimated approval probability below 75 percent;
- thesis/proposal prose begins before comprehension gate acceptance;
- implementation readiness claimed.

Explanatory diagnostics only:

- page count;
- word count;
- file count;
- review count.

What will not be concluded even if the run passes:

- panel approval;
- Phase 7 acceptance;
- monograph completion;
- PATH-A code existence;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.

Artifact paths preserving result:

```text
docs/plans/ai_postdoc_v6_panel_comprehension_governance_repair_plan_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_master_program_v6_panel_comprehension_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_01_fresh_panel_reviewer_model_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_02_plain_language_product_narrative_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_03_two_minute_reviewer_explanation_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_04_vocabulary_translation_internal_term_demotion_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_05_low_context_product_walkthrough_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_06_product_value_approval_risk_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_07_panel_comprehension_test_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_08_approval_probability_estimate_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_09_proposal_generation_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_10_final_panel_approval_review_gate_2026-05-28.md
docs/AIpostdoc/reviews/v6_panel_comprehension_2026_05_28/
```

## Required V6 Governance Shape

The v6 master program must supersede v5 only for human-readable proposal/PDF generation. V5 remains
valid as supporting evidence for worked traceability, but it cannot be the main reading path for a
panel proposal.

The required Panel Reviewer Comprehension Gate contains:

1. plain-language product one-page narrative;
2. 2-minute reviewer explanation;
3. reviewer FAQ;
4. vocabulary translation table from internal terms to human terms;
5. low-context product walkthrough without raw ID chains;
6. product value proposition;
7. approval-risk rubric;
8. panel comprehension test;
9. critical-reviewer approval probability estimate;
10. explicit rejection of proposals that are correct but not understandable.

Each unit must follow:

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

## Plan Execution Steps

### Part A: Plan Review

Create a Claude Code review prompt under:

```text
docs/AIpostdoc/reviews/v6_panel_comprehension_2026_05_28/panel_comprehension_governance_repair_plan_review_prompt.md
```

Review target:

```text
panel_comprehension_governance_repair_plan_review
```

The review asks whether this plan genuinely changes the generation target from technically correct
product trace to fresh-panel comprehension and approval. If it blocks, patch this plan and rerun.
Continue until ACCEPT or max 5 rounds.

### Part B: Governance Creation And Review

After plan acceptance, create:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v6_panel_comprehension_2026-05-28.md
```

and ten subplans:

```text
docs/plans/ai_postdoc_industrial_design_v6_phase_01_fresh_panel_reviewer_model_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_02_plain_language_product_narrative_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_03_two_minute_reviewer_explanation_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_04_vocabulary_translation_internal_term_demotion_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_05_low_context_product_walkthrough_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_06_product_value_approval_risk_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_07_panel_comprehension_test_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_08_approval_probability_estimate_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_09_proposal_generation_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_10_final_panel_approval_review_gate_2026-05-28.md
```

Create a Claude Code governance review prompt:

```text
docs/AIpostdoc/reviews/v6_panel_comprehension_2026_05_28/v6_panel_comprehension_governance_review_prompt.md
```

Review target:

```text
v6_panel_comprehension_governance_review
```

If it blocks, patch the same governance artifact and rerun. Continue until ACCEPT or max 5 rounds.

### Part C: Adversarial Loophole Review

After governance acceptance, run a separate critical loophole review:

```text
v6_panel_comprehension_loophole_review
```

The reviewer must try to find ways an agent could satisfy v6 governance while still producing a
proposal that a fresh critical panel would not understand or approve. It must attack hidden jargon,
overcompression, trace IDs on the main path, missing pain, missing value, unclear MVP, unclear
workflow, unclear build path, no persuasive approval argument, hand-wavy probability estimates, weak
review targets, and overly sympathetic reviewer simulation.

Blocking classifications:

```text
proposal-blocking
comprehension-blocking
approval-probability-blocking
```

Nonblocking classifications:

```text
polish-only
out-of-scope
```

Any blocking loophole patches the same governance artifact and reruns the loophole review. Loop
until no blocking loopholes remain or max 5 loophole-review rounds are reached.

### Part D: Frontier Preservation

If and only if the v6 governance and loophole review accept, preserve:

```text
create_v6_panel_readable_product_proposal_and_pdf
```

No thesis/PDF/proposal rewrite is authorized by this plan. Future proposal generation must first
create and pass the v6 Panel Reviewer Comprehension artifacts.

## Non-Claims

This plan and its execution do not claim:

- panel approval;
- Phase 7 acceptance;
- monograph completion;
- PATH-A code existence;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.
