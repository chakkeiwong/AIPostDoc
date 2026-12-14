# D56C-NODE-001 Boundary-Parameter Hessian And Optimizer Route

Date: 2026-06-20

Work order ID: `BGS-D56C-DYNARE-MODE-COVARIANCE-PROTOCOL`

## Discovery

The first D56-C real mode/covariance run using `mode_compute=5` exited 0 and
wrote `local_inputs/d56c_mode/Output/d56c_mode_mode.mat`, but the generated
Hessian `hh` failed the D56-C primary evidence gate:

```text
xparam1_numel=52
parameter_names_rows=52 cols=1
hh_size=52x52
xparam1_finite=52/52
hh_finite=2500/2704
fval=1065.49039486
```

The nonfinite Hessian entries concentrate on rows/columns for:

```text
rho_g
lamb_cbl
```

The Dynare results table also reports:

```text
rho_g mode = 0.9979, upper bound = 0.999
lamb_cbl mode = 0.1000, lower bound = 0.1
all reported posterior s.d. = NaN
Log data density [Laplace approximation] is NaN
```

## Classification

| field | value |
| --- | --- |
| node class | `EXPAND_NOW` |
| reason | The mode run produced a real mode but failed the covariance/Hessian gate. Trying one alternative Dynare optimizer/Hessian route is directly inside the D56-C objective and does not require source edits, prior changes, long posterior, shock extraction, or final claims. |
| forbidden repair | Freezing `rho_g` or `lamb_cbl`, changing prior bounds, changing prior families, changing data, or editing source model/YAML. Those are prior/model policy changes and require a later reviewed plan. |
| approved repair | Create a package-local `d56c_mode6.mod` variant that differs only by Dynare mode route (`mode_compute=6`) and run the same bounded parser/mode/covariance inspection. |

## Supervisor Disposition

```text
APPROVE_EXPAND_NOW_WITHIN_D56C
```

The approved expansion is one bounded alternative optimizer/Hessian attempt.
If the alternative run fails to produce finite positive-definite covariance,
D56-C must close as a mode/covariance blocker and must not run the short MH
confirmation.
