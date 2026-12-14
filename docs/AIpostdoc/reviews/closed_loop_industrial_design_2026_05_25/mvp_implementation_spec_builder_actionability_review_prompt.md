# MVP Implementation Spec Builder-Actionability Review Prompt

Review target:

```text
mvp_implementation_spec_builder_actionability_review
```

Active lane: AI-PostDoc industrial design thesis writing only.

Review artifacts:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_mvp_implementation_spec.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/later_chapter_product_architecture_tightening_map.md
```

Controlling subplan:

```text
docs/plans/ai_postdoc_industrial_design_v2_phase_09_post_acceptance_mvp_spec_extraction_2026-05-25.md
```

Question:

Is the MVP implementation spec concrete enough for a small engineering team to start implementing
PATH-A without mistaking it for implementation readiness?

Required verdict format:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: BLOCK
```

Reject if any veto holds:

- no schemas for ObjectiveContract, DefectResponse, ReviewEvent, FrontierItem, SurfaceSpec,
  MvpTicket;
- schemas have no transitions;
- no Product Response Board CLI/UI flow;
- no API/CLI signatures;
- no EVAL-01 through EVAL-07 fixtures;
- no persistence model;
- no later-chapter product-architecture tightening map;
- implementation readiness is claimed;
- review can pass nouns rather than builder actionability.

Required sections:

1. verdict;
2. builder-actionability assessment;
3. required-object/schema coverage table;
4. CLI/UI flow verdict;
5. EVAL fixture verdict;
6. tightening map verdict;
7. acceptance scope and non-claims.

Non-claims:

- no Phase 7 acceptance;
- no monograph completion;
- no BGS correctness;
- no corrected-model status;
- no implementation readiness;
- no production readiness.
