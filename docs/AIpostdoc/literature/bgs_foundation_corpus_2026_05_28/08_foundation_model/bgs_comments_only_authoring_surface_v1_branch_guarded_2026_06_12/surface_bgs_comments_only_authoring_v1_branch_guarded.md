# Surface: SURFACE-BGS-COMMENTS-ONLY-AUTHORING-V1-BRANCH-GUARDED

Date: 2026-06-12

## Surface Header

| field | value |
| --- | --- |
| `candidate_surface_id` | `SURFACE-BGS-COMMENTS-ONLY-AUTHORING-V1-BRANCH-GUARDED` |
| `surface_status` | `COMMENTS_AND_TABLES_ONLY_NO_RUN` |
| `execution_mode` | `VISIBLE_GATED_EXECUTION_MODE` |
| `baseline_authority` | `AUTH-SW2007-PFEIFER-MACRO`; `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS` |
| `source_authoring_control` | `bgs_branch_preserving_no_run_candidate_authoring_2026_06_11` |
| `readiness_docket` | `bgs_comments_only_authoring_readiness_docket_2026_06_12` |
| `primary_line64_for_planning` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` |
| `primary_line64_status` | `FIRST_EXPANSION_BRANCH_PLANNING_LEADING_NOT_SOURCE_CERTIFIED` |
| `retained_line64` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| `primary_line68_for_planning` | `L68-A_BANK_HELD_KB_BB` |
| `retained_line68` | `L68-B_YAML_TOTAL_K_B` |
| `primary_eq8_for_planning` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` |
| `retained_eq8` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| `guard_flags` | `CBL_EXECUTABLE_CONVENTION_FLAG`; `OBC_ZLB_NO_RUN_GUARD`; `QE_OBSERVABLE_MEASUREMENT_FLAG`; `YAML_AS_TARGET_WITNESS_NOT_ORACLE`; `RUNTIME_NO_RUN_BOUNDARY` |
| `authoring_status` | `NOT_AUTHORIZED_TO_CREATE_EXECUTABLE_MODEL_FILE` |
| `runtime_status` | `NOT_AUTHORIZED_TO_RUN` |

## Reader Interpretation

This surface is a planning object. It lets a reader inspect what a future model-authoring attempt
would need to preserve. It is not a model file, not executable pseudo-code, and not a claim that the
BGS model has been reconstructed correctly.

The purpose is to keep the historical-forensic uncertainty visible in one place:

```text
canonical SW/GK carrier
-> BGS target witnesses
-> branch families
-> guard families
-> later diagnostics only after separate authorization
```

## One-Screen Decision Summary

| PI question | current answer |
| --- | --- |
| What is selected for first planning? | Use `L64-A`, `L68-A`, and `EQ8-A` as planning-leading branches only. |
| What uncertainty must remain live? | `L64-B`, `L64-C`, `L68-B`, and `EQ8-B` remain explicit retained branches or comparators. |
| What guard layer blocks model/runtime claims? | `CBL`, `OBC/ZLB`, `QE observable`, `YAML witness-not-oracle`, and runtime no-run guards remain unresolved. |
| What is the next scientific gate? | Prioritize a source/guard disposition gate, especially L64 C.75 source truth and CBL/OBC guard disposition. |
| What would be dangerous now? | Creating a `.mod`, editing YAML, running pydsge/Dynare, or calling any branch the corrected BGS model. |

## Why The Branches And Guards Matter

| item | why it matters | consequence if deleted or promoted |
| --- | --- | --- |
| `L64-A` | official-code/Euler/timing-supported planning branch | overclaiming it as truth would hide the printed C.75 conflict |
| `L64-B` | printed C.75 positive-sign stress branch | deleting it would erase the source witness that keeps C.75 unresolved |
| `L64-C` | unresolved sign/timing fallback | deleting it would force a singleton model before source adjudication |
| `L68-B` | YAML total-capital comparator | deleting it would hide the source/code asset-base fork |
| `EQ8-B` | SW/Pfeifer executable comparator | deleting it would detach the BGS reconstruction from the closest executable baseline |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | liquidity/scaling convention may affect executable interpretation | treating it as solved would make no-run metadata look like model readiness |
| `OBC_ZLB_NO_RUN_GUARD` | constrained-rate semantics are method/runtime dependent | promoting it would fake runtime validation |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | QE/observable rows are measurement-facing | promoting it would fake empirical replication |
| `YAML_AS_TARGET_WITNESS_NOT_ORACLE` | YAML is a target/code witness, not a conceptual baseline | treating YAML as oracle would collapse historical forensics into code imitation |
| `RUNTIME_NO_RUN_BOUNDARY` | no parser/solver/runtime check has been authorized | hiding it would make a planning surface look executable |

## Prioritized Next-Gate Recommendation

