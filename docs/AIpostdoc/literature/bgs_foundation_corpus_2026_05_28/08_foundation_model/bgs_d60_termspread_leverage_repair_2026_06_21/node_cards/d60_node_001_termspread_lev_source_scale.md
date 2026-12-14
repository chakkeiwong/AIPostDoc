# D60 Node 001: Term-Spread / LEV Source-Scale Probe

Date: 2026-06-21

## Question

Does the remaining active-`LEV` failure reflect a source-scale or steady-state
mismatch in the chain:

```text
mean_term_spread -> RB -> QB -> N_Y/D_Y -> leverage identity
```

## Source Basis

- YAML line 170: `RB = R + mean_term_spread/100`.
- YAML line 186: `QB = r_c/(RB-mat)`.
- YAML lines 191-192: `N_Y` and `D_Y` use `QB` and `LEV`.
- YAML line 114: dynamic leverage identity.
- Source calibration: `LEV=2.00`, `mean_term_spread=0.1975`.
- Priors: `LEV ~ normal(3.0,1.0)`, `mean_term_spread ~ gamma(0.5,0.1)`.

## Allowed Variants

| variant family | change | purpose |
| --- | --- | --- |
| source-LEV fixed | fix `LEV=2.00`, keep `mean_term_spread` active | asks whether source leverage itself is compatible with D59F when not estimated |
| active-LEV with D59F term-spread freeze | restore active `LEV`, fix `mean_term_spread` at D59F passing mode `0.9503638092399921` | separates active `LEV` from active term-spread curvature |
| active-LEV with source/prior term-spread starts | restore active `LEV`, keep active term-spread but start at source/prior/D59F mode | start sensitivity only; not final evidence |

## Forbidden

```text
source YAML/data/model edits
equation edits
blind optimizer grid branching
posterior/MCMC
final BGS truth claims
```

## Promotion Boundary

This node can nominate a better diagnostic base or classify a source-scale
blocker. It cannot certify final code/doc or BGS correctness.

