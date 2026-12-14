# Visible Gated Runbook: BGS Comments-Only Authoring Surface V1

Date: 2026-06-12

## Runbook Contract

| field | value |
| --- | --- |
| master program path | `docs/plans/ai_postdoc_master_program_2026-05-25.md` |
| authorized frontier | `BGS_COMMENTS_ONLY_AUTHORING_SURFACE_V1_BRANCH_GUARDED` |
| source authorization row | `0.859AE` |
| execution plan | `docs/plans/bgs_comments_only_authoring_surface_v1_visible_gated_execution_plan_2026_06_12.md` |
| scope boundary | one Markdown/prose/table comments-only authoring surface plus VGE runbook/ledger/results |
| role contract | Codex executes; Claude optional read-only reviewer only if material blocker appears and approval is available |
| phase index | `phase_00_precheck -> phase_01_surface -> phase_02_review_handoff` |
| ledger path | `ledger.md` |
| final handoff path | `stop_handoff.md` |

## Global Evidence Contract

| field | value |
| --- | --- |
| question | Can one branch-guarded comments-only authoring surface be created without deleting uncertainty or crossing model/runtime boundaries? |
| primary criterion | surface, veto checklist, local review, phase results, and stop handoff all pass |
| veto diagnostics | `.mod`/YAML/runtime/executable pseudo-code/branch deletion/guard hiding/forbidden claims |
| non-claims | no BGS correctness, model readiness, runtime readiness, thesis progress, product capability, or unsupervised autonomy |

## Global Stop Conditions

Valid stops:

```text
phase_02_stop_handoff_written
veto_diagnostic_fails_and_same_artifact_repair_not_safe
runtime_or_model_file_boundary_appears
human_scientific_direction_required
missing_source_evidence_blocks_surface_payload
```

Invalid stops:

```text
one_phase_file_created
one_table_completed
next_frontier_named_but_current_phase_unclosed
local_check_passed_without_stop_handoff
```

## State Machine

```text
INIT_RUNBOOK: PASS
PRECHECK_PHASE: phase_00_subplan.md -> phase_00_result.md
EXECUTE_VISIBLE_PHASE: phase_01_subplan.md -> surface artifact
ASSESS_GATE: same_artifact_veto_checklist.md
REVIEW_IF_MATERIAL: local review required; Claude optional if material blocker appears
CLOSE_PHASE: phase_01_result.md
DRAFT_OR_REFRESH_NEXT_SUBPLAN: phase_02_subplan.md
ADVANCE_OR_STOP: phase_02_result.md -> stop_handoff.md
```

## Boundary Taxonomy

| boundary | behavior |
| --- | --- |
| runtime/model-file | stop; no `.mod`, YAML, pydsge, Dynare, solver, calibration, executable pseudo-code |
| human direction | stop if a scientific branch truth decision is required |
| source evidence | stop if required branch/guard payload cannot be sourced from prior docket |
| claim boundary | block BGS correctness, corrected model, thesis, product, funding, implementation, autonomy claims |
| review boundary | Claude cannot authorize crossing any boundary |
