# AI-PostDoc Junior PI Product Design Controller Plan

Date: 2026-05-27

Active lane:

```text
AI-PostDoc industrial design thesis/product-design governance only
```

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Step 0: Decision Kernel / Objective Contract

### Concrete Output That Counts As Progress

Progress means a reviewed v3 junior-PI product-design controller exists and has been executed to
produce:

1. artifact-first governance that blocks product prose before product artifacts pass;
2. a reviewed product artifact package with concrete surfaces, schemas, APIs, fixtures, sprint
   tickets, and build-path decisions;
3. a new product design document generated from the accepted artifacts, not from governance prose.

Plans, review prompts, accepted reviews, file count, page count, word count, or row presence do not
count as progress unless they change generation behavior and produce accepted product artifacts.

### Intended Reader

The primary reader is a small engineering/product team deciding whether it can estimate and start
the first PATH-A sprint. The secondary reader is the PI checking whether the AI-PostDoc agent is
behaving like a junior PI/product lead rather than a prose auditor.

### Prior Artifact / State Being Improved

Baseline:

```text
PATH_A_BUILDER_SUPPLEMENT_THESIS_INTEGRATION_ACCEPTED_FOR_NARROW_TARGET
implementation_spec_frontier_open_path_a_execution_package
```

Comparator artifacts:

