# Junior PI Product Design Governance Review Prompt

Date: 2026-05-27

Review target:

```text
junior_pi_product_design_governance_review
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design governance only.
```

Do not review or certify BGS foundation control, BGS correctness, corrected-model status,
implementation readiness, production readiness, Phase 7 acceptance, monograph completion, or
unrelated governance lanes.

## Artifacts To Review

```text
AGENTS.md
docs/plans/ai_postdoc_industrial_design_master_program_v3_junior_pi_product_design_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_01_product_one_pager_gate_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_02_user_job_to_be_done_gate_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_03_surface_workflow_pack_gate_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_04_schema_object_example_gate_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_05_api_payload_failure_case_gate_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_06_eval_fixture_pack_gate_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_07_sprint_ticket_module_test_gate_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_08_product_decision_log_build_path_gate_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_09_product_design_doc_generation_gate_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_10_final_product_design_review_gate_2026-05-27.md
docs/AIpostdoc/templates/product_design_comparator_rubric_template.md
```

## Baseline Failure Modes

Check whether the v3 governance would have blocked:

- good audit but weak execution;
- governance prose substituted for product;
- product rows substituted for product artifacts;
- prose before surfaces/schemas/APIs/fixtures;
- accepted review becoming a soft stop;
- comparator rubric existing as a descriptive appendix rather than an acceptance authority.

## Required Checks

Return `ACCEPT` only if:

1. `AGENTS.md` patch is narrow and belongs inside the Anti-Fake-Product-Design Industrial Design
   Rule.
2. V3 master program supersedes v2 only for artifact-first product design document generation.
3. V3 blocks product design prose until all required artifacts pass local gates and package review.
4. Every phase subplan uses `unit contract -> create artifact -> diagnostic -> same-artifact repair
   -> rerun diagnostic -> integrate only if no veto remains`.
5. Each artifact subplan has concrete veto checks, not narrative diagnostics.
6. Product comparator/rubric is an acceptance authority for artifacts, package, and final document.
7. Product design document generation is gated on local artifact `PASS`, comparator application, and
   package review `ACCEPT`.
8. The governance prevents implementation readiness or code existence claims.

## Negative Controls

Return `BLOCK` if:

- product prose can start before artifacts pass;
- any required product artifact is missing from the sequence;
- any required artifact has no concrete veto checks;
- comparator/rubric is advisory only;
- package review can accept file presence or prose coherence without builder actionability;
- final product design review can accept thesis/governance prose;
- `AGENTS.md` patch broadens into unrelated BGS/foundation/governance lanes;
- implementation readiness can be claimed from design documents.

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
