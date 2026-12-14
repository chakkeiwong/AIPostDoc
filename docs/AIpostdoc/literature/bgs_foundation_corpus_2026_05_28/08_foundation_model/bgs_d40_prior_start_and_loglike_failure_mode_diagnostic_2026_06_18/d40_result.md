# BGS D40 Result: Prior-Start And Loglike Failure-Mode Diagnostic

Date: 2026-06-18

## Verdict

`CLOSED_PASS_WITH_LIMITS_D40_PRIOR_START_FINITE_LOGLIKE_DIAGNOSTIC`

D40 shows that nonfinite prior starts exist but are rare under the bounded
diagnostic seed: 215 of 216 prior starts produced finite `lprob`, one produced
`-inf`, and no likelihood evaluation raised an exception.

## Evidence

| metric | value |
| --- | --- |
| starts evaluated | 216 |
| finite count | 215 |
| nonfinite count | 1 |
| finite fraction | 0.9953703703703703 |
| error count | 0 |
| `-inf` count | 1 |
| nonfinite index | 47 |
| finite log-prob min | `-194527.01422027886` |
| finite log-prob median | `-50219.130416545224` |
| finite log-prob max | `-23989.502522990788` |
| finite log-prob 5 percent quantile | `-78130.31057191896` |
| finite log-prob 95 percent quantile | `-31644.822144162805` |
| evaluation time | about 114 seconds |
| wall time | about 182 seconds |

## Interpretation

The D39 one nonfinite log probability is not evidence of broad setup failure.
It is consistent with rare prior-start invalidity. The next sampler pilot should
use a finite-start prefilter and preserve the rejected starts as diagnostics.

The wide finite log-probability range is expected to matter for sampler
behavior. It is not a convergence or posterior result.

## Non-Claims

D40 ran no MCMC and makes no posterior, convergence, branch-truth, final-model,
counterfactual, or headline QE claim.

## Next Frontier

`BGS_D41_FINITE_START_FILTERED_SHORT_MCMC_PILOT`

Run a still-bounded short sampler pilot using finite-start prefiltering,
package-local backend storage, and explicit no-posterior/non-convergence
boundaries.