```text
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_26/path_a_builder_supplement_thesis_integration_completion_report.md
docs/AIpostdoc/reviews/closed_loop_industrial_design_2026_05_26/thesis_level_product_proposal_after_path_a_builder_supplement_claude_review.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

The accepted thesis proposal now has a product center, but it remains proposal-level. The open
frontier is an implementation-spec execution package.

### Required New Capability

The agent must change from:

```text
diagnose weak product prose -> add governance prose -> review
```

to:

```text
product judgment -> artifact-first product package -> diagnostic after each artifact
-> same-artifact repair -> product design doc only after artifacts pass
```

The new capability is junior-PI product leadership: forcing concrete product artifacts before
prose, using a product comparator/rubric, and making the artifact package generate the product
design document.

### Fake-Progress Modes

- creating another governance shell without changing execution behavior;
- writing a product design document before artifacts pass;
- treating review acceptance as product quality;
- treating row presence as product design;
- providing schemas without examples;
- providing APIs without payloads, results, and failure cases;
- naming surfaces without user workflows;
- naming fixtures without inputs and expected outputs;
- naming sprint tickets without files/modules/tests;
- letting case-study defects dominate product design;
- reintroducing appendix/archive material as filler;
- claiming implementation readiness because artifacts are concrete.

### Anti-Success Modes

- making the controller so bureaucratic that it prevents artifact creation;
- patching `AGENTS.md` too broadly and contaminating unrelated lanes;
- creating a product document that reads like governance philosophy;
- producing many artifacts that are not mutually consistent;
- allowing the final review to accept prose quality without builder actionability;
- using the accepted product design document to imply code existence or implementation readiness.

### Quality Standard

The result must satisfy a skeptical product/design review:

- a builder can identify what to build first;
- every core product noun has a surface/workflow, schema example, API behavior, fixture, and sprint
  consequence;
- EVAL-01 through EVAL-07 include concrete inputs and expected behavior;
- the doc-generator baseline would fail named fixtures;
- all artifacts record diagnostic PASS after same-artifact repair if needed;
- no artifact claims implementation readiness.

The product-design comparator/rubric is not advisory. It is an acceptance authority. The package and
final product design document cannot pass unless `product_design_comparator_rubric.md` has been
applied to every required artifact and every required comparator dimension is `PASS`.

### Validation / Review Target

The work requires three review targets:

```text
junior_pi_product_design_controller_plan_review
junior_pi_product_design_governance_review
product_design_package_builder_actionability_review
ai_postdoc_product_design_document_junior_pi_review
```

### Stop Condition

Valid stops:

```text
ACCEPTED_PRODUCT_DESIGN_DOCUMENT_WITH_FRONTIER_RECORDED
BLOCKED_WITH_SAME_ARTIFACT_REPAIR_FRONTIER
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
explicit_user_pause
permission_blocker
review_unavailable_no_independent_work
```

### Selected Action

Create and review a v3 junior-PI product-design controller plan, execute it by patching/creating
governance artifacts, produce the artifact-first product package, review it, then create and review
a new product design document. Do not rewrite the thesis builder in this phase.

### Why This Is The Right Lane

The active failure is an industrial product-design generation failure, not BGS foundation control,
scientific correctness, or implementation readiness. The needed repair is a reusable
industrial-design controller for AI-PostDoc product artifacts.

## Skeptical Plan Audit

| risk | audit result | control |
| --- | --- | --- |
| wrong lane | PASS: all artifacts are AI-PostDoc industrial product-design artifacts. | Exclude BGS foundation/corrected-model claims. |
| review acceptance treated as product quality | PASS with control. | Reviews unlock only next bounded unit; artifact diagnostics still required. |
| governance without behavior change | PASS with control. | V3 requires product artifacts before prose and final doc generated from artifacts. |
| prose before product artifacts | PASS with control. | Product design doc generation gate is phase 9 and blocked until package review accepts. |
| row presence substituted for product design | PASS with control. | Required artifacts are surfaces, examples, payloads, fixtures, and tickets, not rows only. |
| schemas without examples | PASS with control. | Schema pack requires valid and invalid examples for each core object. |
| APIs without failure cases | PASS with control. | API pack requires passing and failing payload/result pairs. |
| surfaces without workflows | PASS with control. | Surface pack requires user goal, screen/CLI state, action, recovery, and artifact consequence. |
| fixtures without expected behavior | PASS with control. | EVAL fixture pack requires input, expected workbench behavior, and doc-generator failure. |
| sprint tickets without files/tests | PASS with control. | Sprint pack requires module/file/test map. |
| case defects dominate product | PASS with control. | Case defects are inputs to product requirements; artifacts are organized by product surfaces and components. |
| appendix/archive filler returns | PASS with control. | Package includes no appendix artifact; external evidence is referenced only where needed. |
| AGENTS.md changes too broad | PASS with control. | Patch only the Anti-Fake-Product-Design Industrial Design Rule with a narrow artifact-first clause. |
| implementation readiness claimed | PASS with control. | Every artifact and review must preserve non-readiness boundary. |

Audit verdict:

```text
PASS_TO_PLAN_REVIEW
```

## Evidence Contract

Question:

Can the AI-PostDoc industrial-design controller be repaired so it behaves like a junior PI/product
lead, forcing artifact-first product design before product prose?

Baseline/comparator:

```text
current accepted thesis proposal after PATH-A supplement
PI critique: good auditor, weak product execution, missing product artifact package
```

Primary pass/fail criterion:

```text
The new governance forces artifact-first product design and would block product prose until product
artifacts pass.
```

Veto diagnostics:

- no artifact-first gate;
- no product taste/comparator rubric;
- comparator/rubric exists but cannot veto advancement;
- artifact local diagnostics are narrative rather than binary pass/block gates;
- no surface pack;
- no schema examples;
- no API failure cases;
- no EVAL fixture inputs and expected outputs;
- no sprint file/module/test map;
- no product decision log;
- prose generation starts before artifacts pass;
- implementation readiness claimed.

Explanatory diagnostics only:

- file count;
- word count;
- page count;
- review count.

Non-claims:

- no Phase 7 acceptance;
- no monograph completion;
- no PATH-A code existence;
- no implementation readiness;
- no production readiness;
- no BGS correctness;
- no corrected-model status.

Artifacts preserving result:

```text
docs/plans/ai_postdoc_junior_pi_product_design_controller_plan_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_master_program_v3_junior_pi_product_design_2026-05-27.md
docs/plans/ai_postdoc_industrial_design_v3_phase_*_2026-05-27.md
docs/AIpostdoc/templates/product_design_*_template.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_design_package_2026_05_27/
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_design_document_2026_05_27.md
docs/AIpostdoc/reviews/junior_pi_product_design_2026_05_27/
```

## Execution Plan

### Part A: Plan Review

Create a review prompt under:

```text
docs/AIpostdoc/reviews/junior_pi_product_design_2026_05_27/junior_pi_product_design_controller_plan_review_prompt.md
```

The review asks whether this plan turns the agent into an artifact-first junior PI/product lead
rather than a better auditor. If it blocks, patch this plan and rerun review or preserve frontier.

### Part B: Governance Repair

Create:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v3_junior_pi_product_design_2026-05-27.md
```

Patch:

```text
AGENTS.md
```

only inside the Anti-Fake-Product-Design Industrial Design Rule, adding a narrow
Artifact-First Junior PI Product Design Gate.

Create v3 subplans:

```text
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
```

Create or update product-design templates under:

```text
docs/AIpostdoc/templates/
```

