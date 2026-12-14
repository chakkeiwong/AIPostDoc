# Candidate Surface: SURFACE-L64B-V3-STRESS-DEPENDENCY-ANNOTATED

Date: 2026-06-12

## Header

| field | value |
| --- | --- |
| `candidate_surface_id` | `BGS-NR-SURFACE-20260612-L64B-STRESS-DEPENDENCY-ANNOTATED-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` |
| `surface_label` | `SURFACE-L64B-V3-STRESS-DEPENDENCY-ANNOTATED` |
| `surface_status` | `COMMENTS_AND_TABLES_ONLY_NO_RUN` |
| `predecessor_surface` | `SURFACE-L64B-V2` |
| `dependency_package` | `bgs_l64a_sdf_dependency_propagation_2026_06_12` |
| `selected_line64` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` |
| `selected_line64_status` | `PRINTED_SOURCE_STRESS_BRANCH_RETAINED_NOT_CERTIFIED` |
| `retained_line64` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| `selected_line68` | `L68-A_BANK_HELD_KB_BB` |
| `retained_line68` | `L68-B_YAML_TOTAL_K_B` |
| `selected_eq8` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` |
| `retained_eq8` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| `guard_flags` | `CBL_EXECUTABLE_CONVENTION_FLAG`; `OBC_ZLB_NO_RUN_GUARD`; `QE_OBSERVABLE_MEASUREMENT_FLAG` |
| `authoring_status` | `NOT_AUTHORIZED_TO_CREATE_EXECUTABLE_MODEL_FILE` |
| `runtime_status` | `NOT_AUTHORIZED_TO_RUN` |

## Interpretation

This surface keeps the printed-positive C.75 branch inspectable. Dependency propagation stresses
L64B because shifting the positive sign into `omeg(+1)` removes the simple timing-complement pattern
that supports L64A in `NRP-014`. That stress does not eliminate L64B because the visible C.75
positive witness remains a source witness.

## Surface-Specific Row Metadata

| row_id | row_family | source_authority_id | interface_id | break_id | target_witness_id | branch_status | dependency_annotation | diagnostic_later | non_claim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `NRP-012` | shadow value of capital assets | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-Q-ASSET`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64B-STRESS-NRP012` | `L64-B_PRINTED_SOURCE_STRESS_RETAINED`; retain `L64-A` and `L64-C` | shifted L64B makes `omeg(+1)` carry positive `rd_t`; direct row still contains current deposit-cost term | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-013` | shadow value of long bonds | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-Q-ASSET`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64B-STRESS-NRP013` | `L64-B_PRINTED_SOURCE_STRESS_RETAINED`; retain `L64-A` and `L64-C` | same stress channel as NRP-012 for long bonds | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-014` | shadow value of net worth | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64B-STRESS-NRP014` | `L64-B_PRINTED_SOURCE_STRESS_RETAINED`; retain `L64-A` and `L64-C` | `nu_n = omeg(+1)+rd` would combine direct current `rd_t` with positive shifted SDF `rd_t`, so L64B loses L64A's complement pattern | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-015A` | banker SDF, official-code-supported negative branch | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64A-BRACKET-REDERIVED` | `OFFICIAL_CODE_SUPPORTED_PLANNING_BRANCH_NOT_SOURCE_CERTIFIED`; retained, not selected | retained comparator; dependency package favors it for first expansion but not truth | `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BRANCH_TRUTH_CERTIFIED`; `NO_CORRECTED_BGS_MODEL` |
| `NRP-015B` | banker SDF, printed-positive branch | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64B-STRESS-20260612` | `SELECTED_PRINTED_SOURCE_STRESS_BRANCH_NOT_CERTIFIED` | bracket term shared; deposit Euler reconstruction conflicts with positive sign, but printed C.75 keeps branch live | `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BRANCH_TRUTH_CERTIFIED`; `NO_CORRECTED_BGS_MODEL` |
| `NRP-015C` | banker SDF, unresolved placeholder branch | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64C-FALLBACK-20260612` | `UNRESOLVED_PLACEHOLDER_RETAINED`; retained, not selected | fallback remains available if neither sign can be carried safely | `STATIC_SOURCE_DERIVATION_RECHECK` | `NO_BRANCH_TRUTH_CERTIFIED`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-016` | old-bank net-worth law and timing context | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-CAPITAL`; `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001`; `CBL_EXECUTABLE_CONVENTION_FLAG` | `WIT-BGS-L64-C75-YAML64`; `WIT-BGS-CBL`; `PKG-L64A-DEP-NRP016` | `DEPOSIT_TIMING_SUPPORTS_LAG_CONTEXT_BUT_NOT_POSITIVE_SIGN`; retain `L64-A`/`L64-C`; CBL unresolved | old-bank law supports lagged deposit timing; it does not by itself justify the positive SDF sign | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_EXECUTABLE_BGS_MOD`; `NO_EMPIRICAL_REPLICATION` |

## Surface Verdict

```text
SURFACE_L64B_V3_STRESS_DEPENDENCY_ANNOTATED_CREATED_AS_COMMENTS_AND_TABLES_ONLY
L64B_RETAINED_AS_PRINTED_SOURCE_STRESS_NOT_CERTIFIED
L64A_AND_L64C_RETAINED
MODEL_FILE_AUTHORING_NOT_AUTHORIZED
RUNTIME_NOT_AUTHORIZED
```
