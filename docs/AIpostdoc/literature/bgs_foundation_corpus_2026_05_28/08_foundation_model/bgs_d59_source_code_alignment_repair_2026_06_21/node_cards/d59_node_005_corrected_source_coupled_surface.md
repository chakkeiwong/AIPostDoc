# D59 Node 005: Corrected Source-Coupled Surface And Active Retests

Date: 2026-06-21

## Classification

```text
EXPAND_NOW_SOURCE_BACKED
```

## Source/Code Delta

D59 Nodes 001 and 004 found that some D58 source-calibration diagnostics did
not actually remove coupled estimated rows. The corrected source-coupled
surface fixes the following source/YAML calibration values and removes them
from `estimated_params`:

| item | source value | source/code role |
| --- | --- | --- |
| `mean_term_spread` | `0.1975` | steady-state term-spread calibration and `RB` input |
| `mean_spread` | `0.5739` | steady-state GZ-spread calibration and `RK` input |
| `rho_gz` | `0.01` | government spending shock coupling `g = rho_g*g(-1) + e_g + rho_gz*e_z` |

D58-M also tested fixed source values for `phi_y`, `LEV`, `lamb_cbl`, and
`pac`, but not on this corrected coupled surface where source spreads and
source `rho_gz` are truly fixed.

## Hypotheses

| hypothesis | test | interpretation if blocked |
| --- | --- | --- |
| H1 corrected bridge still runs | freeze source spreads and `rho_gz` while keeping the D58M low-`lamb_cbl`, source-`pac` bridge otherwise unchanged | source-row correction itself damages the reduced bridge |
| H2 fully source-fixed six-dimension surface runs | additionally set `phi_y=0.125`, `LEV=2.0`, `rho_g=0.8`, `theta=0.95`, `lamb_cbl=2.0`, `pac=1.0` | the literal source fixed surface is not enough under the current Dynare bridge |
| H3 one-at-a-time active retests classify remaining dimensions | from the corrected bridge, restore one active row at a source-backed start | active failure survives the corrected source-coupled surface |

## Planned Variants

| variant | purpose |
| --- | --- |
| `d59c_bridge45_gzspr_m4cov` | corrected low-`lamb_cbl`/source-`pac` bridge with source spreads and source `rho_gz` fixed |
| `d59c_srcfix45_gzspr_m4cov` | all six D58-blocked dimensions fixed at source/YAML calibration values, with source spreads and source `rho_gz` fixed |
| `d59c_lev_gzspr_m4cov` | active `LEV` retest under corrected source-coupled bridge |
| `d59c_phiy_gzspr_m4cov` | active `phi_y` retest under corrected source-coupled bridge |
| `d59c_theta_gzspr_m4cov` | active `theta` retest under corrected source-coupled bridge |
| `d59c_lcbl_gzspr_m4cov` | active `lamb_cbl` retest under corrected source-coupled bridge, source-calibration start but original prior mean/std |
| `d59c_pac_gzspr_m4cov` | active `pac` retest under corrected source-coupled bridge, source-calibration start but original prior mean/std |

`rho_g` already received the corrected source-spread plus source-`rho_gz`
active retest in D59 Node 004.

## Pass/Block Interpretation

If a variant passes finite/PD, run a bounded mechanics check before any claim.
If it fails, record the localized failure and continue while safe source-backed
nodes remain.

This node does not claim final BGS truth, posterior validity, convergence,
pydsge-Dynare equivalence, or that any fixed value is production-correct.
