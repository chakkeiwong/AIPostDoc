# AI-PostDoc Industrial Design Post-Acceptance Weakness Controller And MVP Spec Plan

Date: 2026-05-25

Active lane: AI-PostDoc industrial design thesis writing/governance only.

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Decision Kernel: post_acceptance_weakness_controller_and_mvp_spec_extraction

### Objective-Output Contract

Concrete output that counts as progress:

- patched v2 master program and Phase 8 subplan that make ACCEPT-with-weaknesses nonterminal when
  product-spec or implementation-spec frontier work remains;
- a Phase 9 subplan for post-acceptance MVP implementation-spec extraction;
- a reviewed builder-facing MVP implementation spec;
- a later-chapter product-architecture tightening map;
- if MVP spec review accepts, a regenerated thesis that includes the MVP spec and sample
  product-architecture tightening without restoring an appendix or claiming implementation
  readiness.

Intended reader:

- the PI checking that accepted reviews with named weaknesses continue to drive useful work;
- a small engineering team needing schemas, flows, and tests for PATH-A;
- future agents that must not treat ACCEPT as terminal when safe product-spec frontier remains.

Prior artifact/state being improved:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
docs/plans/ai_postdoc_industrial_design_v2_phase_08_full_thesis_level_product_review_2026-05-25.md
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/thesis_level_industrial_project_proposal_claude_review.md
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/closed_loop_execution_completion_report.md
```

Current failure labels:

```text
post_acceptance_success_stop_loophole
accepted_but_named_weaknesses_not_converted_to_frontier
mvp_implementation_spec_missing
later_chapters_less_builder_facing_than_chapter_1
diagnostics_after_accept_not_controlling_next_execution
```

Required new capability:

The program must classify named weaknesses in accepted reviews and convert any
`product-spec-blocking` or `implementation-spec-frontier` item into mandatory closed-loop work
unless the user explicitly pauses.

Fake-progress modes:

- patching governance language without changing stop behavior;
- classifying all weaknesses as optional polish;
- producing schemas without example CLI/UI flows or EVAL fixtures;
- producing an implementation spec while implying implementation readiness;
- rewriting many chapters before the MVP spec exists and is reviewed;
- reintroducing appendix/archive mass.

Anti-success modes:

- an ACCEPT review can still terminate despite named product-spec frontier;
- Phase 9 produces noun lists rather than schemas, state transitions, commands, and tests;
- the thesis adds an implementation-spec chapter but no builder-facing detail;
- later-chapter tightening map exists but does not drive any thesis delta.

Quality standard:

The governance patch passes only if ACCEPT-with-weaknesses creates a mandatory frontier. The MVP
spec passes only if a small engineering team can start implementing PATH-A at first-slice level
without mistaking the artifact for implementation readiness.

Validation/review target:

```text
post_acceptance_weakness_controller_governance_review
mvp_implementation_spec_builder_actionability_review
thesis_level_product_proposal_after_mvp_spec_review
```

Stop condition:

Do not stop after governance patching if review accepts and safe product-spec work remains. Valid
stops are review block with preserved frontier, permission/safety blocker, explicit user pause,
objective conflict, or completion of governance patch, MVP spec, tightening map, thesis update,
diagnostics, and final review.

Selected action:

Patch v2 governance, review the patch, create MVP implementation spec and tightening map, review
the spec, then update the thesis only after MVP spec review accepts.

Why this is the right lane:

The current defect is not scientific or production readiness. It is a product-design governance
failure: accepted reviews can still name builder-facing weaknesses without forcing the next
execution unit.

## Skeptical Plan Audit

| Risk | Verdict | Control |
| --- | --- | --- |
| Wrong lane | Pass | Scope is AI-PostDoc industrial design only. |
| ACCEPT treated as terminal | Vetoed | Add weakness classifier and mandatory frontier rule. |
| All weaknesses called polish | Vetoed | Classification taxonomy and current weakness classification required. |
| Governance shell only | Vetoed | Phase 9 must create schemas, CLI/UI flow, EVAL fixtures, and map. |
| Schemas without flows/tests | Vetoed | MVP spec review rejects missing flows/tests. |
| Implementation readiness overclaim | Vetoed | Spec is design-only and non-claims are mandatory. |
| Broad thesis rewrite before spec | Vetoed | Thesis update waits for MVP spec review acceptance. |
| Appendix/archive mass returns | Vetoed | Appendix remains removed; archive details stay external. |
| Review target too weak | Vetoed | Reviews ask builder-actionability, not noun coverage. |
| Unrelated dirty files | Watch | Edit only named governance, active artifact, and review files. |

Audit verdict: proceed.

## Evidence Contract

Question:

Can the v2 program be repaired so accepted reviews with named weaknesses force the next product
frontier, and can the current frontier produce a builder-facing MVP implementation spec?

Baseline/comparator:

- baseline: accepted thesis-level proposal and named weaknesses;
- comparator: repaired governance plus MVP spec with schemas, CLI/UI flow, EVAL fixtures, and
  later-chapter tightening map.

Primary pass/fail criterion:

The repaired governance forces ACCEPT-with-weaknesses into classified next frontier, and the
current frontier produces an MVP spec good enough for builder-actionability review.

Veto diagnostics:

- no weakness classifier;
- no mandatory frontier after ACCEPT-with-weaknesses;
- no schemas for ObjectiveContract, DefectResponse, ReviewEvent, FrontierItem;
- no first CLI/UI flow for Product Response Board;
- no EVAL-01 through EVAL-07 fixtures;
- no map for later-chapter product-architecture tightening;
- implementation readiness claimed;
- review accepts nouns rather than builder actionability.

Explanatory diagnostics only:

- file count;
- page count;
- word count;
- review count.

Non-claims:

- no Phase 7 acceptance;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness.

Preserving artifacts:

```text
docs/plans/ai_postdoc_industrial_design_post_acceptance_weakness_controller_and_mvp_spec_plan_2026-05-25.md
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_25/
```

## Execution Plan

1. Patch v2 master program and Phase 8 with a Post-Acceptance Weakness Controller.
2. Create Phase 9 subplan.
3. Review the governance patch.
4. Create MVP implementation spec and later-chapter tightening map.
5. Review MVP spec.
6. If accepted, update thesis builder, regenerate TeX/PDF, run local diagnostics, and review final thesis.
