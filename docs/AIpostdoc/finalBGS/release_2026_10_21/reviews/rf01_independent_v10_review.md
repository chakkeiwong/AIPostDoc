# RF01 independent scoped review, frozen v10

The root-authored RF01 correction passes for the conditional **linear** update it states. The exact source and individually opened physical pages 229–232 were checked against PDF SHA256 `32c97afe73407b3786cc6e1226919859a8716f475c5a6a42bfbfada47cebc458`.

Writing conditional centered quantities as dx and dz, the mean-square loss of the affine predictor is E[dx²|I] − 2K E[dx dz|I] + K² E[dz²|I]. Its minimizer is conditional covariance divided by positive conditional observation variance. This is the printed gain. The manuscript now distinguishes the random hidden state and noisy observation from their prior means and from the realized datum. It resets the observation notation before the ensemble formula, which retains the prior ensemble, centered anomalies, observation noise and rank condition.

The adjacent explanation correctly reserves exact Kalman recursion for the linear Gaussian case. A best linear update need not equal a nonlinear posterior mean. No clipping or lost equation was found in the inspected context.

**OPEN07 remains present in v10:** the preceding single-equation cross-reference names only equation 11.21 rather than the pair 11.20–11.21. A later build must close that separately. RF04 remains withdrawn; it is not a required repair.

This is independent review of RF01, which the root authored. Earlier central C repairs authored by this reviewer remain author preservation/self-review where applicable. No model or filter was run, and nonlinear EnKF exactness is not established by this local result.
