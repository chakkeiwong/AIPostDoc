# Branch Portfolio Authoring Contract

Date: 2026-06-13

## Contract

A future first-drafting package may use one planning-leading branch vector only if all retained
branches and comparators survive in sidecars.

## First-Draft Branch Vector

| family | first-draft planning branch | retained sidecar branch | status |
| --- | --- | --- | --- |
| L64 / C.75 banker SDF | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | planning-leading, not source-certified |
| L68 / C.77 entrant asset base | `L68-A_BANK_HELD_KB_BB` | `L68-B_YAML_TOTAL_K_B` | source-favored with YAML comparator retained |
| EQ8 / capital law | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8-B_SW_PFEIFER_NO_FACTOR` | BGS source/YAML favored with SW executable comparator retained |

## Required Future Sidecar Metadata

Every sidecar row must expose:

```text
source_authority_id
interface_id
break_or_guard_id
target_witness_id
branch_status
diagnostic_later
non_claim
```

## Future Authoring Vetoes

```text
branch_sidecar_missing
L64A_called_corrected_model
L64B_L64C_deleted
L68B_deleted
EQ8B_deleted
branch_truth_claim_from_authoring
```

## Contract Verdict

```text
BRANCH_PORTFOLIO_AUTHORING_CONTRACT_READY
FIRST_DRAFT_BRANCH_VECTOR_ALLOWED_ONLY_WITH_RETAINED_BRANCH_SIDECARS
```

