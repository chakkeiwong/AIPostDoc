# D59 Node 009: Six-Blocker Retests From D59F Base

Date: 2026-06-21

## Classification

```text
EXPAND_NOW_SOURCE_BACKED_ONE_AT_A_TIME_RETESTS
```

## Trigger

D59F established a better finite/PD source-aligned base:

```text
d59f_spreadgz_termsrc46_m4cov
fixed source mean_spread = 0.5739
fixed source rho_gz = 0.01
active mean_term_spread optimized near 0.9504
finite/PD pass, min eigenvalue 0.7302
```

This base removes the D58 spread-row mismatch and the `rho_gz` source mismatch
without forcing source `mean_term_spread=0.1975`, which D59 classified as a
robust nonfinite-Hessian blocker under the current bridge.

## Planned Variants

| variant | restored active row | source/calibration start | question |
| --- | --- | --- | --- |
| `d59g_phiy_from_f46_m4cov` | `phi_y` | `0.125` | does policy-rule level response remain blocked after spread/`rho_gz` repair? |
| `d59g_lev_from_f46_m4cov` | `LEV` | `2.0` | does leverage remain blocked once `mean_spread` and `rho_gz` are source-fixed but `mean_term_spread` remains active? |
| `d59g_rhog_from_f46_m4cov` | `rho_g` | `0.8` | does government-spending persistence remain blocked once `rho_gz` is source-fixed? |
| `d59g_theta_from_f46_m4cov` | `theta` | `0.95` | does banker survival remain blocked under the improved base? |
| `d59g_lcbl_from_f46_m4cov` | `lamb_cbl` | `2.0` | does the CBL shadow-value scale remain blocked under the improved base? |
| `d59g_pac_from_f46_m4cov` | `pac` | `1.0` | does portfolio-adjustment cost remain blocked under the improved base? |

## Pass/Block Interpretation

A pass nominates that dimension for a later combination ladder. A failure keeps
that dimension in the D59 remaining-blocker table and must include the exact
runtime/Hessian failure class.

No final BGS, posterior validity, pydsge-Dynare equivalence, or convergence
claim follows from Node 009.
