# Senior PI Readout: BGS D73

Date: 2026-06-22

## Bottom Line

D73 found the main reason the previous pydsge-Dynare objective comparison looked
bad for D64. Dynare was evaluating the D64 candidate with zero measurement
error covariance, while the pydsge parity frontier used a nonzero QE
measurement covariance `filter.R`.

After putting that same covariance into Dynare as calibrated observable
measurement error and using `lik_init=1`, the likelihoods agree to within about
`0.22` log units for D64 and `0.26` for D63. The remaining posterior gap is the
known prior-density normalization difference between pydsge and Dynare.

## Concrete Numbers

| candidate | pydsge lprob | Dynare calibrated-H objective | posterior residual | likelihood residual after prior accounting |
| --- | ---: | ---: | ---: | ---: |
| D63 | -1330.7545 | -1332.9666 | 2.2121 | 0.2622 |
| D64 | -1112.8904 | -1115.2925 | 2.4021 | 0.2217 |

This is a successful accounting repair of the D64 objective mismatch.

## What This Means

The D64 candidate should not be rejected on the old objective mismatch. The
large mismatch was mostly a measurement covariance convention difference, not a
new equation-level failure.

The useful final code path is now:

```text
Dynare finite-family candidate
+ calibrated observable measurement covariance matching pydsge filter.R
+ lik_init=1 for objective-accounting comparisons
```

## What This Does Not Mean

This does not prove the unique BGS model. It does not solve active
`lamb_cbl`. It does not establish posterior convergence, shock extraction, or
counterfactual readiness.

## Recommended Next Step

Run D74: assemble the final matched finite-family code and report. The report
should be readable as the current endpoint:

- current best code paths;
- calibrated-H measurement covariance contract;
- pydsge-Dynare objective-accounting certificate;
- exact unresolved blockers;
- explicit nonclaims.
