# Row Coverage Sidecar

Date: 2026-06-13

## Purpose

Show that the first `.mod` draft covers the required row families from the 2026-06-13 authoring
gate while preserving source authority, interface, branch/guard IDs, witnesses, diagnostics, and
non-claims.

## Coverage Matrix

| coverage_id | row ids | draft treatment | source authority | interface | branch/guard ID | witness | diagnostic later | non-claim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `COV-MACRO-001` | `NRP-001`; `NRP-006`; `NRP-007`; `NRP-008`; `NRP-018`; `NRP-019`; `NRP-021` | macro carrier rows copied into Dynare-shaped linear draft | `AUTH-SW2007-PFEIFER-MACRO`; `AUTH-BGS-PAPER-YAML-WITNESS` | `IFACE-CAPITAL`; `IFACE-RESOURCE-OBS`; `IFACE-RATES` | `OBC_ZLB_NO_RUN_GUARD` where relevant | BGS YAML lines 15-45, 72-107 | source/code alignment and parser check later | `NO_EXECUTABLE_READINESS_CLAIM` |
| `COV-QRET-001` | `NRP-002`; `NRP-003`; `NRP-010`; `NRP-022` | q, return, funding-rate, and spread rows included | `AUTH-SW-GK-INTERFACE`; `AUTH-BGS-PAPER-YAML-WITNESS` | `IFACE-Q-ASSET`; `IFACE-RATES` | none | BGS YAML lines 23, 25, 47-48, 111-114 | rate/q interface review and branch stress later | `NO_BGS_CORRECTNESS_CLAIM` |
| `COV-HH-001` | `NRP-004`; `NRP-005`; `NRP-020` | household split and market-clearing rows included | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-SW-GK-INTERFACE`; `AUTH-BGS-PAPER-YAML-WITNESS` | `IFACE-CAPITAL`; `IFACE-Q-ASSET` | `HH_DIRECT_HOLDINGS_BASELINE` as demoted context | BGS YAML lines 27-35, 76-77 | household asset-scope review later | `NO_SINGLETON_BGS_MODEL` |
| `COV-EQ8-001` | `NRP-009` | active draft uses `EQ8-A`; sidecar retains `EQ8-B` | `AUTH-SW2007-PFEIFER-MACRO`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-ROWPLAN-V1` | `IFACE-CAPITAL`; `IFACE-BREAKS` | `BREAK-EQ8-001`; `EQ8-A`; `EQ8-B` | BGS C.59/YAML lines 45/104; SW/Pfeifer comparator | BGS-vs-SW residual/code-alignment diagnostic later | `NO_SW_CODE_BUG_CLAIM` |
| `COV-CBL-001` | `NRP-011`; `NRP-016`; `NRP-024`; `NRP-025`; `NRP-029` | bank FOC/incentive rows and CBL terms retained with unit ledger | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS` | `IFACE-CAPITAL`; `IFACE-RESOURCE-OBS`; `IFACE-BREAKS` | `CBL_EXECUTABLE_CONVENTION_FLAG` | BGS YAML lines 52, 54, 56, 66, 133, 136, 155 | CBL level/GDP-ratio/parser-scaling diagnostic later | `NO_EXECUTABLE_CBL_SCALING_CLAIM` |
| `COV-L64-001` | `NRP-012`; `NRP-013`; `NRP-014`; `NRP-015A`; `NRP-015B`; `NRP-015C` | active draft uses L64A; sidecar retains L64B/L64C | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-L64A-DEPENDENCY-20260612` | `IFACE-RATES`; `IFACE-Q-ASSET`; `IFACE-BREAKS` | `BREAK-L64-001`; `L64-A`; `L64-B`; `L64-C` | YAML line 64; rendered C.75; source-absence note | source/erratum search or branch stress later | `NO_BRANCH_TRUTH_CERTIFIED` |
| `COV-L68-001` | `NRP-017A`; `NRP-017B` | active draft uses L68A; sidecar retains L68B | `AUTH-GK2013-GK2011-BANK-QE`; `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-ROWPLAN-V1` | `IFACE-CAPITAL`; `IFACE-BREAKS` | `BREAK-L68-001`; `L68-A`; `L68-B` | BGS C.25/C.77; YAML line 68 | static residual/source-generation diagnostic later | `NO_YAML_BUG_CLAIM` |
| `COV-OBC-001` | `NRP-026`; `NRP-028`; OBC-sensitive observable rows | notional rule and constraint placeholder included with no runtime semantics | `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-SW2007-PFEIFER-MACRO` | `IFACE-RATES`; `IFACE-RESOURCE-OBS` | `OBC_ZLB_NO_RUN_GUARD` | YAML lines 139-144, 153 | OBC/ZLB method-runtime evidence contract later | `NO_OBC_RUNTIME_VALIDATION` |
| `COV-QEOBS-001` | `NRP-023`; `NRP-025`; `NRP-027`; `NRP-029` | growth/QE/helper rows active; measurement equations comments only | `AUTH-BGS-PAPER-YAML-WITNESS`; `AUTH-SW-GK-INTERFACE` | `IFACE-RESOURCE-OBS` | `QE_OBSERVABLE_MEASUREMENT_FLAG`; `CBL_EXECUTABLE_CONVENTION_FLAG` where relevant | YAML lines 116-120, 136, 140-157 | data/measurement contract later | `NO_EMPIRICAL_REPLICATION` |

## Acceptance Rows Covered

```text
AFG-001
AFG-002
AFG-003
AFG-004
AFG-005
AFG-006
AFG-007
AFG-008
AFG-009
AFG-010
AFG-011
AFG-012
```

## Coverage Verdict

```text
ROW_COVERAGE_SIDECAR_CREATED_FOR_FIRST_DRAFT
SOURCE_ROW_BRANCH_FIDELITY_CHECKABLE
ROW_COUNT_IS_NOT_CORRECTNESS
```
