# Senior PI Readout: D70

Date: 2026-06-22

D70 found a real pydsge sample-window issue, but it is not the main explanation
for the Dynare-pydsge likelihood gap.

The author-style pydsge window `start='1973Q1', end='2019Q4'` loads 186 rows and
stops at 2019Q3 under our corrected timestamp index. Explicitly using
`1973-04-01` to `2019-10-01`, or using `end='2019'`, loads all 187 rows and
matches Dynare `nobs=187`.

The repaired 187-row pydsge evaluation is finite for both D63 and D64, but the
gap to Dynare becomes larger:

| candidate | author-window pydsge `lprob` gap | repaired 187-row `lprob` gap |
| --- | ---: | ---: |
| D63 | 350.87 | 432.25 |
| D64 | 303.82 | 320.73 |

So the row-count mismatch is fixed as an accounting problem, but it does not
solve the model/code matching problem. The next major debugging front should be
D71: compare pydsge's default TEnKF/reduced-form likelihood and measurement
covariance against Dynare's linear Kalman likelihood setup.

No final BGS truth, posterior validity, convergence, or equivalence claim is
supported yet.