The next scientific gate should not be `.mod` authoring. The next no-runtime gate should decide
which unresolved blocker is most valuable to reduce before any model-file entry gate:

1. `SOURCE_TRUTH_OR_ERRATUM_GATE_FOR_L64_C75`: adjudicate whether any public source, erratum,
   source-generation record, or author-code witness changes the C.75 sign status.
2. `CBL_OBC_QE_GUARD_DISPOSITION_PLAN`: decide whether CBL/OBC/QE guards need separate source
   notes, no-run certificates, or later runtime-entry prerequisites.
3. `LOCAL_OR_CLAUDE_REVIEW_OF_SURFACE_V1`: review this surface as a control artifact if a fresh
   reviewer is available and disclosure is approved.

None of these gates authorizes `.mod`, YAML edits, pydsge/Dynare runtime, branch truth, or BGS
correctness.

## Branch Vector

| branch family | selected planning branch | retained alternatives | surface rule |
| --- | --- | --- | --- |
| `BREAK-L64-001` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` | L64A may organize the first planning surface, but L64B/L64C must stay visible in all L64-dependent rows |
| `BREAK-L68-001` | `L68-A_BANK_HELD_KB_BB` | `L68-B_YAML_TOTAL_K_B` | L68B remains a YAML comparator, not a deleted branch |
| `BREAK-EQ8-001` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8-B_SW_PFEIFER_NO_FACTOR` | EQ8B remains the SW/Pfeifer executable comparator |

## Guard Vector

| guard | affected row families | surface rule |
| --- | --- | --- |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | incentive constraint, old-bank timing, liquidity convention rows | keep separate from L64 timing; do not treat as solved |
| `OBC_ZLB_NO_RUN_GUARD` | nominal frictions, constrained-rate method, relevant QE/observable rows | method/runtime guard only; no runtime semantics claimed |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | QE, observable, and measurement rows | measurement-only; no empirical replication claim |
| `YAML_AS_TARGET_WITNESS_NOT_ORACLE` | all BGS target-witness rows | YAML support is witness support, not conceptual baseline truth |
| `RUNTIME_NO_RUN_BOUNDARY` | all rows with later diagnostics | no runtime diagnostic is authorized inside this surface |

## Row-Family Authoring Payload

