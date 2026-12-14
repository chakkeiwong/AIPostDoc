# D73 Node 002: Calibrated H Mode-Preserving Probe

Question: can the pydsge QE `filter.R` covariance be represented in Dynare
without changing the existing Bayesian mode-file dimension?

Source/code rationale:

- Dynare's `dsge_likelihood.m` takes measurement covariance `H` as a likelihood input.
- Dynare's `set_measurement_errors.m` and `set_all_parameters.m` preserve a calibrated
  `M_.H` unless measurement errors are added as estimated parameters.
- D73 Node 001 showed that `estimated_params` measurement-error rows parse but change
  the Bayesian parameter structure and block the comparison.
- This node therefore tests only routes that keep the original mode vector intact:
  observable variances in the `shocks` block if accepted by the preprocessor, and a
  package-local generated-driver `M_.H` injection before `dynare_estimation`.

Boundary: package-local no-MCMC diagnostics only. This node can classify the remaining
D64 mismatch but cannot certify final BGS truth, posterior validity, convergence, or
pydsge-Dynare equivalence.