Templates are optional if the v3 subplans contain complete artifact contracts, but a comparator
rubric template is required.

Create governance review prompt/result under:

```text
docs/AIpostdoc/reviews/junior_pi_product_design_2026_05_27/
```

Review target:

```text
junior_pi_product_design_governance_review
```

The governance review must block if the comparator/rubric is present only as a descriptive
artifact. It must be able to veto package acceptance, final design document generation, and final
product design document acceptance.

### Part C: Product Artifact Package

Only after governance review accepts, create:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_design_package_2026_05_27/
```

Required artifact files:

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

Each artifact must include:

- unit contract;
- product material;
- artifact-local diagnostics;
- same-artifact repairs if any veto fired;
- final verdict `PASS` or `BLOCK`;
- explicit non-claims.

Artifact-local diagnostics are binary gates, not commentary. The minimum veto checks are:

| artifact | required veto checks |
| --- | --- |
| `product_one_pager.md` | blocks if no product name, target user, primary pain, MVP promise, non-MVP boundary, first build path, or success test |
| `user_job_to_be_done.md` | blocks if no named user, triggering situation, current workaround, desired outcome, workflow steps, pain severity, or evidence source |
| `surface_pack.md` | blocks if any core surface lacks user goal, entry state, visible state, action path, failure recovery, and downstream artifact consequence |
| `schema_pack.md` | blocks if any core object lacks fields, required/optional distinction, status enum, invariant, valid example, and invalid example |
| `api_pack.md` | blocks if any required API lacks signature, passing payload, passing result, failing payload, error/result shape, and state transition |
| `eval_fixture_pack.md` | blocks if any EVAL-01 through EVAL-07 fixture lacks input, expected Workbench behavior, and rule-governed doc-generator failure |
| `sprint_ticket_pack.md` | blocks if any first-sprint ticket lacks module/file path, owner component, input/output, test file, acceptance criterion, and non-MVP exclusion |
| `product_decision_log.md` | blocks if fewer than three build paths are compared, no decision criterion is named, MVP rationale is absent, or rejected paths lack reasons |
| `product_design_comparator_rubric.md` | blocks if it lacks scoring dimensions, minimum pass thresholds, negative controls, and authority to veto package/document acceptance |

The package-level diagnostic must apply the comparator rubric across all artifacts. A package cannot
pass because individual files exist; it passes only if the cross-artifact product story is coherent
and every required comparator dimension passes.

Create review prompt/result:

```text
product_design_package_builder_actionability_review
```

The review must decide whether a small engineering team can estimate and start the first PATH-A
sprint from the package without mistaking it for implementation readiness.

The package review must explicitly use `product_design_comparator_rubric.md` as an acceptance
authority. It must return `BLOCK` if any required artifact passed locally but fails the comparator,
or if the package is coherent prose without builder-actionable surfaces, schemas, APIs, fixtures,
tickets, and build-path decisions.

### Part D: Product Design Document

Only after package review accepts, create:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_design_document_2026_05_27.md
```

The design document must be generated from the accepted product artifacts and include:

- product summary;
- target user and job-to-be-done;
- MVP and non-MVP;
- build-path comparison;
- recommended first build path;
- surfaces/workflows;
- components;
- schemas/data/state model;
- APIs/MCP boundaries;
- control loop;
- persistence/resume behavior;
- failure recovery;
- EVAL-01 through EVAL-07 fixtures;
- first-sprint plan;
- risks/open questions;
- explicit non-claims.

Generation condition:

```text
all_required_artifacts_local_PASS
AND product_design_comparator_rubric_applied_to_all_artifacts_PASS
AND product_design_package_builder_actionability_review_ACCEPT
```

If any part of that condition is missing, the product design document must not be created. The final
document must cite or name the source artifact for each major section so prose remains downstream of
accepted artifacts.

Create final review prompt/result:

```text
ai_postdoc_product_design_document_junior_pi_review
```

The review must ask whether the document reads like a real product design document rather than
thesis/governance prose, and whether a builder can understand what to build first.

The final review must apply the comparator/rubric to the document itself. It must return `BLOCK` if
the document reads well but cannot tell a builder what to build first, if it omits the accepted
artifact basis for a major section, or if it claims implementation readiness.

Do not rewrite:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

Do not regenerate the thesis unless a future accepted product-design-doc review authorizes a later
thesis-integration phase.

## Current Non-Claims

This plan does not claim:

- Phase 7 acceptance;
- monograph completion;
- PATH-A code existence;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.
