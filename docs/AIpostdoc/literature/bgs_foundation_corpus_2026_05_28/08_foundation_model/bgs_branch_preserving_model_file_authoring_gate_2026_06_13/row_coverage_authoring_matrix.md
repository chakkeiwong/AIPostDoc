# Row Coverage Authoring Matrix

Date: 2026-06-13

## Purpose

Define the row families a future first-drafting package must cover. This is not executable syntax
and not a model file.

## Required Coverage

| coverage_id | row ids | future drafting treatment | required sidecar metadata | veto if missing |
| --- | --- | --- | --- | --- |
| `COV-MACRO-001` | `NRP-001`; `NRP-006`; `NRP-007`; `NRP-008`; `NRP-018`; `NRP-019`; `NRP-021` | SW/Pfeifer macro carrier rows, adapted only through source-led interface notes | `AUTH-SW2007-PFEIFER-MACRO`; `IFACE-CAPITAL`; `IFACE-RESOURCE-OBS`; non-claim | `macro_carrier_unanchored` |
| `COV-QRET-001` | `NRP-002`; `NRP-003`; `NRP-010`; `NRP-022` | q, capital return, deposit/funding rate, and spread definitions | `AUTH-SW-GK-INTERFACE`; `IFACE-Q-ASSET`; `IFACE-RATES` | `rate_or_q_interface_hidden` |
| `COV-HH-001` | `NRP-004`; `NRP-005`; `NRP-020` | household split and asset-holding/market-clearing rows | `AUTH-GK2013-GK2011-BANK-QE`; `IFACE-CAPITAL`; no household-branch overclaim | `household_asset_scope_unstated` |
| `COV-EQ8-001` | `NRP-009` | first draft uses `EQ8-A`; sidecar retains `EQ8-B` | `BREAK-EQ8-001`; `EQ8-A`; `EQ8-B`; future residual diagnostic | `eq8_comparator_missing` |
| `COV-CBL-001` | `NRP-011`; `NRP-016`; `NRP-024`; `NRP-025`; `NRP-029` | carry CBL convention flag and unit ledger requirement | `CBL_EXECUTABLE_CONVENTION_FLAG`; CBL diagnostic; no empirical claim | `cbl_unit_ledger_missing` |
| `COV-L64-001` | `NRP-012`; `NRP-013`; `NRP-014`; `NRP-015A`; `NRP-015B`; `NRP-015C` | first draft uses L64A row family; sidecar retains L64B/L64C | `BREAK-L64-001`; all L64 branch statuses; source/erratum diagnostic | `line64_branch_portfolio_missing` |
| `COV-L68-001` | `NRP-017A`; `NRP-017B` | first draft uses L68A; sidecar retains L68B | `BREAK-L68-001`; L68 comparator diagnostic | `line68_comparator_missing` |
| `COV-OBC-001` | `NRP-026`; `NRP-028`; OBC-sensitive observable rows | no runtime validation; constrained-rate semantics only as guarded metadata | `OBC_ZLB_NO_RUN_GUARD`; future runtime evidence contract | `obc_runtime_boundary_missing` |
| `COV-QEOBS-001` | `NRP-023`; `NRP-025`; `NRP-027`; `NRP-029` | measurement-facing rows only | `QE_OBSERVABLE_MEASUREMENT_FLAG`; no data/likelihood/posterior claim | `qe_measurement_boundary_missing` |

## Coverage Verdict

```text
ROW_COVERAGE_AUTHORING_MATRIX_READY
FIRST_DRAFT_PACKAGE_MUST_COVER_NRP_001_TO_NRP_029_BY_ROW_FAMILY
ROW_COUNT_IS_NOT_READINESS
```

