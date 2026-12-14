# Composite-Target Definition Audit

Date: 2026-07-13

Status: `DEFINITION_CONFLICT_EXPOSED_STATIC_DERIVATION_ACCEPTED_NO_RUNTIME`

## Source Objects

- Gali (2015), Chapter 6, printed pp. 173-174, equations (18) and
  (20), and printed p. 187, equation (36);
- Born-Pfeifer (2025) corrigendum, p. 1, equations (5.6) and (5.6');
- current welfare model lines 325 and 337;
- historical/pre-fix welfare model lines 315 and 327.

The published Born-Pfeifer article PDF was not durably accessible through the
inspected public publisher route. The statement that its equation (5.6) used
the same-slope definition is therefore a corrigendum report, not a direct
reading of the original article PDF.

## Gali Equations And Cancellation

Let `pi_p`, `pi_w`, `y_gap`, and `w_gap` denote price inflation, wage
inflation, the output gap, and the real-wage gap. Gali's equations (18) and
(20) are:

```text
pi_p[t] = beta E[t] pi_p[t+1] + kappa_p y_gap[t]
          + lambda_p w_gap[t]

pi_w[t] = beta E[t] pi_w[t+1] + kappa_w y_gap[t]
          - lambda_w w_gap[t].
```

Both slopes are positive. Multiply the price equation by `lambda_w`, the wage
equation by `lambda_p`, add, and divide by
`lambda_p + lambda_w`. Define:

```text
pi_gali[t] = (
    lambda_w pi_p[t] + lambda_p pi_w[t]
) / (lambda_p + lambda_w)

kappa_gali = (
    lambda_w kappa_p + lambda_p kappa_w
) / (lambda_p + lambda_w).
```

The real-wage-gap coefficient is:

```text
(lambda_w lambda_p - lambda_p lambda_w)
/ (lambda_p + lambda_w) = 0.
```

Therefore:

```text
pi_gali[t] = beta E[t] pi_gali[t+1] + kappa_gali y_gap[t],
```

which is Gali equation (36). Around zero inflation, the corresponding gross
geometric index is:

```text
Pi_p^(lambda_w/(lambda_p+lambda_w))
* Pi_w^(lambda_p/(lambda_p+lambda_w)).
```

This is the `Gali cross-weight` definition. It is also the active expression
in the historical/pre-fix welfare code.

## Corrigendum/Current Same-Slope Definition

The 2025 corrigendum equation (5.6) and current code instead use:

```text
pi_same[t] = (
    lambda_p pi_p[t] + lambda_w pi_w[t]
) / (lambda_p + lambda_w),
```

or, in gross geometric form:

```text
Pi_p^(lambda_p/(lambda_p+lambda_w))
* Pi_w^(lambda_w/(lambda_p+lambda_w)).
```

Applying these weights to Gali equations (18) and (20) leaves real-wage-gap
coefficient:

```text
(lambda_p^2 - lambda_w^2) / (lambda_p + lambda_w)
= lambda_p - lambda_w.
```

It is zero only in the special case `lambda_p=lambda_w`. Under the pinned
welfare calibration, the independent diagnostic gives:

| Quantity | Value |
| --- | ---: |
| `lambda_p` | `0.02145833333333334` |
| `lambda_w` derived | `0.003652482269503547` |
| Gali price weight | `0.14545454545454545` |
| Gali wage weight | `0.8545454545454546` |
| Gali wage-gap residual | `-4.336808689942018e-19` |
| same-slope price weight | `0.8545454545454546` |
| same-slope wage weight | `0.14545454545454545` |
| same-slope wage-gap residual | `0.017805851063829793` |

The small Gali residual is floating-point cancellation. The same-slope
residual equals `lambda_p-lambda_w` exactly to the tested tolerance.

## Scientific Classification

The evidence establishes three narrow propositions:

1. the historical/pre-fix code matches Gali's cross-weight expression;
2. the current code matches the corrigendum's same-slope expression; and
3. only the cross-weight expression has the Gali equation (36) cancellation
   property under unequal slopes.

It does not establish that the corrigendum is wrong. The nonlinear welfare
experiment may be using, naming, or evaluating an object whose justification
is not exhausted by the equation (36) cancellation argument. That is why the
future runtime must treat both definitions as source-defined comparators.

## Runtime Consequence

A one-definition Table 4 experiment is vetoed. The smallest fair future
runtime has:

- four wage-setting/insurance blocks: EHL Calvo, EHL Rotemberg, SGU Calvo,
  and SGU Rotemberg;
- strict and flexible policy rules;
- both `Gali cross-weight` and `corrigendum/current same-slope` definitions;
- 16 composite cases in total; and
- price-only and wage-only invariant controls that must remain unchanged
  across definition variants.

Matching corrigendum Table 4 under the same-slope branch would establish a
bounded code/result link. It would not by itself validate Gali equation (36),
the welfare model, or the corrigendum's broader qualitative claim.

