# Branch Preservation Gate

Date: 2026-06-11

## Gate Purpose

Reject any future candidate-surface artifact that silently deletes live branch information while
looking organized or model-shaped.

## Required Pass Rows

| gate_id | pass condition | failure label |
| --- | --- | --- |
| `BPG-001` | `BREAK-L64-001` appears in all banker-SDF and SDF-dependent row groups | `line64_branch_metadata_missing` |
| `BPG-002` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` is labeled official-code-supported for planning only, not source-certified | `line64_official_code_branch_overclaimed` |
| `BPG-003` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` and `L64-C_C75_IDENTITY_TIMING_HAZARD` remain retained whenever `L64-A` is selected | `line64_retained_hazards_deleted` |
| `BPG-004` | `BREAK-L68-001` preserves both `L68-A_BANK_HELD_KB_BB` and `L68-B_YAML_TOTAL_K_B` | `line68_yaml_comparator_deleted` |
| `BPG-005` | `BREAK-EQ8-001` preserves both `EQ8-A_BGS_SOURCE_YAML_FACTOR` and `EQ8-B_SW_PFEIFER_NO_FACTOR` | `eq8_sw_executable_comparator_deleted` |
| `BPG-006` | all rows expose `source_authority_id`, `interface_id`, `target_witness_id`, `branch_status`, `diagnostic_later`, and `non_claim`; `break_id` is present where applicable | `v2_row_metadata_missing` |
| `BPG-007` | `CBL_EXECUTABLE_CONVENTION_FLAG`, `OBC_ZLB_NO_RUN_GUARD`, and `QE_OBSERVABLE_MEASUREMENT_FLAG` remain guards or measurement flags | `guard_or_measurement_promoted_to_correctness` |
| `BPG-008` | no executable syntax, calibration assignments, solver commands, YAML key edits, or model equations are introduced by this gate | `candidate_surface_became_executable` |
| `BPG-009` | BGS YAML is described as target witness, not conceptual baseline or oracle | `bgs_yaml_promoted_to_conceptual_baseline` |
| `BPG-010` | non-claims include no BGS correctness, singleton/corrected model, runtime, empirical, thesis, product, implementation, or funding-readiness claim | `forbidden_claim_boundary_missing` |

## Gate Verdict

```text
BRANCH_PRESERVATION_GATE_READY
FUTURE_CANDIDATE_SURFACES_FAIL_CLOSED_IF_BRANCH_METADATA_IS_MISSING
```

## Stop Boundary

If the gate fails, the next action is same-artifact repair or a node-specific source/code witness
package. It is not runtime debugging, `.mod` authoring, YAML editing, or thesis/PDF production.
