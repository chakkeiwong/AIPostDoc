# Capital Stock, Holdings, And Services Contract

Date: 2026-06-07

Scope:

```text
total installed capital
effective capital services
bank and household capital-claim holdings
central-bank capital purchases
```

## Quantity Ledger

| contract_id | object | source anchors | BGS/YAML target anchors | provisional convention | smallest diagnostic | non-claim |
| --- | --- | --- | --- | --- | --- | --- |
| `IFK-001` | installed capital stock | SW `.mod` capital law lines 312-313; flex lines 250-251; `SWMOD-SEQ-032` | YAML line 45 capital law; line 76 capital market clearing; line 104 flex capital law | BGS `k` is total installed capital stock, corresponding to SW `kp` after notation rename | verify `k` appears in law of motion and total market clearing, not in production as services | no decision yet on SW eq. (8) factor branch |
| `IFK-002` | effective capital services | SW `.mod` capital-services line 261; firm FOC lines 258-259; `SWNOT-006` | YAML line 21 `keff=k(-1)+cap`; line 39 production; line 87 flex counterpart | BGS `keff` corresponds to SW `k` capital services | check production and marginal product rows use `keff`, not `k` directly | no claim about nonlinear utilization costs |
| `IFK-003` | utilization | SW `.mod` utilization line 257; resource line 275; `SWMOD-SEQ-014` | YAML lines 17, 37, 83, 100 | BGS `cap` maps to SW `zcap`; utilization cost remains in the SW-style resource row through `rkky*cap` | compare line 37 and line 100 utilization terms to SW resource rows | no calibration validation |
| `IFK-004` | bank-held capital claims | canonical authority: GK2013 bank balance sheet and IC rows `SEQ-GK2013-007`, `SEQ-GK2013-010`, `SEQ-GK2013-015` to `SEQ-GK2013-018`; support: `GKGRAFT-003`, `GKGRAFT-006`, `GKGRAFT-008` | YAML line 56 `q+kb`; line 66 `q(-1)+kb(-1)`; leverage line 114 | `kb` is bank-held capital-claim quantity, not total capital stock | verify bank rows use `kb` where bank balance-sheet quantities are intended | no claim that line 68 follows this convention |
| `IFK-005` | household-held capital claims | canonical authority: GK2013 household direct-holdings rows `SEQ-GK2013-026` to `SEQ-GK2013-028`; support: `GKGRAFT-011` | YAML lines 33-34 and market clearing line 76 | `kh` is household-held capital-claim quantity with portfolio adjustment cost | derive household holding FOC before using line 33 as a residual test | no household-portfolio runtime validation |
| `IFK-006` | central-bank capital purchases | canonical authority: GK2013 LSAP/QE rows `SEQ-GK2013-020` to `SEQ-GK2013-024`; support: `GKGRAFT-010`; BGS QE delta `GK-BGS-DELTA-007` | YAML line 76 `eps_qe_k`; line 132 GDP scaling; line 141 policy process; line 156 observable | `eps_qe_k` is a central-bank capital-claim purchase quantity in market clearing, not a productive capital stock | check QE quantity enters market clearing and observables, not production directly | no policy-counterfactual claim |
| `IFK-007` | total versus held capital in entrant net worth | BGS C.25/C.77 evidence in scaling bundle; delta `GK-BGS-DELTA-006` | YAML line 68 uses `q(-1)+k(-1)` | unresolved candidate split: source-faithful `kb` versus YAML-faithful `k` for entrant asset base | handle only in candidate-break contract | no code edit authorized |

## Binding Rules

Use this stock-flow separation:

```text
k       = total installed capital stock
keff    = effective capital services
cap     = utilization
kb      = bank-held capital claims
kh      = household-held capital claims
eps_qe_k = central-bank capital-claim purchases
```

The market-clearing identity is the bridge from holdings to total stock:

```text
YAML line 76: k = KH/K*kh + KB/K*kb + eps_qe_k
```

Production should use capital services, not holder-specific claims:

```text
YAML line 39: y = Phi_p*(alpha*keff + (1-alpha)*l + z)
```

## Candidate-Search Implication

Any future candidate that puts `kb`, `kh`, or `eps_qe_k` directly into production must record an
explicit break. The default predecessor interface routes holder quantities through market clearing
into total installed capital, and total installed capital into services through utilization.

## Contract Verdict

```text
CAPITAL_STOCK_HOLDINGS_SERVICES_INTERFACE_RECORDED
TOTAL_CAPITAL_AND_CAPITAL_SERVICES_SEPARATED
BANK_HOUSEHOLD_CB_HOLDINGS_SEPARATED
LINE68_QUANTITY_BASE_LEFT_AS_CANDIDATE_BREAK
NO_CANDIDATE_OR_RUNTIME_AUTHORIZED
```
