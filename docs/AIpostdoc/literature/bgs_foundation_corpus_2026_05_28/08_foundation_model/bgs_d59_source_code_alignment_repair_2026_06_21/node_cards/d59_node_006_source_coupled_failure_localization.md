# D59 Node 006: Source-Coupled Failure Localization

Date: 2026-06-21

## Classification

```text
EXPAND_NOW_SOURCE_BACKED_AFTER_D59C_BRIDGE_FAILURE
```

## Trigger

D59 Node 005 found that the corrected source-coupled 45-parameter bridge
finishes optimization but fails the finite/PD covariance gate:

```text
d59c_bridge45_gzspr_m4cov: hh=1936/2025, 89 nonfinite entries
d59c_srcfix45_gzspr_m4cov: hh=1936/2025, 89 nonfinite entries
```

This means one-at-a-time active retests from that failed bridge would not be
clean evidence. The next closest-known-answer move is to localize which
source-fixed row or row family makes the previously passing source-`pac` bridge
fail.

## Source/Code Delta

The source-coupled rows are:

| row | source value | role |
| --- | --- | --- |
| `mean_term_spread` | `0.1975` | `RB = R + mean_term_spread/100` |
| `mean_spread` | `0.5739` | `RK = RB + mean_spread/100`, `GZSpread` mean |
| `rho_gz` | `0.01` | `g = rho_g*g(-1) + e_g + rho_gz*e_z` |

The D58/D59 passing reduced bridge leaves all three rows active. D59C fixed
all three and failed. D59D isolates them.

## Planned Variants

| variant | rows fixed and removed from `estimated_params` | active count | question |
| --- | --- | --- | --- |
| `d59d_gzonly47_m4cov` | `rho_gz=0.01` | 47 | does source `rho_gz` alone break the source-`pac` reduced bridge? |
| `d59d_spronly46_m4cov` | `mean_term_spread=0.1975`, `mean_spread=0.5739` | 46 | do true source-spread means alone break the source-`pac` reduced bridge? |
| `d59d_termonly47_m4cov` | `mean_term_spread=0.1975` | 47 | is the term-spread mean the main source-spread blocker? |
| `d59d_gzonly_term47_m4cov` | `rho_gz=0.01`, `mean_term_spread=0.1975` | 46 | if single rows pass, does their pair fail? |

`d59d_spreadonly47_m4cov` is recorded as a successor if the first three do not
localize the failure. It can be built and run if time remains.

## Pass/Block Interpretation

If `d59d_gzonly47_m4cov` passes and `d59d_spronly46_m4cov` fails, the blocker
is spread-mean/source-spread localization. If the reverse holds, the blocker is
the government-shock source coupling. If both fail, the passing reduced bridge
depends on estimating both source-spread and `rho_gz` rows away from source
calibration, and final-code work must treat the current reduced bridge as
diagnostic only.

No final BGS, posterior-validity, convergence, or pydsge-Dynare equivalence
claim follows from this node.
