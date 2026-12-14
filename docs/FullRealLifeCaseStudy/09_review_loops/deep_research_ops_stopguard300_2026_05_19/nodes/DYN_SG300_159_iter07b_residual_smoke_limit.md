# DYN-SG300-159: Iter07-b Residual Smoke Limit

Selected node: `CH-DYN-COMPONENT-PRESENCE-CENSUS-03`
Primary node: `DYN-SG300-ITER07B`
Operation type: `mod_badge_operation`
Target chapter: Dynare diagnostic portfolio
Review target: `mod_candidate_promotion`

## Research Question

What does the existing residual smoke evidence prove and not prove for iter07-b?

## Residual Evidence

The iter07-b branch report says:

```text
Residual smoke: 73 equations ok, 2 unsupported, max residual 0.0.
```

The residual JSON reports:

```text
status: partial
errors:
  eq_070: unsupported expression node: Call
  eq_071: unsupported expression node: Call
limitations:
  bounded arithmetic evaluator for model-construction diagnostics
  lead/lag references use explicit values or fallback base values
  functions and non-arithmetic Dynare expressions are unsupported
```

## Claim Boundary

| Claim | Status |
| --- | --- |
| zero-placeholder arithmetic smoke for supported equations | `admitted_diagnostic` |
| full residual test at source-calibrated steady state | `blocked` |
| OBC runtime residual validation | `blocked` |
| solved deterministic model residual validation | `blocked` |
| likelihood/filter readiness | `blocked` |

## Claim Delta

Residual smoke remains useful as a fail-fast diagnostic. It cannot be used as a steady-state,
determinacy, runtime, or likelihood badge.
