# Visible Gated Runbook: BGS Surface V1 Review, Repair, And Guard Triage

Date: 2026-06-12

## Runbook Contract

| field | value |
| --- | --- |
| master program path | `docs/plans/ai_postdoc_master_program_2026-05-25.md` |
| authorized frontier | `BGS_SURFACE_V1_REVIEW_REPAIR_AND_GUARD_TRIAGE_90MIN_BLOCK` |
| source authorization row | `0.859AH` |
| execution plan | `docs/plans/bgs_surface_v1_review_repair_guard_triage_visible_gated_90min_plan_2026_06_12.md` |
| input surface package | `../bgs_comments_only_authoring_surface_v1_branch_guarded_2026_06_12/` |
| scope boundary | document-mode review, repair, guard/source triage, and senior-PI handoff |
| role contract | Codex executes local no-runtime work; Claude optional read-only reviewer only if material blocker appears and trusted approval is available |
| phase index | `phase_00_precheck -> phase_01_adversarial_review -> phase_02_repair -> phase_03_guard_source_triage -> phase_04_readout_handoff` |
| ledger path | `ledger.md` |
| final handoff path | `stop_handoff.md` |

## Global Evidence Contract

| field | value |
| --- | --- |
| question | Is surface V1 useful as a senior-PI-inspectable no-runtime control surface, or does it need repair before the next scientific gate? |
| primary criterion | adversarial review, same-surface repair/no-repair certificate, guard/source triage, senior-PI readout, and stop handoff all pass |
| veto diagnostics | `.mod`/YAML/runtime/executable pseudo-code/branch deletion/guard hiding/YAML-oracle drift/forbidden claims |
| non-claims | no BGS correctness, branch truth, model readiness, runtime readiness, thesis progress, product capability, funding readiness, or unsupervised autonomy |

## Minimum Work Floor

This block must complete phases 00-04 unless a true boundary appears:

```text
precheck
adversarial_review
same_surface_repair_or_no_repair_certificate
guard_source_triage
senior_PI_readout_and_handoff
```

## Stop Conditions

Valid stops:

```text
phase_04_stop_handoff_written
runtime_or_model_file_boundary_appears
human_scientific_direction_required
source_evidence_needed_but_not_available_under_current_authority
evidence_contract_invalidated
```

Invalid stops:

```text
surface_exists
review_table_exists
one_local_review_passes
same_artifact_veto_checklist_passes
phase_02_no_repair_needed_without_phase_03_triage
```

## Boundary Taxonomy

| boundary | behavior |
| --- | --- |
| runtime/model-file | stop; no `.mod`, YAML, pydsge, Dynare, solver, calibration, executable pseudo-code |
| human direction | stop if scientific branch truth or project direction must be chosen |
| source evidence | use local/durable evidence only; public search needs separate source gate if not already authorized in this block |
| claim boundary | block BGS correctness, corrected model, thesis, product, funding, implementation, autonomy claims |
| review boundary | Claude cannot authorize crossing any boundary |
