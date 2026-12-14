# D99 Phase Close Record

Date: 2026-06-26

Verdict:

```text
D99_LOAN_QUALITY_SCALE_SENSITIVITY_NOT_SUPPORTED_MOVE_TO_QE_ROOT_NODE
```

D99 tested the D98 scale-repair hypothesis in package-local copies only. It
compared the source-preserved D75-D restricted pydsge surface with:

```text
lamb_k = rho_lk*lamb_k(-1) + 10*e_lk
```

against a diagnostic package-local 1x sensitivity:

```text
lamb_k = rho_lk*lamb_k(-1) + e_lk
```

The test was intentionally narrow: same data, same projected mode, same
measurement covariance, same priors, and a single declared YAML row change.

Both variants passed setup and finite-log-probability gates:

| variant | finite log probs | accepted moves | max smoke R-hat | `rho_lk` R-hat | `sig_lk` R-hat |
| --- | ---: | ---: | ---: | ---: | ---: |
| source10 | `8192/8192` | `2921` | `1.7782` | `1.6078` | `1.5936` |
| scale1 | `8192/8192` | `2953` | `2.0051` | `1.6659` | `1.9879` |

The package-local 1x scale sensitivity did not improve the `rho_lk`/`sig_lk`
geometry; it worsened the short smoke diagnostics. Therefore the D98 scale
hypothesis is not supported as the next repair direction.

Required next frontier:

```text
D97_HYP_02_QE_BOND_ROOT_MEASUREMENT_AUDIT
```

This should inspect `rootb1/rootb2`, `rho_qe_b1`, `rho_qe_b2`, root ordering,
stationarity/boundary handling, and `CB_Bonds_10Y` measurement before another
sampler-length rung.

Nonclaims: no source truth claim, no posterior convergence, no posterior
validity, no pydsge-Dynare equivalence, no final BGS code/doc gate pass, no
shock extraction, and no counterfactual readiness.
