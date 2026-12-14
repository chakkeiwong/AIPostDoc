# D109 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D109_RISK_PREMIUM_SCALING_REJECTED_DOUBLE_COUNT_OR_MODEL_CHANGE
```

D109 inspected the SW/Pfeifer risk-premium scaling convention against the BGS
consumption Euler, deposit-rate equation, household portfolio equations, bank
shadow-value equations, excess-return definitions, and policy spread feedback.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | result |
| --- | --- |
| SW/Pfeifer convention | code variable `b` absorbs the consumption-Euler risk-premium coefficient and compensates in the capital-value equation |
| BGS consumption wedge | `u` appears in `r-Pi(+1)+u` |
| BGS deposit wedge | `rd=rr+u` |
| BGS downstream uses of `rd` | household portfolio FOCs, bank shadow values, banker SDF/net worth, excess returns, policy spread feedback |
| direct BGS analogue | rejected: would double-count/mis-scale the wedge or require broad unit reparameterization |

## Interpretation

The SW risk-premium convention is a useful warning but not a safe BGS debug edit.
BGS gives `u` an explicit deposit-wedge role in the banking block. Scaling it
like the SW code variable would require coordinated changes across many
equations and the `sig_u` prior/innovation units. That is a new
reparameterization project, not a small source-backed repair.

Since D107 remains the best improved candidate and D108/D109 did not find a
safe immediate equation edit for the remaining residuals, the next justified
frontier is:

```text
D110_D107_CONFIRMATORY_LONGER_PROTOCOL_AND_RESIDUAL_STABILITY_AUDIT
```

## Nonclaims

```text
No risk-premium runtime edit.
No source YAML/data/model edit.
No posterior convergence.
No posterior validity.
No final BGS truth.
No final code/doc gate pass.
No overall project completion.
```

