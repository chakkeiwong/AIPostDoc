# Branch Preservation Entry Check

Date: 2026-06-12

## Decision Rule

The gate may pass only if it preserves every live branch from the precondition package and requires
branch metadata on every affected future row family.

## Branch Portfolio

| branch family | live branch | entry status | future affected rows |
| --- | --- | --- | --- |
| `BREAK-L64-001` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | planning-leading only, not truth-certified | banker SDF, shadow-value rows, SDF-dependent spread rows |
| `BREAK-L64-001` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | retained printed-source stress branch | banker SDF, shadow-value rows, SDF-dependent spread rows |
| `BREAK-L64-001` | `L64-C_C75_IDENTITY_TIMING_HAZARD` | retained unresolved fallback boundary | banker SDF, shadow-value rows, SDF-dependent spread rows |
| `BREAK-L68-001` | `L68-A_BANK_HELD_KB_BB` | source-favored branch | new-bankers net-worth rows |
| `BREAK-L68-001` | `L68-B_YAML_TOTAL_K_B` | YAML comparator branch | new-bankers net-worth rows |
| `BREAK-EQ8-001` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | BGS source/YAML favored branch | capital-law rows |
| `BREAK-EQ8-001` | `EQ8-B_SW_PFEIFER_NO_FACTOR` | SW/Pfeifer executable comparator | capital-law rows |

## Future Row Metadata Requirement

Every affected future authoring surface or model-file plan must expose:

```text
source_authority_id
interface_id
break_or_guard_id
target_witness_id
branch_status
diagnostic_later
non_claim
```

## Entry Verdict

```text
FEG-001_PASS_BRANCH_PORTFOLIO_PRESERVED
NO_BRANCH_TRUTH_CERTIFIED
NO_SINGLETON_BGS_MODEL
```

