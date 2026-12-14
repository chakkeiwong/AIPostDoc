# D59 Node 007: Spread-Start Localization

Date: 2026-06-21

## Classification

```text
EXPAND_NOW_SOURCE_BACKED_START_LOCALIZATION
```

## Trigger

D59 Node 006 found that source `rho_gz=0.01` alone preserves the finite/PD
diagnostic bridge, while fixing source spread rows does not:

| variant | result | interpretation |
| --- | --- | --- |
| `d59d_gzonly47_m4cov` | finite/PD pass | source `rho_gz` alone does not break the reduced bridge |
| `d59d_spronly46_m4cov` | finite mode, nonfinite Hessian | both source spread means break curvature under the current bridge |
| `d59d_termonly47_m4cov` | finite mode, nonfinite Hessian | source `mean_term_spread=0.1975` is a leading spread-block suspect |
| `d59d_spreadonly47_m4cov` | initial likelihood/BK failure | source `mean_spread=0.5739` cannot yet be classified because the active companion `mean_term_spread` starts from the D58 mode |

The inherited D58 start has:

```text
mean_term_spread ~= 1.1906
mean_spread      ~= 0.2866
```

The source/prior anchors are:

```text
mean_term_spread source = 0.1975, prior mean = 0.5
mean_spread      source = 0.5739, prior mean = 0.5
```

## Source/Code Rationale

The spread rows enter steady-state and model-local expressions directly:

```text
RB = R + mean_term_spread/100
RK = RB + mean_spread/100
QB = r_c/(RB-mat)
GZSpread = mean_spread + excessreturnkb
```

Thus a large inherited start for an active companion spread row can change the
initial determinacy and likelihood check. A bounded start-localization pass is
legitimate before classifying the source `mean_spread` row as structurally
blocked.

## Planned Variants

| variant | fixed source row | active companion start override | question |
| --- | --- | --- | --- |
| `d59e_spreadonly_termsrc47_m4cov` | `mean_spread=0.5739` | `mean_term_spread=0.1975` | does source-consistent term-spread start rescue source `mean_spread` from the BK launch failure? |
| `d59e_spreadonly_termprior47_m4cov` | `mean_spread=0.5739` | `mean_term_spread=0.5` | does prior-consistent term-spread start rescue source `mean_spread` from the BK launch failure? |
| `d59e_termonly_spreadsrc47_m4cov` | `mean_term_spread=0.1975` | `mean_spread=0.5739` | does source-consistent spread start change the nonfinite-Hessian result for source `mean_term_spread`? |
| `d59e_termonly_spreadprior47_m4cov` | `mean_term_spread=0.1975` | `mean_spread=0.5` | does prior-consistent spread start change the nonfinite-Hessian result for source `mean_term_spread`? |

## Pass/Block Interpretation

If the `spreadonly` start-repaired variants pass, the previous BK failure was a
start artifact and `mean_spread` remains viable for later source-backed testing.
If they still fail before or after optimization, source `mean_spread` is a live
spread-blocker under the current bridge.

If the `termonly` start-repaired variants still fail finite/PD, the
`mean_term_spread` source row is a robust blocker under the current bridge. If
one passes, D59 must treat the prior/source start difference as a material local
mode-selection issue.

No final BGS, posterior validity, pydsge-Dynare equivalence, or convergence
claim follows from Node 007.
