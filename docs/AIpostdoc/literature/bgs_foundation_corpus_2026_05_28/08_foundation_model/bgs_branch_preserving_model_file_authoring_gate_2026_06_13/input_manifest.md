# Input Manifest

Date: 2026-06-13

## Governing Inputs

| input_id | path | role | accepted use | forbidden use |
| --- | --- | --- | --- | --- |
| `IN-ENTRY-20260612` | `../bgs_candidate_model_file_entry_gate_2026_06_12/close_record.md` | authorizes this gate as a next decision | permission checkpoint | major-goal proof or authoring permission |
| `IN-PRECOND-20260612` | `../bgs_model_file_entry_precondition_plan_2026_06_12/` | FEG rows and guard contracts | required gate baseline | executable readiness |
| `IN-AUTHCTRL-20260611` | `../bgs_branch_preserving_no_run_candidate_authoring_2026_06_11/` | v2 row metadata and branch preservation | future authoring-control substrate | candidate file |
| `IN-SURFACEV1-20260612` | `../bgs_comments_only_authoring_surface_v1_branch_guarded_2026_06_12/` | comments-only branch/guard surface | row-family payload witness | executable model |
| `IN-SGATE-20260612` | `../bgs_source_guard_disposition_consolidation_gate_2026_06_12/` | source/guard status baseline | consolidated guard disposition | branch truth |
| `IN-ROWPLAN-20260610` | `../bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_row_level_model_file_plan_v1_2026_06_10.md` | NRP row universe | row coverage baseline | authoring authorization |
| `IN-CBL-20260608` | `../bgs_historical_predecessor_baseline_2026_06_07/liquidity_cbl_scaling_source_static_note.md` | CBL source-static convention | CBL planning convention with flag | executable scaling proof |

## Live Branch Portfolio

```text
L64-A_CODE_EULER_NEGATIVE_RD_LAG
L64-B_PRINTED_C75_POSITIVE_RD_LAG
L64-C_C75_IDENTITY_TIMING_HAZARD
L68-A_BANK_HELD_KB_BB
L68-B_YAML_TOTAL_K_B
EQ8-A_BGS_SOURCE_YAML_FACTOR
EQ8-B_SW_PFEIFER_NO_FACTOR
```

## Live Guard Portfolio

```text
CBL_EXECUTABLE_CONVENTION_FLAG
OBC_ZLB_NO_RUN_GUARD
QE_OBSERVABLE_MEASUREMENT_FLAG
YAML_AS_TARGET_WITNESS_NOT_ORACLE
RUNTIME_NO_RUN_BOUNDARY
```

## Manifest Verdict

```text
INPUTS_SUFFICIENT_FOR_DOCUMENT_MODE_AUTHORING_GATE
INPUTS_NOT_SUFFICIENT_FOR_MOD_AUTHORING_OR_RUNTIME
```

