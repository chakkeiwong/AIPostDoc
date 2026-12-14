# D98 Phase Close Record

Date: 2026-06-26

Verdict:

```text
D98_LOAN_QUALITY_SCALE_REPAIR_NODE_NOMINATED
```

D98 asked whether the D94 `rho_lk`/`sig_lk` ridge is plausibly connected to
the source-preserved loan-quality shock scale and the tight `GZSpread`
measurement contract.

The answer is yes, as a repair hypothesis, not as a source-truth claim. The BGS
source YAML and the D90 bridge both preserve:

```text
lamb_k = rho_lk*lamb_k(-1) + 10*e_lk
GZSpread = mean_spread + excessreturnkb
```

The D76/D90 pydsge-matched measurement covariance gives `GZSpread` measurement
standard error `0.02334678064171714`. The D94 transformed-DIME preflight has
`sig_lk` mean `0.54381994027274`, implying effective `10*sig_lk =
5.438199402727401`. That is about `232.93` times the matched `GZSpread`
measurement standard error. Under a simple AR(1) scale approximation at D94
mean `rho_lk = 0.9743877661393465`, the implied loan-quality scale is about
`24.183278250270988`, about `1035.83` times the measurement standard error.

This does not prove the paper's `10*e_lk` is wrong, because `lamb_k` does not
map one-for-one into `GZSpread`. It does justify a package-local sensitivity
node before any more blind sampler-length rung.

Required next frontier:

```text
D99_LOAN_QUALITY_10X_SCALE_SENSITIVITY_AND_RHO_LK_SIG_LK_GEOMETRY_PREFLIGHT
```

Nonclaims: no source YAML/data/model edit, no posterior convergence, no final
BGS truth, no pydsge-Dynare equivalence, no shock extraction, no
counterfactual, and no claim that `lamb_k` maps one-for-one to `GZSpread`.
