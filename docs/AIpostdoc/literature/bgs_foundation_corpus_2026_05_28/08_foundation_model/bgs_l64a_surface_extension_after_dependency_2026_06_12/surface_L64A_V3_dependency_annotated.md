# Candidate Surface: SURFACE-L64A-V3-DEPENDENCY-ANNOTATED

Date: 2026-06-12

## Header

| field | value |
| --- | --- |
| `candidate_surface_id` | `BGS-NR-SURFACE-20260612-L64A-DEPENDENCY-ANNOTATED-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` |
| `surface_label` | `SURFACE-L64A-V3-DEPENDENCY-ANNOTATED` |
| `surface_status` | `COMMENTS_AND_TABLES_ONLY_NO_RUN` |
| `predecessor_surface` | `SURFACE-L64A-V2` |
| `dependency_package` | `bgs_l64a_sdf_dependency_propagation_2026_06_12` |
| `selected_line64` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` |
| `selected_line64_status` | `FIRST_EXPANSION_BRANCH_PLANNING_LEADING_NOT_SOURCE_CERTIFIED` |
| `retained_line64` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| `selected_line68` | `L68-A_BANK_HELD_KB_BB` |
| `retained_line68` | `L68-B_YAML_TOTAL_K_B` |
| `selected_eq8` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` |
| `retained_eq8` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| `guard_flags` | `CBL_EXECUTABLE_CONVENTION_FLAG`; `OBC_ZLB_NO_RUN_GUARD`; `QE_OBSERVABLE_MEASUREMENT_FLAG` |
| `authoring_status` | `NOT_AUTHORIZED_TO_CREATE_EXECUTABLE_MODEL_FILE` |
| `runtime_status` | `NOT_AUTHORIZED_TO_RUN` |

## Interpretation

`SURFACE-L64A-V3-DEPENDENCY-ANNOTATED` is the current best no-runtime planning surface for the
first L64 expansion branch. It differs from V2 in one important way: every L64A-dependent row now
cites the dependency package that re-derived the continuation-bracket term and propagated L64A
through `NRP-012` to `NRP-016`.

This surface still does not certify L64A as true. It says L64A is the best first branch to expand
because it is coherent with the deposit Euler reconstruction, the bracket derivation, adjacent SDF
timing, old-bank repayment timing, and official/local YAML. The printed-positive C.75 witness still
keeps L64B alive; the source-generation gap keeps L64C alive.

## Surface-Specific Row Metadata

