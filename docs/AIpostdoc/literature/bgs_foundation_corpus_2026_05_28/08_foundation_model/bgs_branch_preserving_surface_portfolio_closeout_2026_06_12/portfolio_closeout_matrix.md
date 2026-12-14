# Portfolio Closeout Matrix

Date: 2026-06-12

## Question

Does the current surface portfolio preserve the live BGS reconstruction uncertainty well enough to
support a future comments-only authoring-readiness docket?

## Closeout Matrix

| item | current status | closeout verdict | future docket requirement |
| --- | --- | --- | --- |
| `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | first-expansion planning branch after dependency propagation | `CARRY_FORWARD_AS_PLANNING_LEADING_NOT_SOURCE_CERTIFIED` | must remain labeled planning-only |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | dependency-annotated printed-source stress branch | `CARRY_FORWARD_AS_RETAINED_STRESS_BRANCH` | must remain visible wherever L64A is selected |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | dependency-annotated unresolved fallback boundary | `CARRY_FORWARD_AS_FALLBACK_BRANCH` | must remain available if sign certification is requested |
| `L68-A_BANK_HELD_KB_BB` | source-favored planning branch | `CARRY_FORWARD_WITH_L68B_COMPARATOR` | cannot delete YAML comparator |
| `L68-B_YAML_TOTAL_K_B` | retained YAML comparator | `CARRY_FORWARD_AS_COMPARATOR` | must be listed in future header and row metadata |
| `EQ8-A_BGS_SOURCE_YAML_FACTOR` | source/YAML planning branch | `CARRY_FORWARD_WITH_SW_COMPARATOR` | cannot delete SW/Pfeifer comparator |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | retained SW/Pfeifer executable comparator | `CARRY_FORWARD_AS_EXECUTABLE_BASELINE_COMPARATOR` | must remain a comparator, not a BGS bug claim |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | unresolved liquidity/scaling convention guard | `ELEVATE_TO_EXPLICIT_GUARD_ROW` | must not be merged into L64 timing or treated as solved |
| `OBC_ZLB_NO_RUN_GUARD` | unresolved method/runtime guard | `ELEVATE_TO_EXPLICIT_GUARD_ROW` | future docket must state no OBC/ZLB runtime semantics |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | measurement-only observable guard | `ELEVATE_TO_EXPLICIT_GUARD_ROW` | future docket must avoid empirical/QE measurement claims |

## Portfolio Sufficiency

The line-64 branch family is now balanced for no-runtime planning because all three retained L64
surfaces have dependency annotations. That is sufficient for a future comments-only
authoring-readiness docket.

It is not sufficient for a candidate model file, YAML edit, pydsge/Dynare run, or executable
readiness claim. The guard rows are not solved; they are made more visible.

## Closeout Verdict

```text
L64_PORTFOLIO_BALANCED_FOR_NO_RUNTIME_AUTHORING_READINESS_DISCUSSION
L68_EQ8_COMPARATORS_RETAINED
CBL_OBC_QE_GUARDS_REQUIRE_EXPLICIT_DOCKET_ROWS
NOT_READY_FOR_MODEL_FILE_OR_RUNTIME
```
