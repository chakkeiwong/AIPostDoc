# D38 Senior-PI Readout

Date: 2026-06-18

D38 is a genuine executable-semantics advance.

In the Python 3.8 pydsge lane selected by D37, the local BGS YAML and data now
run through pydsge pre-MCMC setup. `prep_estim` completes, the initial
likelihood smoke is finite at about `-6085.85`, observation covariance is
created, the author-script FFR covariance tightening is applied, and tiny prior
draws work.

One author-script compatibility mismatch remains recorded: the script's
`use_prior_transform=True` keyword is rejected by the installed BGS-tagged
`TEnKF`; dropping that unsupported keyword lets setup complete. That is a
runtime compatibility fact, not a scientific conclusion.

Next: a tiny MCMC entry smoke, still not a real posterior run.

