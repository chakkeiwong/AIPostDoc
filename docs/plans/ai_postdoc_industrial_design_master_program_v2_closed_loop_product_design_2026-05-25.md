# AI-PostDoc Industrial Design Master Program V2: Closed-Loop Product Design

Date: 2026-05-25

Status: supersedes `docs/AIpostdoc/plans/ai_postdoc_industrial_design_master_program_2026-05-20.md`
for the AI-PostDoc industrial design thesis candidate.

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Purpose

This v2 master program repairs the failure in which the prior industrial design program contained
the right requirements but still allowed weak execution:

```text
master_program_has_correct_requirements_but_weak_generation_mechanism
diagnostic_quality_not_bound_to_execution_loop
row_presence_substituted_for_product_design
governance_named_as_product
case_defect_inventory_not_transformed_into_product_response
appendix_retention_policy_failed_human_reader_test
review_target_too_weak_for_thesis_level_product_proposal
```

The program's central job is to make diagnostics control product-design execution. The thesis may
not be rewritten until a Product Concept Package has converted case-study defects into a buildable
AI-PostDoc product proposal.

## Product Definition Target

The target product is a stateful research-control workbench for long-running scientific projects.
It is not a generic chat assistant, a document generator with rules, or governance prose. It must
have a product identity, user workflows, surfaces, data objects, API/MCP boundaries, implementation
tickets, and tests that distinguish it from a rule-governed document generator.

## Closed-Loop Control Law

No thesis prose may be written from a case-study defect until that defect has passed:

```text
case defect -> user pain -> product capability -> product surface/workflow -> component
-> data object -> API/MCP boundary -> MVP ticket -> evaluation test -> thesis paragraph
```

Every step must use:

```text
contract -> execute one small unit -> diagnostic -> repair same unit -> rerun diagnostic
-> integrate only if no veto remains
```

If a veto diagnostic fires, execution repairs the same unit. It does not advance to the next phase,
expand prose, add appendix material, or ask for a friendlier review.

## Product Concept Package Gate

Before any thesis rewrite, create and review:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_product_concept_package.md
```

The package must contain:

- product name/identity;
- target user and job-to-be-done;
- primary researcher workflow;
- 3-5 product surfaces/screens/CLI views/workbench views;
- defect-to-product-response matrix:
  `case defect -> user pain -> product capability -> product surface/workflow -> component -> data object -> API/MCP boundary -> MVP ticket -> evaluation test -> MVP/non-MVP`;
- 2-3 build paths;
- recommended MVP and rationale;
- explicit out-of-MVP list;
- implementation milestones/tickets;
- evaluation against a rule-governed document generator baseline;
- appendix deletion/external-archive policy;
- explicit non-claims.

The package fails if a small engineering team cannot identify what to build first, why, with which
components/data/API boundaries, and how to test it.

## Phase Sequence

| phase | subplan | gate output |
| --- | --- | --- |
| 1 | `docs/plans/ai_postdoc_industrial_design_v2_phase_01_defect_to_user_pain_2026-05-25.md` | defect-to-user-pain rows |
| 2 | `docs/plans/ai_postdoc_industrial_design_v2_phase_02_user_pain_to_product_capability_2026-05-25.md` | capability rows |
| 3 | `docs/plans/ai_postdoc_industrial_design_v2_phase_03_product_capability_to_surface_workflow_2026-05-25.md` | product surfaces/workflows |
| 4 | `docs/plans/ai_postdoc_industrial_design_v2_phase_04_surface_to_architecture_data_api_2026-05-25.md` | components, data objects, APIs/MCP boundaries |
| 5 | `docs/plans/ai_postdoc_industrial_design_v2_phase_05_architecture_to_mvp_ticket_test_2026-05-25.md` | MVP tickets and tests |
| 6 | `docs/plans/ai_postdoc_industrial_design_v2_phase_06_product_concept_package_review_2026-05-25.md` | accepted Product Concept Package |
| 7 | `docs/plans/ai_postdoc_industrial_design_v2_phase_07_thesis_rewrite_after_product_acceptance_2026-05-25.md` | rewritten generated TeX/PDF |
| 8 | `docs/plans/ai_postdoc_industrial_design_v2_phase_08_full_thesis_level_product_review_2026-05-25.md` | thesis-level industrial project proposal review |
| 9 | `docs/plans/ai_postdoc_industrial_design_v2_phase_09_post_acceptance_mvp_spec_extraction_2026-05-25.md` | post-acceptance weakness classification, MVP implementation spec, and product-architecture tightening map |
| 10 | `docs/plans/ai_postdoc_industrial_design_v2_phase_10_diagnostic_bound_path_a_builder_supplement_2026-05-26.md` | diagnostic-bound PATH-A builder execution supplement |

## Mandatory Product Surfaces

The Product Concept Package must name concrete user-facing or operator-facing surfaces. Acceptable
surface classes include:

- Intake Contract Panel;
- Defect-to-Product Response Board;
- Research Frontier Queue;
- Evidence and Claim Map;
- Review Router and Authority Ledger;
- MCP Tool Boundary Console;
- Evaluation Harness Dashboard.

A component that has no surface, workflow, data object, or test consequence is not yet a product
capability.

## Appendix Policy

The thesis appendix default is deletion. The rewritten thesis may contain at most a short
main-body evidence archive note that points to external artifacts. Appendix material is not
rehabilitated by summarizing it, labeling it reader-utility, or making it more polished.

## Review Targets

```text
closed_loop_master_program_and_subplans_review
product_concept_package_builder_actionability_review
thesis_level_industrial_project_proposal_review
```

Review prompts must reject row presence, governance labels, appendix preservation, and noun
coverage when a builder still cannot act.

## Post-Acceptance Weakness Controller

ACCEPT is not terminal when the review names weaknesses that imply safe product-spec work. After
every accepted review, classify each named weakness as one of:

```text
thesis-blocking
product-spec-blocking
implementation-spec-frontier
polish-only
out-of-scope
```

Rules:

- `thesis-blocking` means the accepted verdict is internally inconsistent; write a repair memo and
  route a corrected review target.
- `product-spec-blocking` means the proposal passed the current target but still lacks product
  architecture clarity needed for a stronger proposal; it becomes mandatory closed-loop work.
- `implementation-spec-frontier` means the proposal is accepted but the next builder-facing
  artifact is needed; it becomes mandatory closed-loop work.
- `polish-only` may be deferred only if no product-spec or implementation-spec item remains.
- `out-of-scope` must state why it is outside this lane.

If any `product-spec-blocking` or `implementation-spec-frontier` item remains, the next executable
frontier is mandatory unless the user explicitly pauses. A completion report must not label that
frontier optional.

## Diagnostic-Bound Execution Gate

Diagnostics are execution gates, not commentary. For every serious product-design or thesis-rewrite
unit after this point, the allowed diagnostic outcomes are exactly:

```text
PASS
BLOCK_WITH_SAME_UNIT_REPAIR
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

