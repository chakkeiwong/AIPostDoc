# Authoring Metadata Schema v2

Date: 2026-06-11

Artifact class:

```text
non_executable_branch_preserving_candidate_surface_metadata
```

## Required Row Fields

Every future candidate-surface row must expose the following fields before any candidate file,
template, or model-shaped artifact is considered.

| field | required value type | purpose |
| --- | --- | --- |
| `candidate_surface_id` | no-run candidate-surface ID | identifies the no-run planning surface |
| `row_id` | `NRP-*` predecessor row or named successor row | keeps row lineage explicit |
| `source_authority_id` | one or more `AUTH-*` IDs | states whether the row is SW macro carrier, GK bank/QE mechanism, BGS target witness, or predecessor protocol |
| `interface_id` | one or more `IFACE-*` IDs | prevents token matching across q, rates, capital, resources, and observables |
| `break_id` | `BREAK-EQ8-001`, `BREAK-L64-001`, `BREAK-L68-001`, guard flag, or `NONE` | exposes live branch families and guards |
| `target_witness_id` | `WIT-*` ID or `NONE` | maps the row to BGS paper/YAML/code witness when relevant |
| `branch_status` | controlled vocabulary below | states whether the branch is selected, retained, unresolved, comparator, guard, or baseline |
| `diagnostic_later` | controlled diagnostic name | states what later static/runtime/source diagnostic would test the row if authorized |
| `non_claim` | one or more `NO_*` boundaries | prevents planning rows from becoming correctness/readiness claims |

## Branch Status Vocabulary

| branch_status | meaning |
| --- | --- |
| `BASELINE_SHARED` | shared SW/GK row with no active BGS branch |
| `SOURCE_FAVORED_WITH_COMPARATOR_RETAINED` | leading source-static branch exists and comparator must remain visible |
| `OFFICIAL_CODE_SUPPORTED_PLANNING_BRANCH_NOT_SOURCE_CERTIFIED` | official code supports the planning branch, but source truth is not certified |
| `PRINTED_SOURCE_HAZARD_RETAINED` | printed equation or layout hazard remains live |
| `UNRESOLVED_PLACEHOLDER_RETAINED` | unresolved placeholder branch remains live |
| `YAML_COMPARATOR_RETAINED` | YAML/code comparator branch remains live |
| `SW_EXECUTABLE_COMPARATOR_RETAINED` | SW/Pfeifer executable comparator remains live |
| `CONVENTION_GUARD_NOT_SOLVED` | scaling/parser/convention guard, not correctness evidence |
| `METHOD_RUNTIME_GUARD_NOT_SOLVED` | method/runtime layer, not economic evidence |
| `MEASUREMENT_ONLY_NO_EMPIRICAL_CLAIM` | observable/measurement row, no empirical claim |

## Required Break Records

| break_id | required branch records |
| --- | --- |
| `BREAK-EQ8-001` | `EQ8-A_BGS_SOURCE_YAML_FACTOR`; `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| `BREAK-L64-001` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| `BREAK-L68-001` | `L68-A_BANK_HELD_KB_BB`; `L68-B_YAML_TOTAL_K_B` |

## Allowed Diagnostics Later

| diagnostic_later | meaning |
| --- | --- |
| `STATIC_SOURCE_DERIVATION_RECHECK` | revisit source derivation and timing before authoring |
| `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` | static residual check only after a separate plan |
| `RUNTIME_DIAGNOSTIC_ONLY_AFTER_ENTRY_GATE` | pydsge/Dynare runtime only after a separate runtime entry gate |
| `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | bounded public source/erratum search only if branch evidence changes |
| `NO_RUNTIME_DIAGNOSTIC_FOR_MEASUREMENT_ONLY_ROW` | measurement row cannot certify economic correctness |

## Schema Verdict

```text
AUTHORING_METADATA_SCHEMA_V2_READY
ROW_METADATA_REQUIRED_BEFORE_ANY_MODEL_SHAPED_CANDIDATE_SURFACE
EXECUTABLE_SYNTAX_FORBIDDEN
```
