# AI-PostDoc Industrial Design Master Program V3: Junior PI Product Design

Date: 2026-05-27

Status:

```text
supersedes v2 for artifact-first product design document generation
```

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Purpose

V2 made the industrial-design thesis a better product proposal, but the PI diagnosis remains:

```text
good_auditor_not_junior_PI
compliance_production_not_product_artifact_generation
diagnostics_not_generative_enough
product_taste_function_missing
prose_written_before_product_artifacts
case_defects_not_transformed_into_buildable_product_requirements
mvp_execution_package_missing
```

V3 changes the generation mechanism. It makes product artifacts the gating object and makes prose a
downstream derivative.

## Core Control Law

No product design prose may be written until all required product artifacts exist, pass
artifact-local diagnostics, pass the cross-artifact comparator/rubric, and receive package review
acceptance.

Every phase follows:

```text
unit contract -> create artifact -> diagnostic -> same-artifact repair -> rerun diagnostic
-> integrate only if no veto remains
```

Allowed diagnostic outcomes:

```text
PASS
BLOCK_WITH_SAME_ARTIFACT_REPAIR
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

Forbidden advancement states:

```text
prose_before_product_artifacts
artifact_exists_without_final_PASS
rubric_exists_without_veto_authority
package_review_accepts_file_presence
design_document_generated_from_unaccepted_artifacts
implementation_readiness_claimed_from_design_docs
```

## Required Artifact Package

Create and review:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_design_package_2026_05_27/
```

Required files:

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

Each file must contain:

- unit contract;
- product content;
- binary artifact-local diagnostics;
- same-artifact repair log if any diagnostic blocked;
- final verdict `PASS` or `BLOCK`;
- explicit non-claims.

## Comparator Authority

The comparator rubric is not an appendix, checklist, or prose guide. It is an acceptance authority.
It must define dimensions, minimum pass thresholds, negative controls, and veto rules. It must be
applied to:

1. each product package artifact;
2. the cross-artifact package;
3. the final product design document.

If a required comparator dimension fails, advancement blocks even if the document is coherent,
well-written, or reviewed favorably on a weaker target.

## Phase Sequence

| phase | subplan | output |
| --- | --- | --- |
| 1 | `docs/plans/ai_postdoc_industrial_design_v3_phase_01_product_one_pager_gate_2026-05-27.md` | product one-pager |
| 2 | `docs/plans/ai_postdoc_industrial_design_v3_phase_02_user_job_to_be_done_gate_2026-05-27.md` | user/JTBD brief |
| 3 | `docs/plans/ai_postdoc_industrial_design_v3_phase_03_surface_workflow_pack_gate_2026-05-27.md` | surface/workflow pack |
| 4 | `docs/plans/ai_postdoc_industrial_design_v3_phase_04_schema_object_example_gate_2026-05-27.md` | schema/object example pack |
| 5 | `docs/plans/ai_postdoc_industrial_design_v3_phase_05_api_payload_failure_case_gate_2026-05-27.md` | API/payload/failure-case pack |
| 6 | `docs/plans/ai_postdoc_industrial_design_v3_phase_06_eval_fixture_pack_gate_2026-05-27.md` | EVAL fixture pack |
| 7 | `docs/plans/ai_postdoc_industrial_design_v3_phase_07_sprint_ticket_module_test_gate_2026-05-27.md` | sprint/ticket/module/test pack |
| 8 | `docs/plans/ai_postdoc_industrial_design_v3_phase_08_product_decision_log_build_path_gate_2026-05-27.md` | build-path decision log and comparator rubric |
| 9 | `docs/plans/ai_postdoc_industrial_design_v3_phase_09_product_design_doc_generation_gate_2026-05-27.md` | product design document |
| 10 | `docs/plans/ai_postdoc_industrial_design_v3_phase_10_final_product_design_review_gate_2026-05-27.md` | final product-design review |

## Package Review Gate

Review target:

```text
product_design_package_builder_actionability_review
```

The review must use the comparator rubric. It must block if:

- a small engineering team cannot estimate and start the first PATH-A sprint;
- any artifact exists without local `PASS`;
- any comparator dimension fails;
- surfaces, schemas, APIs, fixtures, and sprint tickets do not line up;
- the package claims implementation readiness.

## Product Design Document Gate

Only after package review acceptance, create:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_design_document_2026_05_27.md
```

The product design document is generated from accepted artifacts. Each major section must identify
its artifact basis. It may not replace missing artifacts with prose.

Final review target:

```text
ai_postdoc_product_design_document_junior_pi_review
```

The final review must block if the document reads well but cannot tell a builder what to build
first.

## AGENTS.md Patch Scope

V3 requires only a narrow project-policy patch inside the existing Anti-Fake-Product-Design
Industrial Design Rule. Broader AGENTS.md changes are out of scope.

## Non-Claims

V3 does not claim:

- Phase 7 acceptance;
- monograph completion;
- thesis completion;
- PATH-A code existence;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.
