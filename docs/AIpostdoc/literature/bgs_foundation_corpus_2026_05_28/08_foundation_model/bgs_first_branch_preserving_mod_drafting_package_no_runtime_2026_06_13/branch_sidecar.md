# Branch Sidecar

Date: 2026-06-13

Primary draft:

```text
bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

## Status Header

```text
authoring_status = FIRST_DRAFT_ONLY
runtime_status = NOT_AUTHORIZED_TO_RUN
yaml_status = TARGET_WITNESS_NOT_ORACLE
branch_truth_status = NOT_CERTIFIED
empirical_status = NO_DATA_OR_LIKELIHOOD_CLAIM
```

## Active Planning Branch Vector

| branch family | active planning branch in first draft | status | draft location | why allowed now |
| --- | --- | --- | --- | --- |
| `BREAK-L64-001` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `PLANNING_LEADING_NOT_SOURCE_CERTIFIED` | `NRP-015A` banker SDF equation | official-code/YAML/Euler/timing evidence supports a first branch to draft, but printed C.75 remains live |
| `BREAK-L68-001` | `L68-A_BANK_HELD_KB_BB` | `SOURCE_STATIC_FAVORED_FOR_PLANNING_ONLY` | `NRP-017A` new-bankers net worth equation | C.25/C.77 source-static evidence favors bank-held entrant asset bases |
| `BREAK-EQ8-001` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `SOURCE_YAML_FAVORED_FOR_BGS_TARGET_PLANNING_ONLY` | `NRP-009` sticky/flex capital accumulation equations | BGS C.59 and YAML lines 45/104 include the factor |

## Retained Branches And Comparators

| retained branch | status | retained evidence | future diagnostic | veto if deleted |
| --- | --- | --- | --- | --- |
| `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | `RETAINED_PRINTED_SOURCE_STRESS_BRANCH` | rendered C.75 positive-sign witness; no local TeX/source adjudication | source/erratum or branch stress diagnostic | `line64_branch_portfolio_missing` |
| `L64-C_C75_IDENTITY_TIMING_HAZARD` | `RETAINED_UNRESOLVED_FALLBACK_BRANCH` | timing/sign ambiguity and source-absence certificate | source-truth adjudication or fallback stress diagnostic | `line64_branch_portfolio_missing` |
| `L68-B_YAML_TOTAL_K_B` | `RETAINED_YAML_COMPARATOR` | YAML line 68 total `k(-1), b(-1)` form | static residual and source-generation diagnostic | `line68_comparator_missing` |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | `RETAINED_SW_EXECUTABLE_COMPARATOR` | SW/Pfeifer executable macro comparator without factor | BGS-vs-SW residual and code-alignment diagnostic | `eq8_comparator_missing` |

## Branch Non-Claims

```text
NO_BRANCH_TRUTH_CERTIFIED
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_YAML_BUG_CLAIM
NO_SW_CODE_BUG_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
```

## Branch Correctness Boundary

This sidecar can support only:

```text
C1_SOURCE_ROW_BRANCH_FIDELITY
```

It cannot support parser, residual, economic, OBC/ZLB, measurement, empirical, or corrected-model
claims.
