# Senior PI Readout: D13

Date: 2026-06-18

D12 found a real reason not to interpret the OccBin paths as economic IRFs:
`mu` and bank net worth were visually enormous. D13 shows only that this
specific `mu` spike is not, by itself, evidence that the NRP-011 `mu` equation
has an immediate sign or denominator defect.

The source of the large `mu` is the capital shadow-value row. BGS normalizes
`nu_k` by the steady-state capital excess-return object `NU_K`, which is small
in this calibration. The resulting coefficient on `rd` and future `rk` is
about 131. Since the diagnostic shock was large enough to force the ZLB, the
normalized shadow-value responses become large.

This means:

```text
do not patch the model yet
do not prune L64 or L68 branches
do not treat D13 as a general L64/L68 or unit-resolution result
do not interpret D12 as a policy IRF
do continue with a normalization-aware shock-size ladder
```

The next useful step is D14: read the existing shock ladder through this
financial-normalization lens and decide whether the remaining issue is only
scaling/communication, or whether a targeted branch comparator is needed.
