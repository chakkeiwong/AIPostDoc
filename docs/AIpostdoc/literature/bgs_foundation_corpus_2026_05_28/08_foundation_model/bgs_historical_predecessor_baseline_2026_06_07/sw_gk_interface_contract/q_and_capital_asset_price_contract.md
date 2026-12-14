# Q And Capital Asset Price Contract

Date: 2026-06-07

Scope:

```text
SW installed-capital value pk
-> GK/BGS capital-claim price q
-> BGS long-bond price qb
```

## Contract Table

| contract_id | object | source anchors | BGS/YAML target anchors | provisional convention | smallest diagnostic | non-claim |
| --- | --- | --- | --- | --- | --- | --- |
| `IFQ-001` | installed-capital value | SW `.mod` investment Euler lines 262-263; value equation lines 264-268; `SWMOD-SEQ-017` and `SWMOD-SEQ-018` | YAML line 23 investment Euler; line 25 capital-return equation | SW `pk` maps to BGS `q` as the real value of installed capital / capital claim | compare `pk` role in SW investment and capital valuation equations to BGS `q` in lines 23 and 25 | not an executable equivalence claim |
| `IFQ-002` | bank capital-claim price | canonical authority: GK2013 capital-claim price rows `SEQ-GK2013-005`, `SEQ-GK2013-007`, `SEQ-GK2013-010`; support: `SEQ-GK2013-D102` and graft row `GKGRAFT-001` | YAML line 56 `q+kb`; line 58 capital-asset shadow value; line 66 `q(-1)+kb(-1)` | BGS uses the same capital-claim price `q` when bank and household holdings are claims on the same installed capital stock | static source-to-YAML alignment of bank FOC and net-worth rows after the capital-stock contract | no proof that this is the unique BGS convention |
| `IFQ-003` | long-bond price | GK2013 long-bond return and LSAP rows `SEQ-GK2013-006`, `SEQ-GK2013-020` to `SEQ-GK2013-024`; graft row `GKGRAFT-002` | YAML line 60 bond shadow value; line 68 `qb(-1)+b(-1)`; line 72 government budget; line 74 long-bond return | `qb` is a distinct long-bond price object and must not be merged with capital `q` | verify every `qb` row has bond quantity `b`, `bb`, or `bh`, not capital quantity `k`, `kb`, or `kh` | no bond-pricing runtime validation |
| `IFQ-004` | risky capital return | SW `.mod` value equation lines 264-268 uses `rk(1)` as rental return input; BGS extension slice maps C.72 to YAML line 58 | YAML line 25 `RK*rk`; line 58 `rk(+1)*RK`; line 111 `excess_return_k = rk(+1)-rd` | BGS `rk` is the risky capital-claim return deviation; SW `rk` is closer to BGS `mpk` in production and only feeds asset return through the q equation | use the rate taxonomy contract to distinguish `mpk` from `rk` before any residual check | no claim that SW rental-rate token equals BGS bank return token |

## Binding Convention

The interface should begin from a single traded capital-claim price:

```text
SW pk  <->  BGS/GK q
```

but this convention is provisional and must be paired with separate quantity meanings:

```text
k  = total installed capital stock in BGS
kb = bank-held capital claims
kh = household-held capital claims
eps_qe_k = central-bank capital-claim purchases
```

The price convention does not resolve the line-68 new-bankers issue. That issue is a separate
source/code candidate split because the question there is quantity base (`k,b` versus `kb,bb`), not
asset price.

## Candidate-Search Implication

Candidate worlds may not split `q` into separate macro and bank prices unless an explicit break is
recorded:

```text
break_type = q_price_split
source_anchor = SWMOD-SEQ-018 or GKGRAFT-001
target_anchor = YAML line 25, 56, 58, or 66
diagnostic = static residual or later isolated runtime test
```

## Contract Verdict

```text
Q_CAPITAL_ASSET_PRICE_INTERFACE_RECORDED
SINGLE_Q_PRICE_CONVENTION_PROVISIONAL
LONG_BOND_QB_SEPARATED
RISKY_RETURN_REQUIRES_RATE_TAXONOMY
NO_CANDIDATE_OR_RUNTIME_AUTHORIZED
```
