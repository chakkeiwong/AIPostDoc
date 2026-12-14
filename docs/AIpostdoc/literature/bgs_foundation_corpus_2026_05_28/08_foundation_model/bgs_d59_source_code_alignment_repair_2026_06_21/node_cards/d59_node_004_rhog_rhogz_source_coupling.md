# D59 Node 004: Rho-G / Rho-GZ Source Coupling

Date: 2026-06-21

## Source/Code Delta

The BGS YAML government spending process is not a one-parameter process:

```text
g = rho_g*g(-1) + e_g + rho_gz*e_z
```

The source calibration block sets:

```text
rho_g  = 0.8
rho_gz = 0.01
```

The estimation prior block instead estimates:

```text
rho_g  : [beta,0.5,0.20]
rho_gz : [normal,0.5,0.25]
```

D58-N found active `rho_g` finite but non-PD on the source-`pac` bridge.
D59-A corrected the earlier spread-freeze mistake and found that active
`rho_g`, with true source-spread freezes, still fails:

| variant | result |
| --- | --- |
| `d59a_rhog_spr08_m4cov` | long optimizer run, `rho_g` moves to about `0.998`, Hessian nonfinite |
| `d59a_rhog_spr05_m4cov` | Octave runtime failure before mode artifact |

This leaves a source-backed ambiguity: perhaps `rho_g` cannot be interpreted
separately from `rho_gz` because the YAML equation couples them directly, and
`rho_gz` is estimated far away from its source calibration in the reduced
bridges.

## Hypothesis

`rho_g` restoration should be retested with:

```text
mean_term_spread = 0.1975
mean_spread      = 0.5739
rho_gz           = 0.01
```

and active `rho_g`, because these are source/code deltas tied to the same
shock equation and the D59-A corrected spread-freeze node.

## Planned Variants

| variant | active parameter | fixed source-coupled values | start |
| --- | --- | --- | --- |
| `d59b_rg08_gz01_spr_m4cov` | `rho_g` | `rho_gz=0.01`, source spreads | source calibration `rho_g=0.8` |
| `d59b_rg05_gz01_spr_m4cov` | `rho_g` | `rho_gz=0.01`, source spreads | prior mean `rho_g=0.5` |

## Pass/Block Interpretation

If a variant passes finite/PD, run a tiny mechanics check before any claim.
If it fails, classify `rho_g` as not repaired by true source-spread plus
source-`rho_gz` coupling under the current source-`pac`/low-`lamb_cbl` bridge.

This node makes no final BGS, posterior-validity, or pydsge-Dynare equivalence
claim.
