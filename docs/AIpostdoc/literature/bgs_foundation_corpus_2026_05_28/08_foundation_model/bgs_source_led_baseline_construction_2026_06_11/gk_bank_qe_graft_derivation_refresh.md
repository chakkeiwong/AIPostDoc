# GK2013/GK2011 Bank-QE Graft Derivation Refresh

Date: 2026-06-11

## Inputs

| input_id | path | role |
| --- | --- | --- |
| `GK-GRAFT-SEQUENCE-2026-06-07` | `../bgs_historical_predecessor_baseline_2026_06_07/gk_bank_qe_graft_derivation/gk_to_bgs_bank_qe_equation_sequence.md` | detailed GK/GK2011 to BGS graft sequence |
| `GK-BGS-DELTA-2026-06-07` | `../bgs_historical_predecessor_baseline_2026_06_07/gk_bank_qe_graft_derivation/gk_bgs_bank_delta_map.md` | controlled BGS deltas relative to GK2013 |
| `PUBLIC-FOUNDATION-2026-06-11` | `../bgs_public_foundation_code_discovery_2026_06_11/primary_foundation_narrowing_verdict.md` | public-source verdict: no direct public GK executable code found in bounded search |

## Refreshed Decision

```text
GK2013_REMAINS_PRIMARY_BANK_QE_ECONOMIC_FOUNDATION
GK2011_REMAINS_MECHANISM_ANCESTOR
DIRECT_GK_EXECUTABLE_CODE_NOT_FOUND_IN_BOUNDED_PUBLIC_SEARCH
GK_GRAFT_MUST_REMAIN_SOURCE_LED
```

No direct public GK2011/GK2013 executable witness was found in the bounded 2026-06-11 search. This
does not prove absence. It means candidate construction cannot skip the source derivation by
starting from direct GK code.

## Graft Families Preserved

| family_id | controlling rows | BGS target role | refreshed status |
| --- | --- | --- | --- |
| `GK-ASSET-RETURNS` | `GKGRAFT-001`, `GKGRAFT-002` | risky capital-claim payoff, long-bond return, and spread channels | source-led graft required with SW return interface |
| `GK-BALANCE-NETWORTH` | `GKGRAFT-003`, `GKGRAFT-004`, `GKGRAFT-009` | bank balance sheet, old/new banker net worth, aggregate net worth | preserved; line-68 paper/YAML mismatch remains live |
| `GK-IC-SHADOW` | `GKGRAFT-005` through `GKGRAFT-008` | banker value recursion, incentive constraint, shadow values, leverage restriction | preserved; line-64 banker-SDF timing/sign branch remains live |
| `GK-QE-LSAP` | `GKGRAFT-010`, `GKGRAFT-012` | central-bank LSAP/QE and liquidity support mechanism | preserved; BGS liquidity and scaling are controlled deltas |
| `GK-HH-HOLDINGS` | `GKGRAFT-011` | household direct holdings and market clearing | baseline support; not active branch unless later candidate fails holder distinction |
| `BGS-TARGET-LIN` | `GKGRAFT-013` | BGS linearized bank block | target witness only; not conceptual baseline |

## Controlled Deltas Preserved

| delta_id | refreshed status |
| --- | --- |
| `GK-BGS-DELTA-001` | asset-name/interface contract still required |
| `GK-BGS-DELTA-002` to `004` | liquidity enters bank constraint/shadow-value rows as BGS-specific delta |
| `GK-BGS-DELTA-005` to `006` | net-worth scaling and line-68 mismatch remain branch-relevant |
| `GK-BGS-DELTA-007` | QE quantities and observables are policy/measurement deltas |
| `GK-BGS-DELTA-008` | direct holdings need FOC/interface preservation |
| `GK-BGS-DELTA-009` | SW macro environment is the carrier, not a substitute for GK mechanism |
| `GK-BGS-DELTA-010` | OBC/ZLB/inference remains runtime/method layer, not baseline identity |

## Refresh Verdict

```text
GK_BANK_QE_GRAFT_REFRESH_PASS
GK_SOURCE_SEQUENCE_CONTROLS_BANK_QE_MECHANISM
BGS_LIQUIDITY_LINE64_LINE68_ARE_CONTROLLED_TARGET_DELTAS
NO_DIRECT_GK_CODE_SHORTCUT_AVAILABLE_IN_CURRENT_EVIDENCE
```

