# D37 Senior-PI Readout

Date: 2026-06-18

We found the right executable lane for BGS pydsge work.

The modern Python 3.10 environment imports pydsge only after shims but still
fails on the BGS YAML with `ValueError: e_p(True) is not in list`. The historical
Python 3.8 environment with older NumPy/SciPy/Pandas/SymPy parses the same local
BGS YAML successfully, reads the data, applies the ELB, and loads the 11
observables into pydsge over the intended 1973Q1-2019Q4 window.

This does not prove the BGS model is correct. It does mean we should stop
debugging pydsge in the modern env and continue BGS executable-semantics work in
`bgs-pydsge-py38`.

Next useful block: run the author-script pre-MCMC setup gate in that env:
`prep_estim`, observation covariance setup, and a tiny no-MCMC sampler/likelihood
smoke. Stop before posterior or counterfactual work unless that block passes and
a new plan authorizes the next step.

