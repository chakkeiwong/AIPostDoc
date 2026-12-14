# GK To BGS Bank/QE Equation Sequence

Date: 2026-06-07

Scope:

```text
source-led bank/QE graft sequence after accepted SW2007 macro-backbone study copy
```

## Source Hierarchy

| hierarchy_id | source | role |
| --- | --- | --- |
| `GK-GRAFT-SRC-001` | `SRC-BGS-001 / GK2013_IJCB_QE123` | closest bank/QE benchmark: two risky assets, bank constraint, LSAPs, direct household holdings |
| `GK-GRAFT-SRC-002` | `SRC-BGS-003 / GK2011_JME_UNCONVENTIONAL_POLICY` | mechanism ancestor: bank moral hazard, leverage, central bank credit policy |
| `GK-GRAFT-SRC-003` | `SRC-BGS-004 / BGS_PRIMARY_PAPER` | target extension: SW frictions, liquidity injection, empirical/OBC layer |
| `GK-GRAFT-CODE-001` | `CODE-BGS-YAML-LOCAL` | static target witness, not executable validation |

## Graft Sequence

| graft_id | GK/GK2011 source anchor | BGS target anchor | YAML static witness | graft role | status |
| --- | --- | --- | --- | --- | --- |
| `GKGRAFT-001` | GK2013 eq. (5), `SEQ-GK2013-005`; `SEQ-GK2013-D102` | BGS C.72 / capital-asset shadow value; BGS return rows | YAML line 58; line 111 | risky capital-claim payoff and spread channel | `graft_required_with_SW_return_interface` |
| `GKGRAFT-002` | GK2013 eq. (6), `SEQ-GK2013-006` | BGS long government-bond return C.79 and financial block C.73 | YAML lines 60, 74 | long-bond/consol return channel | `graft_required_with_long_bond_interface` |
| `GKGRAFT-003` | GK2013 eq. (7), `SEQ-GK2013-007`; GK2011 bank balance sheet lineage `SEQ-GK2011-001` | BGS C.22 balance sheet | no single YAML balance-sheet level row; linearized descendants lines 56, 66, 68 | bank assets funded by net worth and deposits | `bgs_liquidity_delta_required` |
| `GKGRAFT-004` | GK2013 eq. (8), `SEQ-GK2013-008`; GK2011 net-worth law lineage | BGS C.24-C.26 old/new/aggregate net worth | YAML lines 66, 68 | net worth law and new banker transfer | `graft_required_with_line68_blocker` |
| `GKGRAFT-005` | GK2013 eq. (9), `SEQ-GK2013-009`; delta `SEQ-GK2013-D069`-`D071` | BGS C.23 banker terminal value | no direct YAML level row; linearized SDF line 64 | banker value recursion / retained earnings | `graft_required` |
| `GKGRAFT-006` | GK2013 eq. (10), `SEQ-GK2013-010`; `SEQ-GK2013-D072` | BGS C.27 incentive constraint with liquidity relaxation | YAML line 56 through liquidity-support term | moral-hazard borrowing constraint | `bgs_liquidity_delta_required` |
| `GKGRAFT-007` | GK2013 eqs. (11)-(13), `SEQ-GK2013-011`-`013`; deltas `D073`, `D077`, `D078` | BGS C.34-C.38 shadow-value system | YAML lines 58, 60, 62, 64 | banker SDF and excess-return FOCs | `graft_required_with_bgs_timing_scaling_notes` |
| `GKGRAFT-008` | GK2013 eqs. (14)-(17), `SEQ-GK2013-015`-`018`; deltas `D082`-`D084` | BGS C.31-C.32 loan-supply / IC FOC algebra | YAML line 56; leverage line 114 | bank asset demand/leverage restriction | `graft_required_with_liquidity_delta` |
| `GKGRAFT-009` | GK2013 eq. (18), `SEQ-GK2013-019`; deltas `D085`-`D086` | BGS C.76 net-worth law | YAML line 66 | financial accelerator via net worth | `static_scaling_partial_pass` |
| `GKGRAFT-010` | GK2013 eqs. (19)-(22), `SEQ-GK2013-020`-`024`; deltas `D087`-`D092` | BGS QE/policy/market clearing C.39-C.43 and C.82-C.85 | YAML lines 76-77, 131-136, 140-141, 154-156 | LSAP/QE asset purchases and observable scaling | `bgs_qe_policy_delta_required` |
| `GKGRAFT-011` | GK2013 eqs. (23)-(25), `SEQ-GK2013-026`-`028`; deltas `D093`-`D098` | BGS direct household holdings rows | YAML lines 33-35, 75-77 | household direct holdings and market clearing | `graft_required_with_textbook_foC_support` |
| `GKGRAFT-012` | GK2011 credit policy eqs. (19)-(20), `SEQ-GK2011-002` | BGS liquidity `cbl` and central-bank balance-sheet extension | YAML lines 56, 66, 133, 136, 155 | mechanism ancestor for central-bank intermediation and liquidity | `lineage_support_not_primary_benchmark` |
| `GKGRAFT-013` | BGS Appendix C.69-C.77, `SEQ-BGS-006` | BGS financial linearized block | YAML lines 52-68 | target linearization to be matched after source derivation | `static_target_witness_only` |

## Immediate Implications

The graft sequence is now concrete enough to support the next interface step:

```text
SW macro q/capital/return/rate objects
must be reconciled with
GK/BGS bank q/capital-claim/return/deposit/spread objects
```

However, it is not concrete enough to generate candidate BGS worlds because the interface contract is
still missing.

## Sequence Verdict

```text
GK_BANK_QE_GRAFT_SEQUENCE_CAPTURED
GK2013_CONTROLS_BANK_QE_MECHANISM
GK2011_CONTROLS_MECHANISM_ANCESTRY_ONLY
BGS_YAML_STATIC_TARGET_WITNESS_ONLY
SW_GK_INTERFACE_CONTRACT_REQUIRED_BEFORE_CANDIDATES
```