| row_id | row_family | source_authority_id | interface_id | break_id | target_witness_id | branch_status | dependency_annotation | diagnostic_later | non_claim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `NRP-009` | capital-law break | `AUTH-SW2007-PFEIFER-MACRO`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-ROWPLAN-V1` | `IFACE-CAPITAL`; `IFACE-BREAKS` | `BREAK-EQ8-001` | `WIT-BGS-EQ8-PAPER-YAML` | `SOURCE_FAVORED_WITH_COMPARATOR_RETAINED`; retain `EQ8-B_SW_PFEIFER_NO_FACTOR` | unchanged by L64A dependency package | `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` | `NO_CORRECTED_BGS_MODEL`; `NO_EXECUTABLE_BGS_MOD` |
| `NRP-012` | shadow value of capital assets | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-Q-ASSET`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64A-DEP-NRP012` | `L64-A_PLANNING_LEADING_NOT_SOURCE_CERTIFIED`; retain `L64-B` and `L64-C` | `omeg(+1)` inherits shifted L64A; current `rd_t` is coherent with forward payoff timing | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-013` | shadow value of long bonds | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-Q-ASSET`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64A-DEP-NRP013` | `L64-A_PLANNING_LEADING_NOT_SOURCE_CERTIFIED`; retain `L64-B` and `L64-C` | same shifted-SDF dependency as NRP-012 for the long-bond return FOC | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-014` | shadow value of net worth | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64A-DEP-NRP014` | `L64-A_PLANNING_LEADING_NOT_SOURCE_CERTIFIED`; retain `L64-B` and `L64-C` | current `rd_t` in C.37/YAML line 62 is compatible with `rd(-1)` inside current Omega because NRP-014 uses `omeg(+1)` | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-015A` | banker SDF, official-code-supported negative branch | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64A-BRACKET-REDERIVED` | `SELECTED_FIRST_EXPANSION_BRANCH_PLANNING_LEADING_NOT_SOURCE_CERTIFIED` | continuation bracket re-derived as `theta*NU_N*((1+MU)*nu_n + MU*mu)`; Euler piece gives `-rd(-1)*OM` | `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS`; `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` | `NO_BRANCH_TRUTH_CERTIFIED`; `NO_CORRECTED_BGS_MODEL` |
| `NRP-015B` | banker SDF, printed-positive branch | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64B-STRESS-20260612` | `PRINTED_SOURCE_HAZARD_RETAINED`; retained, not selected | dependency package finds L64B stressed by C.35/C.36/C.37 timing but not eliminated | `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BRANCH_TRUTH_CERTIFIED`; `NO_CORRECTED_BGS_MODEL` |
| `NRP-015C` | banker SDF, unresolved placeholder branch | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64C-FALLBACK-20260612` | `UNRESOLVED_PLACEHOLDER_RETAINED`; retained, not selected | fallback remains required because no source-generation/erratum evidence adjudicates C.75 | `STATIC_SOURCE_DERIVATION_RECHECK` | `NO_BRANCH_TRUTH_CERTIFIED`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-016` | old-bank net-worth law and timing context | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-CAPITAL`; `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001`; `CBL_EXECUTABLE_CONVENTION_FLAG` | `WIT-BGS-L64-C75-YAML64`; `WIT-BGS-CBL`; `PKG-L64A-DEP-NRP016` | `L64-A_TIMING_CONSISTENT_WITH_SEPARATE_CBL_FLAG`; retain `L64-B`/`L64-C`; CBL unresolved | old-bank deposit repayment uses lagged `rd(-1)` and supports L64A timing, but liquidity scaling remains a separate executable convention flag | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_EXECUTABLE_BGS_MOD`; `NO_EMPIRICAL_REPLICATION` |
| `NRP-017A` | new-bankers net worth, bank-held asset base | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-ROWPLAN-V1` | `IFACE-CAPITAL`; `IFACE-BREAKS` | `BREAK-L68-001` | `WIT-BGS-L68-C77-YAML68` | `SOURCE_FAVORED_WITH_COMPARATOR_RETAINED`; selected `L68-A`, retain `L68-B` | unchanged by L64A dependency package | `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` | `NO_YAML_EDIT_AUTHORIZED`; `NO_CORRECTED_BGS_MODEL` |
| `NRP-017B` | new-bankers net worth, YAML total-asset base | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-ROWPLAN-V1` | `IFACE-CAPITAL`; `IFACE-BREAKS` | `BREAK-L68-001` | `WIT-BGS-L68-C77-YAML68` | `YAML_COMPARATOR_RETAINED`; retained, not selected | unchanged by L64A dependency package | `STATIC_ROW_RESIDUAL_DIAGNOSTIC_IF_AUTHORIZED` | `NO_YAML_EDIT_AUTHORIZED`; `NO_CORRECTED_BGS_MODEL` |

## Surface Verdict

```text
SURFACE_L64A_V3_DEPENDENCY_ANNOTATED_CREATED_AS_COMMENTS_AND_TABLES_ONLY
L64A_REMAINS_FIRST_EXPANSION_PLANNING_BRANCH_NOT_SOURCE_CERTIFIED
L64B_AND_L64C_RETAINED
MODEL_FILE_AUTHORING_NOT_AUTHORIZED
RUNTIME_NOT_AUTHORIZED
```
