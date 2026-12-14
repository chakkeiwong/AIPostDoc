# Financial Normalization Interpretation

Date: 2026-06-18

## Key Pattern

For the D10 nonbinding shock ladder, financial variables scale linearly with
shock size:

| shock | binding count | `max_abs(mu)` | `max_abs(mu)/abs(shock)` | `max_abs(n)/abs(shock)` |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 |
| -0.25 | 0 | 18.9079990739 | 75.6319962956 | 13.7389535281 |
| -0.50 | 0 | 37.8159981478 | 75.6319962956 | 13.7389535281 |
| -0.75 | 0 | 56.7239972217 | 75.6319962956 | 13.7389535281 |
| -1.00 | 0 | 75.6319962956 | 75.6319962956 | 13.7389535281 |
| -1.25 | 0 | 94.5399953695 | 75.6319962956 | 13.7389535281 |
| -1.50 | 1 | 112.909208369 | 75.2728055795 | 13.6643013672 |
| -1.75 | 1 | 128.301424885 | 73.3150999342 | 13.2461161452 |
| -2.00 | 1 | 140.488763827 | 70.2443819137 | 12.5985786808 |

The nonbinding region is exactly proportional in the saved D10 outputs. The
near-threshold and binding region remains monotone, but per-shock ratios taper
after the actual rate is clamped by the lower-bound regime.

## Near-Threshold Horizon-32 Check

D11 horizon-32 confirms the same result near the threshold:

| shock | binding count | `max_abs(mu)` | `max_abs(mu)/abs(shock)` |
| ---: | ---: | ---: | ---: |
| -1.25 | 0 | 94.5399953695 | 75.6319962956 |
| -1.30 | 0 | 98.3215951843 | 75.6319962956 |
| -1.35 | 0 | 102.103194999 | 75.6319962956 |
| -1.40 | 0 | 105.884794814 | 75.6319962956 |
| -1.45 | 1 | 109.607929513 | 75.591675526 |
| -1.50 | 1 | 112.909208369 | 75.2728055795 |

## Interpretation

The D12 magnitude issue is a scale/communication problem for diagnostic
shocks, not an immediate branch-repair signal.

The D10/D11 saved ladders show:

1. `mu` and `nu_k` are large even for nonbinding shocks because the model's
   linearized financial shadow values are normalized by small steady-state
   excess-return objects.
2. The responses are proportional in the nonbinding linear region.
3. The kink at the ZLB changes per-shock ratios, as expected for a regime
   switch, but does not create a discontinuous or sign-flipped financial block.
4. `lamb_k` remains zero under the `e_r`-only ladder, so this ladder does not
   test the exogenous capital-divertibility shock channel.
5. D14 does not clear L64/L68 for all future dynamic questions; it only says
   the financial magnitude ladder does not require immediate L64/L68 repair.

## Practical Scaling Contract

Future path tables should label financial shadow-value variables as raw
linearized percentage-style variables with source normalization. A useful
runtime report should always include:

```text
shock value
shock multiple relative to sig_r
binding count
raw max_abs(mu), nu_k, n, lev
per-abs-shock max ratios
whether the ZLB regime binds
explicit statement that the table is diagnostic, not policy IRF evidence
```

