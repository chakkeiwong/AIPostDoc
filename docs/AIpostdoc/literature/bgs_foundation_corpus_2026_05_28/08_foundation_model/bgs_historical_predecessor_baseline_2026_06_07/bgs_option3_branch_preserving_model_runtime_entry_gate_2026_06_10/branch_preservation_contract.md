# Branch Preservation Contract For Option 3

Date: 2026-06-10

Artifact class:

```text
option3_branch_preservation_contract
```

## Mandatory Branch Vector

| branch family | primary / selected for planning | mandatory retained branch or flag | reason |
| --- | --- | --- | --- |
| line 64 / C.75 | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | official public YAML strengthens negative branch; printed C.75 and unresolved source/timing hazard remain |
| line 68 / C.77 | `L68-A_BANK_HELD_KB_BB` | `L68-B_YAML_TOTAL_K_B` | source-static branch favored; YAML comparator retained |
| EQ8 capital law | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8-B_SW_PFEIFER_NO_FACTOR` | BGS target source/YAML branch favored; SW/Pfeifer executable comparator retained |
| liquidity | `CBL_EXECUTABLE_CONVENTION_FLAG` | N/A | source-static meaning is mapped; executable/parser scale unresolved |
| OBC/ZLB | `OBC_ZLB_NO_RUN_GUARD` | N/A | method/runtime semantics cannot become economic evidence |
| QE/observables | `QE_OBSERVABLE_MEASUREMENT_FLAG` | N/A | measurement rows do not certify empirical replication |

## Required Metadata In Any Future Candidate Artifact

Any future `.mod`, YAML variant, pydsge file, or executable-looking artifact must include, before
review:

```text
candidate_id
row_plan_version
source_anchor_map
selected_L64_branch
retained_L64_branches
selected_L68_branch
retained_L68_branches
selected_EQ8_branch
retained_EQ8_branches
guard_flags
blocked_actions
non_claims
review_status
runtime_status
```

## Line-64 Rule

Runtime success, parser success, or residual success cannot adjudicate C.75. At most, runtime can
test whether a named branch parses or produces diagnostics under a stated runtime contract.

## Contract Verdict

```text
L64_A_PRIMARY_FOR_PLANNING_ONLY
L64_B_AND_L64_C_MANDATORY_RETAINED
NO_RUNTIME_AS_SIGN_ADJUDICATION
```

