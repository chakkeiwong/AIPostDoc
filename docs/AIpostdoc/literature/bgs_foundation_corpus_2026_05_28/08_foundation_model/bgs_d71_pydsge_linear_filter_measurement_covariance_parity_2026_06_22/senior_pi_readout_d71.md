# Senior PI Readout: D71

Date: 2026-06-22

D71 produced the first genuinely close pydsge-Dynare likelihood bridge.

Using the D70 repaired 187-row sample, the default pydsge route still misses by
hundreds of log-prob units. But switching pydsge to `linear=True` KalmanFilter
and using the downloaded QE author-script measurement covariance scaling brings
the gaps down to:

| candidate | absolute `lprob` gap |
| --- | ---: |
| D63 | 23.95 |
| D64 | 25.79 |

This is not final equivalence, but it is a major narrowing. The remaining
frontier is no longer broad model debugging. It is D72: objective accounting and
measurement-error bridge review.

Important caveat: the Dynare candidates have structural shock priors but no
explicit measurement-error priors matching pydsge `filter.R`. That may be the
next package-local bridge to test, after source/code rationale.
