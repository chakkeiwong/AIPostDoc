# D58-I pac Repair Result

Date: 2026-06-21

## Verdict

```text
ACTIVE_PAC_UNRESOLVED_FIXED_PAC_050_REDUCED_SURFACE_PASSES
```

D58-I found a source-backed reduced diagnostic repair, but not a full
54-parameter restoration.

## Source Witness

The source YAML has:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
pac*BH*bh = (RB/R)*(rb(+1)-rd)
pac : 1  # hhs portfolio adjustment costs (calibration by GK=1)
pac : [gamma,2.0,4.0]
```

The visible Dynare bridge equations match the YAML equations. No equation edit
is justified from this pass.

## Diagnostic Results

| variant | result | interpretation |
| --- | --- | --- |
| `d58_w48_ablate_pac_m4cov` | fail: 625 nonfinite Hessian entries | fixed `pac=0.1000000597` breaks the W48 covariance surface |
| `d58i_w48_pac_fixed025_m4cov` | fail: 188 nonfinite Hessian entries | increasing fixed `pac` weakens but does not remove the low-pac pathology |
| `d58i_w48_pac_fixed050_m4cov` | pass: `hh=2304/2304`, Cholesky pass, min eigenvalue `0.7181005796` | fixed `pac=0.50` is finite/PD |
| `d58i_w48_pac_fixed200_m4cov` | fail: finite but non-PD; min eigenvalue `-6470.2341` | high fixed `pac` shifts failure into spread/term-spread curvature |
| `d58i_w49_pac_lb050_m4cov` | fail: active `pac=0.5000000011`, 97 nonfinite entries | active `pac` pins at the lifted lower bound |
| `d58i_w49_pac_lb075_m4cov` | fail: active `pac=0.7500005690`, 97 nonfinite entries | active `pac` pins at the lifted lower bound |

## Tiny Mechanics

The passing fixed-`pac=0.50` surface was consumed by a bounded 40-draw mechanics
run:

| check | result |
| --- | --- |
| variant | `d58i_w48_pac_fixed050_mh40` |
| chain shape | `40 x 48` |
| finite draws | `1920/1920` |
| finite log posterior values | `40/40` |
| accepted draws | `38/40` |
| acceptance ratio | `95%` |
| mechanics gate | pass |
| marginal density warning | modified harmonic mean reports `-Inf`; explanatory only for MH40 |

## Current Package-Local Diagnostic Surface

The best D58-I pac-specific diagnostic surface is:

```text
local_inputs/d58i_w48_pac_fixed050_m4cov.mod
local_inputs/d58i_w48_pac_fixed050_m4cov/Output/d58i_w48_pac_fixed050_m4cov_mode.mat
```

This surface is still reduced W48. It fixes `pac=0.50`; it does not restore
`pac` as an estimated parameter.

## Next Source-Backed Node

The next D58 node is `LEV`/spread normalization:

1. `LEV` active restoration previously produced a finite but non-PD Hessian
   with a negative direction dominated by `LEV`.
2. Fixed `pac=2.0` produced a finite but non-PD Hessian with a negative
   direction dominated by `mean_term_spread` and `mean_spread`.
3. Source YAML ties these quantities through `RB = R + mean_term_spread/100`,
   `RK = RB + mean_spread/100`, `N_Y=(KB_Y+QB*BB_Y)/LEV`, and the leverage
   identity.

## Non-Claims

No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence,
shock extraction, counterfactual, or final parameter estimate is claimed.