| row family | row ids | source_authority_id | interface_id | break_or_guard_id | target_witness_id | branch_status | diagnostic_later | non_claim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| macro production and capital services | `NRP-001`; `NRP-006`; `NRP-007` | `AUTH-SW2007-PFEIFER-MACRO` | `IFACE-CAPITAL`; `IFACE-RESOURCE-OBS` | `NONE` | `NONE` | `BASELINE_SHARED` | `STATIC_SOURCE_DERIVATION_RECHECK` | `NO_SINGLETON_BGS_MODEL` |
| investment, q, and risky capital return | `NRP-002`; `NRP-003` | `AUTH-SW2007-PFEIFER-MACRO`; `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-SW-GK-INTERFACE` | `IFACE-Q-ASSET`; `IFACE-RATES` | `NONE` | `NONE` | `BASELINE_SHARED` | `STATIC_SOURCE_DERIVATION_RECHECK` | `NO_EXECUTABLE_BGS_MOD` |
| households and direct holdings | `NRP-004`; `NRP-005`; `NRP-020` | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-SW-GK-INTERFACE` | `IFACE-CAPITAL`; `IFACE-Q-ASSET` | `NONE` | `NONE` | `BASELINE_SHARED` | `STATIC_SOURCE_DERIVATION_RECHECK` | `NO_BGS_CORRECTNESS` |
| nominal frictions and macro carrier | `NRP-008`; `NRP-018`; `NRP-019`; `NRP-021`; `NRP-026` | `AUTH-SW2007-PFEIFER-MACRO`; `AUTH-BGS-PAPER-YAML-WITNESS` | `IFACE-RATES`; `IFACE-RESOURCE-OBS` | `OBC_ZLB_NO_RUN_GUARD` where relevant | `WIT-BGS-OBC` where relevant | `BASELINE_SHARED`; `METHOD_RUNTIME_GUARD_NOT_SOLVED` | `RUNTIME_DIAGNOSTIC_ONLY_AFTER_ENTRY_GATE` | `NO_DYNARE_RUNTIME_VALIDATION`; `NO_PYDSGE_RUNTIME_VALIDATION` |
| capital-law break | `NRP-009` | `AUTH-SW2007-PFEIFER-MACRO`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-ROWPLAN-V1` | `IFACE-CAPITAL`; `IFACE-BREAKS` | `BREAK-EQ8-001` | `WIT-BGS-EQ8-PAPER-YAML` | `EQ8-A_SOURCE_YAML_PLANNING_BRANCH`; retain `EQ8-B_SW_PFEIFER_NO_FACTOR` | `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` | `NO_CORRECTED_BGS_MODEL`; `NO_EXECUTABLE_BGS_MOD` |
| deposit rate and bank funding | `NRP-010` | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-SW-GK-INTERFACE` | `IFACE-RATES` | `NONE` | `NONE` | `BASELINE_SHARED` | `STATIC_SOURCE_DERIVATION_RECHECK` | `NO_BGS_CORRECTNESS` |
| incentive constraint and liquidity convention | `NRP-011`; `NRP-016`; `NRP-024`; `NRP-025`; `NRP-029` | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS` | `IFACE-CAPITAL`; `IFACE-RESOURCE-OBS`; `IFACE-BREAKS` | `CBL_EXECUTABLE_CONVENTION_FLAG` | `WIT-BGS-CBL` | `CONVENTION_GUARD_NOT_SOLVED` | `STATIC_SOURCE_DERIVATION_RECHECK` | `NO_EXECUTABLE_BGS_MOD`; `NO_EMPIRICAL_REPLICATION` |
| SDF-dependent shadow values | `NRP-012`; `NRP-013`; `NRP-014` | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-Q-ASSET`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64` | `L64-A_PLANNING_LEADING_NOT_SOURCE_CERTIFIED`; retain `L64-B`; retain `L64-C` | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_SINGLETON_BGS_MODEL`; `NO_CORRECTED_BGS_MODEL` |
| banker SDF branch rows | `NRP-015A`; `NRP-015B`; `NRP-015C` | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64` | `L64-A` planning branch; `L64-B` printed stress; `L64-C` fallback | `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS`; `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| new-bankers asset-base break | `NRP-017A`; `NRP-017B` | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-ROWPLAN-V1` | `IFACE-CAPITAL`; `IFACE-BREAKS` | `BREAK-L68-001` | `WIT-BGS-L68-C77-YAML68` | `L68-A_SOURCE_FAVORED_WITH_COMPARATOR_RETAINED`; retain `L68-B` | `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` | `NO_YAML_EDIT_AUTHORIZED`; `NO_CORRECTED_BGS_MODEL` |
| QE, observables, and measurement | `NRP-022`; `NRP-023`; `NRP-027`; `NRP-029` | `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-SW-GK-INTERFACE` | `IFACE-RESOURCE-OBS` | `QE_OBSERVABLE_MEASUREMENT_FLAG`; `OBC_ZLB_NO_RUN_GUARD` where relevant | `WIT-BGS-QE-OBS`; `WIT-BGS-OBC` where relevant | `MEASUREMENT_ONLY_NO_EMPIRICAL_CLAIM`; `METHOD_RUNTIME_GUARD_NOT_SOLVED` | `NO_RUNTIME_DIAGNOSTIC_FOR_MEASUREMENT_ONLY_ROW`; `RUNTIME_DIAGNOSTIC_ONLY_AFTER_ENTRY_GATE` | `NO_EMPIRICAL_REPLICATION`; `NO_PRODUCT_CAPABILITY_CLAIM` |
| constrained-rate method row | `NRP-028` | `AUTH-BGS-PAPER-YAML-WITNESS` | `IFACE-RATES`; `IFACE-RESOURCE-OBS` | `OBC_ZLB_NO_RUN_GUARD` | `WIT-BGS-OBC` | `METHOD_RUNTIME_GUARD_NOT_SOLVED` | `RUNTIME_DIAGNOSTIC_ONLY_AFTER_ENTRY_GATE` | `NO_DYNARE_RUNTIME_VALIDATION`; `NO_PYDSGE_RUNTIME_VALIDATION` |

## Later Diagnostic Map

| diagnostic | allowed only after | cannot conclude here |
| --- | --- | --- |
| `STATIC_SOURCE_DERIVATION_RECHECK` | separate source-derivation plan | BGS truth |
| `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` | separate static diagnostic plan | executable readiness |
| `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | bounded public/source search plan | source absence proof |
| `RUNTIME_DIAGNOSTIC_ONLY_AFTER_ENTRY_GATE` | separate runtime/model-file entry gate | runtime readiness |
| `NO_RUNTIME_DIAGNOSTIC_FOR_MEASUREMENT_ONLY_ROW` | no runtime diagnostic for measurement-only rows | empirical replication |

## Surface Verdict

```text
SURFACE_BGS_COMMENTS_ONLY_AUTHORING_V1_BRANCH_GUARDED_CREATED
COMMENTS_AND_TABLES_ONLY_NO_RUN
FULL_BRANCH_VECTOR_VISIBLE
FULL_GUARD_VECTOR_VISIBLE
NOT_READY_FOR_CANDIDATE_MODEL_FILE
NOT_READY_FOR_RUNTIME
```
