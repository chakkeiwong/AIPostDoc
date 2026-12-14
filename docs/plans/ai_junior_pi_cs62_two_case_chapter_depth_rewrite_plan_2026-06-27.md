# CS62 Two Case Chapter Depth Rewrite Plan

Date: 2026-06-27

Status: active depth rewrite plan

## Objective

Rewrite the two public case-study chapters so they become solid proposal chapters, not merely a
memorable compressed layer. Do not move the lesson earlier in the proposal yet. First make the two
chapters deep enough to carry the failure evidence, causal analysis, concrete product methods, and
benchmark implications.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the two case-study chapters be rewritten so a first-time reviewer understands the actual problems, the failed prevention attempts, why recurrence persisted, and the concrete AI Junior PI mechanisms proposed to prevent recurrence? |
| baseline | CS61 case-study layer: readable and emotionally clearer, but too shallow on true problem description, recurrence mechanisms, and methods. |
| primary criterion | Each chapter contains a serious sequence of failure families. For each family it answers: what was the problem, what was tried, why it kept recurring, what product mechanism prevents recurrence, and what first test would catch failure. |
| veto diagnostics | The rewrite stays at slogan level; chapters contain only scenes without methods; remedies are generic warnings; product objects are named without behavior; benchmark/loss conditions are absent; filenames/internal artifacts dominate public prose; PDF is not rebuilt. |
| explanatory diagnostics | page count, rendered anchors, local reader scan, Claude review if authorized, same-artifact repair markers. |
| not concluded | final proposal readiness, product capability, benchmark win, funding readiness, BGS correctness, implementation readiness, unsupervised autonomy. |
| preserving artifacts | CS62 plan, TeX include, canonical TeX/PDF/text, review and close record. |

## Skeptical Audit

The prior CS61 close record proposed moving the strongest lesson earlier. The user corrected that this
is premature. The material itself is not yet deep enough. Reordering a shallow chapter would only
spread the weakness. The correct next action is depth-first repair of the two chapters.

Audit verdict:

```text
PASS_TO_DEPTH_REWRITE_TWO_CASE_CHAPTERS_FIRST
```

## Source Substrate

Use these local substrate files:

- `cs60_failure_family_atlas.md`
- `cs60_prevention_mechanism_map.md`
- `cs60_benchmark_regression_suite.md`
- `cs60_proposal_translation_map.md`
- `two_case_study_failure_prevention_design_doc_2026_06_27.md`
- `cs58_four_question_failure_matrix.md`
- `cs58_representative_failure_episode_inventory.md`
- `cs58_mechanism_to_product_design_translation.md`

Do not paste these artifacts or their private labels into public prose. Translate them.

## Required Public Chapter Shape

### Chapter 1: Damaged-Paper Reconstruction

Required mechanisms:

1. witness authority conflict;
2. live candidate family decaying into one model;
3. diagnostic overpromotion and wrong diagnostic authority;
4. permission boundary leakage;
5. work-block fragmentation and stale frontier;
6. honest but unreadable endpoint.

### Chapter 2: Proposal-Writing And Proposal Repair

Required mechanisms:

1. purpose-opaque draft;
2. table/evidence dump as reader punishment;
3. text-files-plus-LLM objection;
4. build names without build content;
5. side review substituted for same-document repair;
6. short clean draft deleting substance;
7. reader emotion treated as style instead of evidence;
8. quick scaffold promoted to serious study.

## Public Language Rules

- Avoid filenames, local artifact IDs, CS numbers, node IDs, and private archive names in the public
  proposal path.
- Use ordinary scenes and professional language.
- Every proposed method must name what changes in action: block, narrow, repair, continue, prove
  absence, or ask a real human decision.
- Every major mechanism must include a first test or benchmark trap.
- Baselines must be allowed to win or tie.

## Stop Conditions

Stop only for:

```text
LaTeX_build_blocker_unrepaired
missing_source_evidence_that_changes_substantive_claim
human_product_direction
external_disclosure_boundary
runtime_or_model_file_authorization
```

Invalid stops:

```text
plan_written
include_written_but_not_compiled
PDF_compiled_but_not_read_checked
review_acceptance_without_same_artifact_depth_delta
```
