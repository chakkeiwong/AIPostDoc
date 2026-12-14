# Claude Code Review Prompt: V6 Panel Comprehension Loophole Review After Round-5 Patches

FIRST LINE MUST BE EXACTLY ONE OF:

```text
NO_BLOCKING_LOOPHOLES
```

or

```text
BLOCKING_LOOPHOLES_FOUND
```

No preamble. No progress note. No insight box.

Review target:

```text
v6_panel_comprehension_loophole_review_after_round5_patches
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design only
```

Do not review BGS foundation control, corrected-model claims, BGS correctness, implementation
readiness, production readiness, or unrelated governance lanes.

Artifacts under review:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v6_panel_comprehension_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_04_vocabulary_translation_internal_term_demotion_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_06_product_value_approval_risk_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_07_panel_comprehension_test_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_08_approval_probability_estimate_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v6_phase_10_final_panel_approval_review_gate_2026-05-28.md
```

Do not reopen the entire v6 design. Review only whether the round-5 blockers are closed by the
current live governance.

Previous round-5 blockers to verify closed:

1. approval probability could be hand-wavy or disconnected from rubric scores;
2. quote/checklist evidence could replace coherent fresh-reader comprehension;
3. readable text could still fail to be a real proposal because proposal mechanics were missing;
4. internal vocabulary could leak into later panel-facing sections;
5. live review evidence could be shallow or non-adversarial.

Required closure checks:

- deterministic approval-probability function exists and is binding;
- probability >=75 percent is impossible if any dimension is below 4, any blocking dimension fails,
  average score is below 4.25, Phase 06 proposal-form sufficiency fails, Phase 07 comprehension
  fails, or persuasiveness integration fails;
- every approval dimension requires cited proposal/PDF text, skeptical objection, and separate
  proposal-grounded rebuttal regardless of score;
- contiguous opening-slice coherence test exists and blocks scattered-answer comprehension;
- extractability-versus-persuasiveness rule exists and blocks FAQ/checklist-only proposals;
- proposal-form sufficiency gate exists and requires requested action, concrete deliverable,
  bounded workplan, evaluation basis, and scope rationale;
- full-body internal-token density scan exists and blocks internal IDs/governance labels outside
  marked support sections;
- final review requires side-by-side v5/v6 quoted comparison and material-understandability
  verdicts;
- review evidence must include substantial skeptical panel objections, not shallow self-audit;
- no proposal/PDF generation is allowed until this post-patch loophole review returns
  `NO_BLOCKING_LOOPHOLES`.

Classification rules:

If a blocker remains, first line must be:

```text
BLOCKING_LOOPHOLES_FOUND
```

Classify each finding as exactly one of:

```text
proposal-blocking
comprehension-blocking
approval-probability-blocking
review-infrastructure-blocking
polish-only
out-of-scope
```

For every blocking finding, include:

```text
classification:
artifact:
section:
exploit:
same-artifact patch:
```

If all round-5 blockers are closed and no new same-target blocking loophole remains, first line must
be:

```text
NO_BLOCKING_LOOPHOLES
```

Then state acceptance scope and non-claims.

Acceptance scope if accepted:

This accepts only that the v6 panel-comprehension governance has no known blocking loopholes under
the post-round-5-patch target. It authorizes preserving the next frontier
`create_v6_panel_readable_product_proposal_and_pdf`, but it does not itself create or approve a
proposal/PDF.

Non-claims:

This review does not certify panel approval, Phase 7 acceptance, monograph completion, PATH-A code
existence, implementation readiness, production readiness, BGS correctness, or corrected-model
status.
