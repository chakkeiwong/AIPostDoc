# Technical Reading Note: Heer Dynamic Programming, Habit, And Q

Source ID: `TB-CORP-003`

Local source:

```text
.localsources/textbooks/Dynamic General Equilibrium Modeling Computational methods and applications Heer(16).pdf
```

Extract:

```text
/tmp/dynaremcp_tb_heer.txt
```

## Inspected Anchors

| anchor_id | line window | content inspected | gap support |
| --- | --- | --- | --- |
| `TB-ANCH-005` | lines 1328-1418 | Bellman equation, value function, policy function, shadow price, derivative of value function | `TB-GAP-02`; `TB-GAP-07`; `BGS-EXT-GAP-02` background |
| `TB-ANCH-006` | lines 13976-14235 | habit persistence, equity return, adjustment costs, capital accumulation, q, stochastic Euler equations | `TB-GAP-07`; `BGS-EXT-GAP-02`; `BGS-EXT-GAP-03` background |

## Technical Takeaway

Heer is useful because it connects dynamic programming notation to macroeconomic objects a
reader will see in GK2013/SW/BGS: value functions, policy rules, marginal value, habit,
adjustment costs, and q. The inspected lines are especially helpful for explaining why q is
not just a symbol but a shadow value tied to installed capital and future returns.

## What It Can Support

- A reader-facing dynamic-programming bridge for banker value functions.
- A q/investment bridge explaining capital accumulation and adjustment-cost intuition.
- A BGS background note for habit and q primitives before the actual SW/BGS mapping.

## What It Cannot Support

- It does not derive the exact GK2013 bank objective.
- It does not derive SW/BGS C.58-C.64 or their YAML parameterization.
- It does not validate the BGS runtime or posterior claims.

Status:

```text
usable_provisional_line_anchor_pending_page_verification
```
