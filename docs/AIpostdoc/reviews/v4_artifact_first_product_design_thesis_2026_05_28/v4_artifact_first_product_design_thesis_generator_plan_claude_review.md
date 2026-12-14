# V4 Artifact-First Product Design Thesis Generator Plan Claude Review

Date: 2026-05-28

Target:

```text
v4_artifact_first_product_design_thesis_generator_plan_review
```

Verdict:

```text
ACCEPT
```

## Rationale

The plan genuinely changes generation behavior toward an artifact-first product-design thesis
generator rather than another audit shell. It turns the named weaknesses from the current accepted
PDF-spine review into gated artifacts and veto checks.

Accepted mechanisms:

- thesis prose is forbidden before package acceptance;
- the product taste rubric has veto authority;
- deletion/subordination authority is explicit;
- inherited chapters cannot be preserved by inertia;
- title and abstract must be recentered around the AI Postdoc Workbench;
- architecture diagram or text-equivalent is required;
- concrete end-to-end workflow walkthrough is required;
- concrete schema/API/test examples are required;
- page count, word count, and PDF existence are explanatory only;
- no-appendix policy is preserved;
- implementation-readiness claims are forbidden.

The plan creates two enforcement surfaces that make preservation-by-inertia much harder:

1. a chapter deletion/subordination matrix plus retention justification artifacts;
2. builder changes that must follow those accepted matrices before PDF regeneration.

## Acceptance Scope

This acceptance certifies only that:

```text
docs/plans/ai_postdoc_product_design_thesis_generator_v4_artifact_first_plan_2026-05-28.md
```

is a credible plan for shifting generation behavior toward an artifact-first product-design thesis
generator with real deletion/subordination authority over inherited chapters.

## Blocking Reasons

None.

## Named Weaknesses

- The plan says v4 supersedes v3 only for thesis/PDF generation while v3 remains valid for product
  package generation. That is workable, but it leaves a possible leakage path where v3 package
  habits still bias artifact creation unless governance review is strict about artifact content,
  not just filenames.
- The plan requires retention justification, but does not yet state an explicit default rule like
  "retain only if tied to a named product decision." Governance review should enforce that rule
  literally.
- The architecture-diagram allowance for a text-equivalent is sensible, but reviewers should watch
  for verbose prose that technically qualifies while still being hard for builders to use.
- "Materially better" needs a sharp reader-facing rubric downstream to avoid subjective escape
  hatches.

## Required Follow-Up

The v4 master program and subplans must add the default retention rule:

```text
retain only if tied to a named product decision, component, workflow, schema, API, test, or roadmap
item; otherwise cut, merge, or demote
```

## Follow-Up Repair Record

Status:

```text
REPAIRED_BEFORE_GOVERNANCE_REVIEW_RERUN
```

The required default retention rule was added to the live v4 governance artifacts:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v4_artifact_first_product_design_thesis_generator_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_03_chapter_deletion_subordination_matrix_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v4_phase_08_old_chapter_retention_justification_2026-05-28.md
```

The repaired rule is:

```text
Inherited thesis material is deleted by default. Retain, merge, or demote inherited chapters only
if the live matrix ties the material to a named product decision, component, workflow, schema, API,
test / EVAL fixture, roadmap item, or non-claim boundary needed by the product design.
```

Residual weakness:

```text
Package review must still enforce the rule on live artifacts; this repair only synchronizes the
plan-review record with the live governance text.
```

## Explicit Non-Claims

This review does not claim:

- final PDF success;
- actual deletion of inherited weak chapters;
- governance execution quality;
- package quality;
- builder correctness;
- implementation readiness;
- production readiness;
- PATH-A code existence;
- monograph completion;
- BGS correctness;
- corrected-model status.
