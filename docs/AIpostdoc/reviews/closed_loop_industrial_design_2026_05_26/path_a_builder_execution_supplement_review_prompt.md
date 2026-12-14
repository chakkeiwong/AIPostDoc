# PATH-A Builder Execution Supplement Review Prompt

Date: 2026-05-26

Review target:

```text
path_a_builder_execution_supplement_review
```

Active lane:

```text
AI-PostDoc industrial design thesis writing/governance only.
```

Do not review or certify BGS foundation control, corrected-model status, implementation readiness,
production readiness, or unrelated governance lanes.

## Artifact To Review

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/path_a_builder_execution_supplement.md
```

## Baseline

The accepted 2026-05-25 thesis proposal repair left these `implementation-spec-frontier`
weaknesses:

- no worked end-to-end defect row from intake through veto, repair, review routing, and frontier
  persistence;
- no invariant table / enum vocabulary / error-result payload shapes;
- no API failure cases;
- persistence lacks migration/versioning and record-linkage rules;
- no first-sprint file/module/test ownership.

The Phase 10 governance requires the supplement to contain six units, each with final recorded
`PASS`, before thesis integration.

## Review Question

Could a small engineering team start PATH-A implementation planning from this supplement without
mistaking it for implementation readiness?

## Required Checks

Please check whether the supplement:

1. Contains all six Phase 10 units and each unit records final `PASS`.
2. Includes a worked golden-path defect example with exact `ObjectiveContract`, incomplete
   `DefectResponse`, diagnostic `BLOCK`, same-row repair, diagnostic `PASS`, `ReviewEvent`,
   `FrontierItem`, and saved artifact paths.
3. Defines invariants, status enums, allowed transitions, and forbidden transitions for
   `ObjectiveContract`, `DefectResponse`, `ReviewEvent`, `FrontierItem`, `SurfaceSpec`, and
   `MvpTicket`.
4. Provides passing and failing payload/result examples for `admit_task`, `add_defect`,
   `evaluate_step`, `repair_defect`, `route_review`, and `record_frontier`.
5. Defines JSON file layout, IDs, version fields, append-only event log, cross-object linkage,
   migration/versioning rules, and resume behavior.
6. Gives first-sprint module/file/test decomposition, including EVAL-01 through EVAL-07, owner
   components, acceptance criteria, and non-MVP exclusions.
7. Defines thesis integration instructions but forbids builder edits until supplement acceptance.
8. Preserves explicit non-claims, especially no implementation readiness.

## Negative Controls

Return `BLOCK` if:

- any unit lacks final `PASS`;
- any unit has pending diagnostics or same-unit repair not completed;
- the golden path lacks a negative/block/repair/pass sequence;
- schemas lack invariants or forbidden transitions;
- APIs lack failing payloads and explicit error/result shapes;
- persistence lacks versioning/linkage/resume behavior;
- first sprint lacks module/test ownership;
- thesis integration is allowed before supplement acceptance;
- implementation readiness is claimed or implied;
- the supplement is still mostly narrative commentary rather than builder execution material.

## Verdict Format

The first non-empty verdict line must be exactly:

```text
ACCEPT
```

or

```text
BLOCK
```

Then provide rationale, required repairs if blocked, remaining weaknesses if accepted, acceptance
scope, next mandatory frontier, and explicit non-claims.

