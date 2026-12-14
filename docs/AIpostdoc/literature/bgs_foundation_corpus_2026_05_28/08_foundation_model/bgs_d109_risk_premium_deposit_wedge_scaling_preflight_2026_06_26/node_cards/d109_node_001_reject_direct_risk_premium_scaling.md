# D109 Node 001: Reject Direct Risk-Premium Scaling Edit

Date: 2026-06-26

## Question

Does the SW/Pfeifer risk-premium scaling convention give a valid small BGS
runtime edit?

## Evidence

| anchor | finding |
| --- | --- |
| SW/Pfeifer code convention | The SW code explicitly treats `b` as a scaled risk-premium variable and compensates in the capital-value equation. |
| BGS consumption Euler | BGS YAML uses `u` inside the same real-rate wedge as `r-Pi(+1)`. |
| BGS deposit rate | BGS separately defines `rd=rr+u`. |
| BGS bank and portfolio equations | `rd` enters household portfolio FOCs, bank shadow values, banker SDF/net worth, excess returns, and policy spread feedback. |

## Verdict

```text
D109_RISK_PREMIUM_SCALING_REJECTED_DOUBLE_COUNT_OR_MODEL_CHANGE
```

There is no safe one-line or two-line BGS analogue of the SW/Pfeifer
risk-premium scaling convention. A direct edit would either change the
consumption wedge but leave the deposit/bank wedge in old units, or require a
broad unit transformation of every `u` occurrence and the `sig_u` prior. That
is not a small source-backed debugging node.

## Next Frontier

```text
D110_D107_CONFIRMATORY_LONGER_PROTOCOL_AND_RESIDUAL_STABILITY_AUDIT
```

Because D107 materially improved the surface and D108/D109 found no immediate
safe source-code equation edit for the remaining top residuals, the next
legitimate move is a bounded longer diagnostic of the D107 candidate to check
whether the residual rankings are stable or a short-chain artifact.

## Nonclaims

```text
No risk-premium runtime edit.
No source YAML/data/model edit.
No posterior convergence.
No final BGS truth.
No final code/doc gate pass.
```

