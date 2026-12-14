# HH-SG300-132: Household Portfolio Timing And Return Boundary

Selected node: `CH-HH-PORTFOLIO-FOC-TIMING-02`
Primary node: `HH-SG300-PORTFOLIO`
Operation type: `primitive_derivation_operation`
Target chapter: Household block
Review target: `chapter_package`

## Research Question

What timing and return-object boundary prevents C.55/C.56 from becoming a full primitive
household-portfolio proof?

## Admitted Local Shape

The safe local shape is:

```text
adjustment_cost_curvature * stock_deviation
= gross_return_ratio * expected excess return over deposits.
```

YAML operationalizes this as:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

## Boundary Conditions

| Boundary object | Status | Reason |
| --- | --- | --- |
| current stock choice | `admitted_local` | C.2 has current `Kh,t`, `Bh,t` with adjustment costs. |
| return realization timing | `blocked` | rendered C.55/C.56 use future return notation; branch timing must match `rk(+1)`/`rb(+1)`. |
| deposit return timing | `admitted_local_with_review_debt` | YAML uses current `rd`; the rendered FOC must be read against C.3/C.53. |
| adjustment curvature naming | `admitted_local` | rendered `kappa` maps to YAML `pac` as a candidate convention. |
| RANK/H2M split | `not_applicable_to_local_RANK_portfolio` | the current source is RANK; H2M extension is a separate branch. |

## Claim Delta

C.55/C.56 are now a distinct local household candidate rather than a vague missing full-household
block. The timing boundary remains open and should be tested against diagnostic `.mod` branch
lead/lag conventions.
