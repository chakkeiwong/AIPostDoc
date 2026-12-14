# SW-GK Interface Open Questions

Date: 2026-06-07

Purpose:

```text
name the interface contract that must exist before BGS candidate-world generation
```

The accepted predecessor stack is now:

```text
SW2007 `.mod` macro backbone
+ GK2013/GK2011 bank/QE graft
+ BGS liquidity/QE/ZLB/observable target deltas
```

The next task is not runtime. The next task is an interface contract.

## Interface Ledger

| interface_id | object | SW meaning | GK/BGS meaning | risk if unresolved | required next artifact |
| --- | --- | --- | --- | --- | --- |
| `IF-SWGK-001` | `q` / `pk` | SW `pk` is Tobin's q / value of installed capital | GK/BGS `Q_t` prices capital claims; YAML `q` enters both macro and bank rows | capital-price equation copied with wrong timing or asset meaning | `q_capital_asset_price_contract` |
| `IF-SWGK-002` | capital stock | SW `.mod` distinguishes installed capital `kp` and services `k`; BGS uses `k`, `keff`, `kb`, `kh` | GK `K`, private securities, bank capital claims, household holdings | total capital, bank-held capital, and capital services may be conflated | `capital_stock_holdings_services_contract` |
| `IF-SWGK-003` | `R^k` / `rk` | SW rental rate of capital / return in capital valuation equation | GK/BGS risky return on capital claims held by banks | rental rate and risky asset return may be merged incorrectly | `capital_return_taxonomy_contract` |
| `IF-SWGK-004` | real/nominal/safe/deposit rates | SW `r` is nominal policy rate and `rrf` flex real rate | BGS has `r`, `rn`, `rr`, `rd`, `R`, `RK`, `RB`, `RCBL` | policy, deposit, and real-rate wedges may be shifted across equations | `rate_taxonomy_and_timing_contract` |
| `IF-SWGK-005` | risk premium | SW `b` is a scaled risk-premium shock with header warning | BGS `u` creates `rd=rr+u`; BGS `b` is bond stock | token matching can invert the risk-premium and bond-stock roles | `risk_premium_bond_symbol_contract` |
| `IF-SWGK-006` | resource constraint | SW resource row has consumption, investment, spending, utilization cost | GK has central-bank intermediation costs; BGS adds liquidity/QE and SW utilization | resource costs may be dropped or double counted | `resource_constraint_cost_contract` |
| `IF-SWGK-007` | flexible output/output gap | SW `.mod` computes `yf` from flex-price/wage counterpart | GK2013 has natural output in simpler NK setting; BGS uses `y_gap` | policy rule may use incompatible natural-output concept | `output_gap_contract` |
| `IF-SWGK-008` | investment and private securities | SW investment Euler uses q and adjustment cost | GK private-security supply links investment/capital to bank assets | investment q may not equal asset q without timing statement | `investment_private_security_supply_contract` |
| `IF-SWGK-009` | QE observables | SW observables are seven macro series | BGS adds `CB_Bonds_10Y`, `CBL`, `CB_Loans`, `GZSpread` | empirical layer may be attached before structural mapping | `observable_extension_contract` |
| `IF-SWGK-010` | capital accumulation equation (SW eq. 8) | SW source/code discrepancy on missing factor in Pfeifer `.mod` | BGS YAML uses the factor in capital law | candidate worlds may need code-faithful and paper/BGS-faithful branches | `capital_law_eq8_candidate_break_contract` |
| `IF-SWGK-011` | new banker net worth | no SW counterpart | BGS source C.77 uses bank holdings; YAML line 68 uses total `k,b` | candidate model may silently use wrong asset base for entrants | `new_banker_line68_break_contract` |
| `IF-SWGK-012` | OBC/ZLB | SW/Pfeifer `.mod` is unconstrained linear model | BGS YAML has constrained `r=rn`; method sources are GI/Boehl/pydsge | runtime layer may be mistaken for economic baseline | `method_layer_deferment_contract` |

## Interface Gate

Candidate BGS model generation remains blocked until every row above has:

```text
source anchor
target BGS row
chosen convention or candidate split
smallest diagnostic
non-claim
```

## Open-Question Verdict

```text
SW_GK_INTERFACE_CONTRACT_REQUIRED
CANDIDATE_SEARCH_BLOCKED_PENDING_RATE_Q_CAPITAL_RESOURCE_TIMING_OBSERVABLE_CONTRACTS
PYDSGE_RUNTIME_STILL_DEFERRED
```

