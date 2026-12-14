# V2 Phase 9: Post-Acceptance MVP Spec Extraction

Review target: `mvp_implementation_spec_builder_actionability_review`

## Objective

Convert accepted-review weaknesses into mandatory product-spec frontier work after a thesis-level
industrial proposal review returns ACCEPT with named weaknesses.

## Trigger

Run this phase when an accepted review names any weakness classified as:

```text
product-spec-blocking
implementation-spec-frontier
```

The 2026-05-25 accepted thesis-level review triggers this phase because it named:

- MVP needs interface schemas, persistence details, and worked UI/CLI flows;
- later chapters are less builder-facing than Chapter 1;
- case-study response is strongest in Chapter 1.

## Required Outputs

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_mvp_implementation_spec.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/later_chapter_product_architecture_tightening_map.md
```

## MVP Implementation Spec Contract

The MVP spec must include:

- scope and non-scope;
- first implementation slice;
- product surfaces;
- JSON-like schemas for `ObjectiveContract`, `DefectResponse`, `ReviewEvent`, `FrontierItem`,
  `SurfaceSpec`, and `MvpTicket`;
- state transitions;
- API/CLI signatures;
- Product Response Board CLI/UI flow from task start through frontier record;
- EVAL-01 through EVAL-07 fixtures with input, expected Workbench behavior, and doc-generator
  failure;
- persistence model;
- review/authority boundaries;
- implementation milestones;
- explicit non-claims.

## Later-Chapter Tightening Map Contract

The map must classify each later chapter or part by:

- current product role;
- weakness relative to Chapter 1;
- required product-architecture tightening;
- whether to rewrite now, sample-rewrite, or defer;
- exact target section/body delta.

## Veto Diagnostics

- no weakness classifier;
- no schemas for the required objects;
- schemas have fields but no state transitions;
- no first CLI/UI flow for Product Response Board;
- no EVAL-01 through EVAL-07 fixtures;
- no map for later-chapter product-architecture tightening;
- implementation readiness claimed;
- review accepts nouns rather than builder actionability.

## Advancement Condition

Proceed to thesis update only if the MVP spec passes
`mvp_implementation_spec_builder_actionability_review`.

## Diagnostic-Bound Continuation To Phase 10

If the MVP spec or subsequent thesis proposal review accepts but names any
`implementation-spec-frontier` weakness, advancement is nonterminal. The next mandatory phase is:

```text
docs/plans/ai_postdoc_industrial_design_v2_phase_10_diagnostic_bound_path_a_builder_supplement_2026-05-26.md
```

Phase 10 is required for the current state because
`thesis_level_product_proposal_after_mvp_spec_review` accepted the proposal while naming these
frontiers:

- no worked end-to-end defect row from intake through veto, repair, review routing, and frontier
  persistence;
- schemas lack invariant table, enum vocabulary, and error/result payload shapes;
- API/CLI flow lacks explicit failure cases;
- persistence lacks migration/versioning and record-linkage rules;
- PATH-A ticketing stops short of first-sprint file/module/test ownership.

These weaknesses may not be treated as optional polish. They must be executed through:

```text
unit contract -> execute one unit -> diagnostic -> same-unit repair -> rerun diagnostic
-> integrate only on PASS
```

Allowed diagnostic outcomes are exactly:

```text
PASS
BLOCK_WITH_SAME_UNIT_REPAIR
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

Any supplement unit without a recorded final `PASS` is a blocked state, not progress. A thesis
integration pass is forbidden until the Phase 10 supplement review accepts.

Non-claims: this phase creates a design specification only. It does not implement the Workbench,
certify implementation readiness, certify production readiness, or certify Phase 7.
