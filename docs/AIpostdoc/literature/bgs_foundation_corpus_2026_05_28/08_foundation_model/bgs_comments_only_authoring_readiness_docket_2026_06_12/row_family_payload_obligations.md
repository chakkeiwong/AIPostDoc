# Row-Family Payload Obligations

Date: 2026-06-12

## Purpose

State the minimum row-family payload for a later comments-only authoring surface. This prevents a
surface from looking organized while omitting the uncertainty that makes the BGS reconstruction
hard.

## Required Payload

| row family | row ids | required payload in later surface |
| --- | --- | --- |
| macro production and capital services | `NRP-001`; `NRP-006`; `NRP-007` | source authority, interface IDs, baseline status, no BGS correctness claim |
| investment, q, and risky capital return | `NRP-002`; `NRP-003` | SW/GK/BGS interface IDs and no executable BGS `.mod` claim |
| households and direct holdings | `NRP-004`; `NRP-005`; `NRP-020` | GK/SW interface status and no singleton model claim |
| nominal frictions and macro carrier | `NRP-008`; `NRP-018`; `NRP-019`; `NRP-021`; `NRP-026` | OBC/ZLB guard when constrained-rate interpretation appears |
| capital-law break | `NRP-009` | `BREAK-EQ8-001`, `EQ8-A`, `EQ8-B`, source/YAML branch plus SW/Pfeifer comparator |
| deposit rate and bank funding | `NRP-010` | shared rates interface and static source-derivation diagnostic |
| incentive constraint and liquidity convention | `NRP-011`; `NRP-016`; `NRP-024`; `NRP-025`; `NRP-029` | `CBL_EXECUTABLE_CONVENTION_FLAG`, not solved |
| SDF-dependent shadow values | `NRP-012`; `NRP-013`; `NRP-014` | `BREAK-L64-001`, selected L64 branch, retained alternatives, dependency annotation |
| banker SDF branch rows | `NRP-015A`; `NRP-015B`; `NRP-015C` | separate rows for L64A, L64B, L64C |
| new-bankers asset-base break | `NRP-017A`; `NRP-017B` | `BREAK-L68-001`, L68A selected, L68B retained |
| QE, observables, and measurement | `NRP-022`; `NRP-023`; `NRP-027`; `NRP-029` | `QE_OBSERVABLE_MEASUREMENT_FLAG`; no empirical replication claim |
| constrained-rate method row | `NRP-028` | `OBC_ZLB_NO_RUN_GUARD`; runtime diagnostic only after entry gate |

## Required Fields Per Row Family

Every row family must expose:

```text
source_authority_id
interface_id
break_id or guard_id where applicable
target_witness_id
branch_status
diagnostic_later
non_claim
```

## Verdict

```text
ROW_FAMILY_PAYLOAD_OBLIGATIONS_READY
LATER_SURFACE_FAILS_IF_ANY_ROW_FAMILY_OMITS_BRANCH_OR_GUARD_PAYLOAD
```
