# Branch Preservation Contract

Date: 2026-06-12

## Contract

Any future BGS model-file entry gate must preserve the live branch portfolio before it may discuss
syntax, parser behavior, or runtime execution.

## Required Branch Rows

| branch family | planning branch | retained branch or comparator | future row-family requirement |
| --- | --- | --- | --- |
| `BREAK-L64-001` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | all SDF, shadow-value, and banker-SDF rows must expose L64 branch status |
| `BREAK-L68-001` | `L68-A_BANK_HELD_KB_BB` | `L68-B_YAML_TOTAL_K_B` | new-bankers net-worth rows must expose selected and comparator asset-base status |
| `BREAK-EQ8-001` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8-B_SW_PFEIFER_NO_FACTOR` | capital-law rows must expose BGS source/YAML branch and SW/Pfeifer comparator |

## Required Row Metadata

Every affected future row must expose:

```text
source_authority_id
interface_id
break_or_guard_id
target_witness_id
branch_status
diagnostic_later
non_claim
```

## Fail-Closed Rule

If any live branch disappears, the future entry gate fails closed as:

```text
branch_portfolio_collapsed_before_entry
```

This failure requires same-artifact repair, not runtime debugging.
