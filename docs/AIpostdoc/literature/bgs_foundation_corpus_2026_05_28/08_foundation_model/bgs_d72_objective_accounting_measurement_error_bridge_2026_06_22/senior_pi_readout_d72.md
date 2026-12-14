# D72 Senior PI Readout

D72 produced a useful split result.

For D63, the remaining pydsge-Dynare gap is basically not a model failure on
the current evidence. With pydsge on the D71 best frontier, `lprob` is
`-1330.7545`. A package-local no-MCMC Dynare run with `lik_init=1` or
`lik_init=3` gives `-1331.0771`. That is a residual of about `0.32`.

For D64, the same explanation fails. pydsge gives `-1112.8904`; Dynare
`lik_init=2` gives `-1138.6238`, while `lik_init=1/3` gives `-1083.3226`.
D64 is therefore not simply fixed by choosing the D63 initialization contract.

The prior-density difference is small in both cases, about two log units, so it
does not explain the residual by itself.

The right next move is D73: use D63 as the control case and inspect what is
special about D64's active `pac`/`theta` surface and fixed `phi_y`/`LEV`
surface at the state-space, observable, shock-covariance, measurement, and
filter-initialization levels.

Do not read D72 as final BGS truth, posterior validity, convergence,
pydsge-Dynare equivalence, or shock/counterfactual readiness. It is a strong
debugging result that narrows the live problem to D64-specific accounting.
