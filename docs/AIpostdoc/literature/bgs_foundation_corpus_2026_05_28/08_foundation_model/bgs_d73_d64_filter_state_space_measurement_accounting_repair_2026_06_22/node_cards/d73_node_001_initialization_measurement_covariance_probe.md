# D73 Node 001: Initialization And Measurement Covariance Probe

Question: can a Dynare built-in initialization variant or a fixed measurement-error
bridge explain the D64-only D72 mismatch?

Source/code rationale:

- pydsge KalmanFilter initializes `P` from a Lyapunov equation when `init_cov` is
  absent.
- Dynare `lik_init=1` uses a Lyapunov initialization, `lik_init=2` uses a large
  Harvey-scale diagonal covariance, and `lik_init=4` uses a steady-state/Riccati
  Kalman initialization.
- Dynare accepts measurement-error standard deviations in `estimated_params` for
  variables declared in `varobs`; `set_prior.m` and `set_all_parameters.m` map
  those rows into `M_.H`.
- D71/D72 pydsge best frontier uses nonzero `filter.R`; current Dynare candidates
  have `M_.H=0`.

Boundary: package-local no-MCMC diagnostics only. No posterior/equivalence/final
BGS claim follows from this node.
