# Junior PI Product Design Controller Plan Review Prompt

Date: 2026-05-27

Review target:

```text
junior_pi_product_design_controller_plan_review
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design governance only.
```

Do not review or certify BGS foundation control, BGS correctness, corrected-model status,
implementation readiness, production readiness, Phase 7 acceptance, monograph completion, or
unrelated governance lanes.

## Artifact To Review

```text
docs/plans/ai_postdoc_junior_pi_product_design_controller_plan_2026-05-27.md
```

## Baseline

The current accepted thesis proposal after PATH-A supplement has a product center and a
builder-facing first slice, but it remains proposal-level. The PI diagnosis is:

```text
good_auditor_not_junior_PI
compliance_production_not_product_artifact_generation
diagnostics_not_generative_enough
product_taste_function_missing
prose_written_before_product_artifacts
case_defects_not_transformed_into_buildable_product_requirements
mvp_execution_package_missing
```

## Review Question

Does the plan genuinely change future execution from better auditing/governance prose into
artifact-first junior-PI product design?

## Required Checks

Check whether the plan:

1. Contains a real objective-output contract, skeptical plan audit, and evidence contract.
2. Defines concrete progress as reviewed governance plus accepted product artifacts plus a product
   design document generated from those artifacts.
3. Blocks product design prose until product artifacts pass.
4. Requires a product taste/comparator rubric.
5. Requires product artifacts, not only rows:
   - product one-pager;
   - user/job-to-be-done brief;
   - surface/workflow pack;
   - schema/object example pack;
   - API/payload/failure-case pack;
   - EVAL fixture pack;
   - sprint/ticket/module/test pack;
   - product decision log/build-path comparison.
6. Requires artifact-local diagnostics and same-artifact repair before advancement.
7. Keeps any AGENTS.md patch narrow and project-policy justified.
8. Prevents thesis-builder edits or thesis regeneration in this phase.
9. Preserves explicit non-claims.

## Negative Controls

Return `BLOCK` if:

- the plan can still produce product prose before artifacts pass;
- the plan relies on review acceptance, row presence, file count, or prose quality as product
  quality;
- the plan lacks surfaces/workflows, schema examples, API failure cases, EVAL fixture inputs and
  expected outputs, sprint file/module/test map, or product decision log;
- the comparator/rubric is missing or advisory only;
- artifact diagnostics are narrative comments rather than pass/block gates;
- the plan patches AGENTS.md broadly beyond industrial product-design governance;
- it can still claim implementation readiness or code existence from product documents.

## Verdict Format

The first non-empty verdict line must be exactly:

```text
ACCEPT
```

or

```text
BLOCK
```

Then provide rationale, required repairs if blocked, acceptance scope if accepted, remaining
weaknesses, next mandatory frontier, and explicit non-claims.