No advancement is allowed while a veto diagnostic remains. The unit must follow:

```text
unit contract -> execute one unit -> diagnostic -> same-unit repair -> rerun diagnostic
-> integrate only on PASS
```

Artifact-level completion semantics:

- A unit is not complete because it has a section, heading, review prompt, or thoughtful prose.
- A unit is complete only when the artifact itself records a final `PASS`.
- If a diagnostic blocks, the same artifact unit must record the blocked fields, same-unit repair,
  and rerun diagnostic.
- `TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR` stops advancement and records the minimal unblocker; it does
  not permit thesis integration.
- Placeholders such as `diagnostic pending`, `repair pending`, `TODO`, `FIXME`, or `VETO REMAINS`
  count as unresolved veto markers.

No proxy completion:

```text
ACCEPTED_PLAN_REVIEW_PLUS_UNEXECUTED_SUPPLEMENT = BLOCK
SUPPLEMENT_EXISTS_WITH_ANY_NON_PASS_UNIT = BLOCKED_STATE_NOT_PROGRESS
```

Review count, file count, page count, word count, or accepted plan review cannot substitute for
executed diagnostic evidence inside the artifact under review.

Phase 10 is mandatory after the 2026-05-25 `thesis_level_product_proposal_after_mvp_spec_review`
because that review accepted the proposal but named implementation-spec-frontier weaknesses. The
program may not proceed to a stronger final thesis-review state until Phase 10 supplement review
accepts.

For the 2026-05-25 thesis-level industrial proposal review, the named weaknesses classify as:

| weakness | classification | required frontier |
| --- | --- | --- |
| MVP needs interface schemas, persistence details, and worked UI/CLI flows | implementation-spec-frontier | create builder-facing MVP implementation spec |
| later chapters less builder-facing than Chapter 1 | product-spec-blocking | create tightening map and sample repairs |
| governance vocabulary in some names | polish-only unless it blocks builder action | resolve only where it obscures behavior |
| case-study response strongest in Chapter 1 | product-spec-blocking | map later chapters to product-architecture deltas |

## Success Standard

This v2 program succeeds only if it would have blocked the current weak thesis before prose
generation. A pass requires:

- accepted v2 master program and subplans;
- accepted Product Concept Package;
- thesis builder rewritten only after Product Concept Package acceptance;
- appendix removed or externalized;
- local compile/scaffold/product-term diagnostics recorded;
- full thesis-level industrial project proposal review attempted and preserved.
- if that review accepts with product-spec or implementation-spec weaknesses, Phase 9 frontier is
  executed or explicitly paused by the user.

## Non-Claims

This program does not claim:

- Phase 7 acceptance;
- thesis progress certification by itself;
- monograph completion;
- BGS correctness;
- corrected-model status;
- implementation readiness;
- production readiness.
