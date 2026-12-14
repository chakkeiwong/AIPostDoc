# D108 Node 001: Risk-Premium/Deposit-Wedge Scaling Preflight

Date: 2026-06-26

## Question

After D107, the old `sig_i` blocker is no longer top. What is the next small
source-backed node?

## Evidence

| anchor | finding |
| --- | --- |
| D107 top residual | `i_p=1.498722706485617`, but the BGS YAML, BGS paper, and SW/Pfeifer code use the same price-indexation Phillips-curve structure. |
| D107 close residual | `rho_u=1.4968219222547943`, close behind top and tied to the risk-premium/deposit-wedge family. |
| SW/Pfeifer known convention | The executable SW code documents a risk-premium scaling convention: the code variable `b` absorbs a consumption-Euler coefficient and adjusts the capital-value equation accordingly. |
| BGS source/YAML | BGS uses `u` in the consumption Euler and separately defines `rd = rr + u`; the wedge enters BGS through the banking/deposit block, so the SW code convention is not a trivial direct replacement. |

## Verdict

```text
D108_RISK_PREMIUM_SCALING_NODE_NOMINATED
```

D109 should be a preflight, not a runtime edit. It should determine whether a
valid package-local risk-premium scaling transformation exists for BGS without
double-counting the wedge through both the consumption Euler and deposit-rate
equation.

## Nonclaims

```text
No risk-premium equation edit yet.
No BGS source truth claim.
No posterior convergence.
No final BGS truth.
No final code/doc gate pass.
```

