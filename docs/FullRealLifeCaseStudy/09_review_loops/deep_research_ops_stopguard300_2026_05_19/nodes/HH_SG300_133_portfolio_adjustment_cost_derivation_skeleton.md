# HH-SG300-133: Portfolio Adjustment-Cost Derivation Skeleton

Selected node: `CH-HH-PORTFOLIO-FOC-TIMING-02`
Primary node: `HH-SG300-PORTFOLIO`
Operation type: `primitive_derivation_operation`
Target chapter: Household block
Review target: `chapter_package`

## Research Question

What primitive derivation skeleton would generate the C.55/C.56 portfolio FOCs?

## Skeleton

For an asset `A_t` with price `Q_t`, steady stock `A`, quadratic portfolio cost
`(kappa/2)(A_t - Abar)^2`, and gross return `R^A_{t+1}`, the household FOC has the schematic form:

```text
current marginal cost of increasing A_t
= expected discounted payoff premium relative to deposits.
```

Around a steady state with the portfolio cost inactive at the target stock, the first-order
linearized condition has the candidate form:

```text
kappa*A*a_t = (R_A/R_D) * (rA_{t+1} - rd_t)
```

where `a_t` is the log deviation of the household asset stock.

## Mapping To BGS

| Skeleton object | Capital candidate | Bond candidate |
| --- | --- | --- |
| stock | `KH*kh` | `BH*bh` |
| curvature | `pac` | `pac` |
| gross return ratio | `RK/R` | `RB/R` |
| excess return | `rk(+1)-rd` | `rb(+1)-rd` |

## Missing Primitive Detail

This is a derivation skeleton, not a full proof. The current local source does not provide a
complete symbolic differentiation packet for the exact long-term bond price object and the
portfolio-cost normalization. That missing packet becomes the next child if this branch is selected
again.

## Claim Delta

The chapter can use C.55/C.56 as local candidate FOCs with a clear primitive skeleton and timing
debt.
