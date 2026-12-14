# Branch Survival Audit

Date: 2026-06-11

## Gate Result

| gate_id | pass condition | result |
| --- | --- | --- |
| `BPG-001` | `BREAK-L64-001` appears in banker-SDF and SDF-dependent rows | `PASS` |
| `BPG-002` | `L64-A` is planning-only and not source-certified | `PASS` |
| `BPG-003` | `L64-B` and `L64-C` remain retained whenever `L64-A` is selected | `PASS` |
| `BPG-004` | `BREAK-L68-001` preserves `L68-A` and `L68-B` | `PASS` |
| `BPG-005` | `BREAK-EQ8-001` preserves `EQ8-A` and `EQ8-B` | `PASS` |
| `BPG-006` | v2 row metadata fields appear in shared and surface-specific tables | `PASS` |
| `BPG-007` | CBL, OBC/ZLB, and QE/observable layers remain guards or measurement flags | `PASS` |
| `BPG-008` | no executable syntax, solver commands, YAML edits, or model equations introduced | `PASS` |
| `BPG-009` | BGS YAML remains target witness, not conceptual baseline or oracle | `PASS` |
| `BPG-010` | non-claims preserve correctness/runtime/thesis/product/funding boundaries | `PASS` |

## Surface Branch Matrix

| surface | selected L64 | retained L64 | selected L68 | retained L68 | selected EQ8 | retained EQ8 |
| --- | --- | --- | --- | --- | --- | --- |
| `SURFACE-BASE-C-V2` | `L64-C_C75_IDENTITY_TIMING_HAZARD` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `L68-A_BANK_HELD_KB_BB` | `L68-B_YAML_TOTAL_K_B` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| `SURFACE-L64A-V2` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | `L68-A_BANK_HELD_KB_BB` | `L68-B_YAML_TOTAL_K_B` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| `SURFACE-L64B-V2` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | `L68-A_BANK_HELD_KB_BB` | `L68-B_YAML_TOTAL_K_B` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |

## Audit Verdict

```text
BRANCH_SURVIVAL_AUDIT_PASS_FOR_V2_COMMENTS_AND_TABLES_SURFACES
NO_BRANCH_TRUTH_CERTIFIED
MODEL_FILE_AUTHORING_REMAINS_BLOCKED
```
