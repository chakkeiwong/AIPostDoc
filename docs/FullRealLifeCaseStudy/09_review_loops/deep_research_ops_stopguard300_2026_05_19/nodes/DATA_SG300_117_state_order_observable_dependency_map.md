# DATA-SG300-117: State-Order Observable Dependency Map

Date: 2026-05-20
Operation id: `OP-117`
Selected node: `CH-DATA-STATE-ORDER-OBS-MATRIX-02`
Primary node: `DATA-SG300-OBS`
Target chapter: Data and measurement
Review target: `chapter_package`

## Research Question

Which YAML observables depend on direct states, helper variables, lags, or leads?

## Dependency Classes

| Observable | YAML expression | Dependency class |
| --- | --- | --- |
| `GDP` | `trend + dy` | helper growth `dy=y-y(-1)` |
| `Cons` | `trend + dc` | helper growth `dc=c-c(-1)` |
| `Inv` | `trend + di` | helper growth `di=i-i(-1)` |
| `Lab` | `mean_l + l` | direct current state plus intercept |
| `Infl` | `mean_Pi + Pi` | direct current state plus intercept |
| `Wage` | `trend + dw` | helper growth `dw=w-w(-1)` |
| `FFR` | steady nominal rate constant plus `r` | direct current state plus constant |
| `CB_Bonds_10Y` | `eps_qe_b_GDP` | direct current QE state |
| `CBL` | `cbl` | direct current liquidity state |
| `CB_Loans` | `eps_qe_k_GDP` | direct current QE state |
| `GZSpread` | `mean_spread + excessreturnkb` | helper with lead terms `rk(+1)-rb(+1)` |

## Claim Delta

The data branch now has a state-order dependency map. Production observation matrix remains blocked
because helper expansion and solved-state ordering are not emitted.
