# DATA-SG300-146: Helper Expansion Rows V2

Selected node: `DATA-HELPER-EXPANSION-RESOLVER-SUBPLAN-03`
Primary node: `DATA-SG300-OBS`
Operation type: `data_measurement_contract_operation`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

Which YAML observables can be expanded directly into state/helper dependencies without running
pydsge?

## Direct YAML Expansions

From YAML lines 116-120 and 146-157:

| Observable | YAML equation | Dependency class |
| --- | --- | --- |
| `GDP` | `trend + dy`, `dy = y - y(-1)` | current `y`, lag `y(-1)`, intercept |
| `Cons` | `trend + dc`, `dc = c - c(-1)` | current `c`, lag `c(-1)`, intercept |
| `Inv` | `trend + di`, `di = i - i(-1)` | current `i`, lag `i(-1)`, intercept |
| `Wage` | `trend + dw`, `dw = w - w(-1)` | current `w`, lag `w(-1)`, intercept |
| `GZSpread` | `mean_spread + excessreturnkb`, `excessreturnkb = rk(+1)-rb(+1)` | lead `rk(+1)`, lead `rb(+1)`, intercept |

## Claim Delta

The helper-expansion resolver now has concrete row examples. This remains design/documentation work:
no executable resolver or production observation matrix is claimed.
