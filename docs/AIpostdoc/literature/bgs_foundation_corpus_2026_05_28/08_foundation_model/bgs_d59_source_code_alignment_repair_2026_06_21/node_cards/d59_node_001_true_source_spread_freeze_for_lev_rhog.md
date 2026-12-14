# D59 Node 001: True Source-Spread Freeze For LEV/Rho-G Retests

Date: 2026-06-21

## Classification

```text
EXPAND_NOW_SOURCE_BACKED
```

## Source/Code Evidence

The BGS YAML has both calibrated pre-2008 spread means and estimated-prior rows:

```text
mean_spread      : 0.5739
mean_term_spread : 0.1975
mean_term_spread : [gamma,0.5,0.1]
mean_spread      : [normal,0.5,0.1]
```

D58-J intended to test source-calibrated fixed spread means, but inspection of
the generated `.mod` files shows the spread rows remained active in
`estimated_params`. The resulting mode files still estimated
`mean_term_spread` and `mean_spread`.

This creates a repairable D58 test mismatch:

```text
assignment changed != parameter truly fixed
```

## Why This Is Legitimate D59 Expansion

D58 active `LEV` and `rho_g` failures are both entangled with spread curvature:

| dimension | D58 evidence |
| --- | --- |
| `LEV` | finite Hessian but non-PD; weak direction dominated by `LEV` and `mean_term_spread`; dropping `mean_term_spread` repairs principal submatrix |
| `rho_g` | finite Hessian but non-PD; dropping `mean_term_spread` or `mean_spread` repairs principal submatrix |

Therefore a true source-spread freeze is the closest delta move with a concrete
source/code rationale.

## Authorized Variants

| variant | baseline | true-fixed rows | active restored row | start value rationale |
| --- | --- | --- | --- | --- |
| `d59a_lev_srcspr_start2_m4cov` | D58M source-`pac` bridge | `mean_term_spread=0.1975`, `mean_spread=0.5739` | `LEV` | source calibration `LEV=2.00` |
| `d59a_lev_srcspr_start3_m4cov` | D58M source-`pac` bridge | `mean_term_spread=0.1975`, `mean_spread=0.5739` | `LEV` | Dynare/pydsge prior mean `LEV=3.0` |
| `d59a_rhog_srcspr_start08_m4cov` | D58M source-`pac` bridge | `mean_term_spread=0.1975`, `mean_spread=0.5739` | `rho_g` | source calibration `rho_g=0.8` |
| `d59a_rhog_srcspr_start05_m4cov` | D58M source-`pac` bridge | `mean_term_spread=0.1975`, `mean_spread=0.5739` | `rho_g` | prior mean `rho_g=0.5` |

Run order: start with `LEV` source-calibration start, then `rho_g`
source-calibration start. The prior-mean starts are successor nodes only if the
source-calibration start blocks in a way that leaves start-value ambiguity live.

## Stop/Continue Rule

If a true source-spread freeze variant passes finite/PD, run a tiny mechanics
check and update the current-best code/doc candidate. If it fails, record the
localized blocker and continue to the next source-backed node while timebox
remains.

## Nonclaims

This node does not claim that spread means should be fixed in the final model.
It tests whether a D58 code-generation mismatch masked a source-calibrated
repair path for `LEV` or `rho_g`.

