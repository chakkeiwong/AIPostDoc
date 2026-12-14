# Product Design Package Builder Actionability Review Prompt

Date: 2026-05-27

Review target:

```text
product_design_package_builder_actionability_review
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design governance only.
```

Do not review or certify BGS foundation control, BGS correctness, corrected-model status,
implementation readiness, production readiness, Phase 7 acceptance, monograph completion, or
unrelated governance lanes.

## Artifacts To Review

Product package directory:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_design_package_2026_05_27/
```

Required artifacts:

```text
product_one_pager.md
user_job_to_be_done.md
surface_pack.md
schema_pack.md
api_pack.md
eval_fixture_pack.md
sprint_ticket_pack.md
product_decision_log.md
product_design_comparator_rubric.md
```

Governance basis:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v3_junior_pi_product_design_2026-05-27.md
docs/AIpostdoc/reviews/junior_pi_product_design_2026_05_27/junior_pi_product_design_governance_claude_review.md
```

## Review Question

Could a small engineering team estimate and start the first PATH-A sprint from this package without
mistaking it for implementation readiness?

## Required Comparator

Use:

```text
product_design_comparator_rubric.md
```

as an acceptance authority, not as an advisory checklist.

## Required Checks

Return `ACCEPT` only if:

1. All nine required artifacts exist.
2. Every artifact records artifact-local diagnostics and final `PASS`.
3. The package answers:
   - what the MVP is;
   - who uses it;
   - what surfaces/workflows exist;
   - what components exist;
   - what the data/state model is;
   - what APIs/MCP boundaries exist;
   - what failure cases exist;
   - what EVAL-01 through EVAL-07 inputs and expected outputs are;
   - what should be built first, in which files/modules, and why;
   - how a rule-governed doc generator fails.
4. The comparator rubric is applied to artifacts and package.
5. PATH-A is selected with a defensible reason over PATH-B and PATH-C.
6. The package is more than prose: it contains payloads, result/error shapes, state deltas, test
   file names, module paths, and non-MVP exclusions.
7. The package preserves non-readiness boundaries.

## Negative Controls

Return `BLOCK` if:

- any required artifact is missing;
- any required artifact lacks final local `PASS`;
- the package could be satisfied by row presence or prose coherence;
- surfaces are governance labels rather than workflows;
- schemas lack valid and invalid examples;
- APIs lack failing payloads and result/error shapes;
- EVAL fixtures lack inputs or expected behavior;
- sprint tickets lack module/file/test paths;
- PATH-A is selected without comparison;
- the comparator cannot veto;
- implementation readiness, PATH-A code existence, production readiness, Phase 7 acceptance, BGS
  correctness, or corrected-model status is claimed or implied.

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
