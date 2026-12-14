# Candidate Surface: SURFACE-BASE-C-V3-FALLBACK-DEPENDENCY-ANNOTATED

Date: 2026-06-12

## Header

| field | value |
| --- | --- |
| `candidate_surface_id` | `BGS-NR-SURFACE-20260612-L64C-FALLBACK-DEPENDENCY-ANNOTATED-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG` |
| `surface_label` | `SURFACE-BASE-C-V3-FALLBACK-DEPENDENCY-ANNOTATED` |
| `surface_status` | `COMMENTS_AND_TABLES_ONLY_NO_RUN` |
| `predecessor_surface` | `SURFACE-BASE-C-V2` |
| `dependency_package` | `bgs_l64a_sdf_dependency_propagation_2026_06_12` |
| `selected_line64` | `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| `selected_line64_status` | `UNRESOLVED_FALLBACK_BOUNDARY_RETAINED` |
| `retained_line64` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-B_PRINTED_C75_POSITIVE_RD_LAG` |
| `selected_line68` | `L68-A_BANK_HELD_KB_BB` |
| `retained_line68` | `L68-B_YAML_TOTAL_K_B` |
| `selected_eq8` | `EQ8-A_BGS_SOURCE_YAML_FACTOR` |
| `retained_eq8` | `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| `guard_flags` | `CBL_EXECUTABLE_CONVENTION_FLAG`; `OBC_ZLB_NO_RUN_GUARD`; `QE_OBSERVABLE_MEASUREMENT_FLAG` |
| `authoring_status` | `NOT_AUTHORIZED_TO_CREATE_EXECUTABLE_MODEL_FILE` |
| `runtime_status` | `NOT_AUTHORIZED_TO_RUN` |

## Interpretation

This surface refuses to choose a line-64 sign. It is useful when a downstream planning artifact must
stay conservative because source-generation or erratum evidence has not adjudicated the C.75
conflict. The dependency package strengthens L64A as first expansion, but it also clarifies why
L64C remains necessary: dependency coherence is not the same as source certification.

## Placeholder Convention

The fallback branch carries:

```text
OM * omeg_t
= s64 * OM * rd_{t-1}
 + theta * NU_N * ((1 + MU) * nu_n_t + MU * mu_t),

s64 in {-1, +1}.
```

with:

```text
s64 = -1 -> L64-A
s64 = +1 -> L64-B
```

## Surface-Specific Row Metadata

| row_id | row_family | source_authority_id | interface_id | break_id | target_witness_id | branch_status | dependency_annotation | diagnostic_later | non_claim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `NRP-012` | shadow value of capital assets | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-Q-ASSET`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64C-FALLBACK-NRP012` | `UNRESOLVED_PLACEHOLDER_SELECTED`; retain `L64-A` and `L64-B` | row depends on `omeg(+1)`; fallback preserves sign placeholder until source adjudication | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-013` | shadow value of long bonds | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-Q-ASSET`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64C-FALLBACK-NRP013` | `UNRESOLVED_PLACEHOLDER_SELECTED`; retain `L64-A` and `L64-B` | same placeholder dependency as NRP-012 for long bonds | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-014` | shadow value of net worth | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64C-FALLBACK-NRP014` | `UNRESOLVED_PLACEHOLDER_SELECTED`; retain `L64-A` and `L64-B` | C.37/YAML line 62 is a timing check; fallback refuses to use it as source certification | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BGS_CORRECTNESS`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-015A` | banker SDF, official-code-supported negative branch | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64A-BRACKET-REDERIVED` | `OFFICIAL_CODE_SUPPORTED_PLANNING_BRANCH_NOT_SOURCE_CERTIFIED`; retained, not selected | leading branch remains available but not chosen in conservative surface | `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BRANCH_TRUTH_CERTIFIED`; `NO_CORRECTED_BGS_MODEL` |
| `NRP-015B` | banker SDF, printed-positive branch | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64B-STRESS-20260612` | `PRINTED_SOURCE_HAZARD_RETAINED`; retained, not selected | stress branch remains available because printed C.75 is unresolved | `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_BRANCH_TRUTH_CERTIFIED`; `NO_CORRECTED_BGS_MODEL` |
| `NRP-015C` | banker SDF, unresolved placeholder branch | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-OPTION3-SIDECAR`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001` | `WIT-BGS-L64-C75-YAML64`; `PKG-L64C-FALLBACK-20260612` | `SELECTED_UNRESOLVED_FALLBACK_BOUNDARY` | selected precisely because dependency propagation does not adjudicate source truth | `STATIC_SOURCE_DERIVATION_RECHECK` | `NO_BRANCH_TRUTH_CERTIFIED`; `NO_SINGLETON_BGS_MODEL` |
| `NRP-016` | old-bank net-worth law and timing context | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-CAPITAL`; `IFACE-RATES`; `IFACE-BREAKS` | `BREAK-L64-001`; `CBL_EXECUTABLE_CONVENTION_FLAG` | `WIT-BGS-L64-C75-YAML64`; `WIT-BGS-CBL`; `PKG-L64A-DEP-NRP016` | `DEPOSIT_TIMING_CONTEXT_RECORDED_WITH_SIGN_PLACEHOLDER`; retain `L64-A`/`L64-B`; CBL unresolved | old-bank law supports lagged timing, not sign certification; fallback keeps sign unresolved | `STATIC_SOURCE_DERIVATION_RECHECK`; `SOURCE_OR_ERRATUM_SEARCH_IF_BRANCH_REOPENS` | `NO_EXECUTABLE_BGS_MOD`; `NO_EMPIRICAL_REPLICATION` |

## Surface Verdict

```text
SURFACE_BASE_C_V3_FALLBACK_DEPENDENCY_ANNOTATED_CREATED_AS_COMMENTS_AND_TABLES_ONLY
LINE64_SIGN_NOT_CHOSEN
L64A_AND_L64B_RETAINED
MODEL_FILE_AUTHORING_NOT_AUTHORIZED
RUNTIME_NOT_AUTHORIZED
```
