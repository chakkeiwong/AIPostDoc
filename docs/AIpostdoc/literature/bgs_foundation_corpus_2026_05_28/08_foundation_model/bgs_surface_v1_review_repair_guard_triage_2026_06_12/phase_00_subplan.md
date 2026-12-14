# Phase 00 Subplan: Surface State Import

Date: 2026-06-12

## Phase Objective

Import the completed surface V1 state and verify that the larger anti-micro VGE block may proceed.

## Entry Conditions

| condition | required evidence |
| --- | --- |
| master row identifies larger block | `0.859AH` |
| surface V1 exists | `../bgs_comments_only_authoring_surface_v1_branch_guarded_2026_06_12/surface_bgs_comments_only_authoring_v1_branch_guarded.md` |
| surface V1 close record exists | `../bgs_comments_only_authoring_surface_v1_branch_guarded_2026_06_12/close_record.md` |
| micro-objective limitation is known | `0.859AF` and old plan superseded-for-autonomy status |
| no runtime/model/YAML authorization | inherited from surface V1 and this plan |

## Required Checks

```text
surface_package_exists
surface_close_record_exists
master_row_0_859AH_exists
old_micro_block_limitation_recorded
no_runtime_model_yaml_authorization
```

## Next-Phase Handoff

Phase 01 may start only if:

```text
PASS_PHASE_00_SURFACE_STATE_IMPORTED
```
