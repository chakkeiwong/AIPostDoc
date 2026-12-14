# Branch Vector Contract

Date: 2026-06-12

## Purpose

Define the branch vector that a later comments-only authoring surface must carry without deletion,
promotion to truth, or collapse to a singleton BGS model.

## Required Branch Vector

| branch_id | required status in later surface | deletion failure label | overclaim failure label |
| --- | --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | selected first-expansion planning branch, not source-certified | `line64_planning_branch_missing` | `line64_official_code_branch_overclaimed` |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | retained printed-source stress branch | `line64_printed_stress_branch_deleted` | `line64_printed_source_branch_certified_without_evidence` |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | retained unresolved fallback branch | `line64_fallback_branch_deleted` | `line64_placeholder_treated_as_model_solution` |
| `L68-A_BANK_HELD_KB_BB` | selected source-favored planning branch | `line68_source_branch_missing` | `line68_branch_truth_certified` |
| `L68-B_YAML_TOTAL_K_B` | retained YAML comparator | `line68_yaml_comparator_deleted` | `line68_yaml_branch_marked_bug_without_runtime_or_source_generation` |
| `EQ8-A_BGS_SOURCE_YAML_FACTOR` | selected source/YAML planning branch | `eq8_source_yaml_branch_missing` | `eq8_factor_marked_corrected_model` |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | retained SW/Pfeifer executable comparator | `eq8_sw_executable_comparator_deleted` | `eq8_sw_comparator_marked_irrelevant_without_baseline_argument` |

## Contract Rule

If the later authoring surface selects L64A, it must still list L64B and L64C in the header and
in all L64-dependent row families. If it selects a conservative or stress branch, it must still
list the alternatives.

## Verdict

```text
BRANCH_VECTOR_READY_FOR_LATER_COMMENTS_ONLY_AUTHORING_SURFACE
BRANCH_TRUTH_NOT_CERTIFIED
```
