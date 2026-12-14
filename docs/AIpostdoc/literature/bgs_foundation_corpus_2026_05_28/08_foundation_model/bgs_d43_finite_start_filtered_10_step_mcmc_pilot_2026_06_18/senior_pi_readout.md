# D43 Senior-PI Readout

Date: 2026-06-18

D43 is a real executable debugging advance.

The BGS pydsge author-code lane now runs beyond the 3-step smoke test. In the
isolated `bgs-pydsge-py38` environment, the model collected 108 finite starts
after 109 attempts and completed exactly 10 stored MCMC steps under the
30-minute cap. The backend is readable with chain shape `10 x 108 x 54`;
all `1080` stored log probabilities are finite; the HDF backend records `180`
accepted moves. Wall time was about 654 seconds.

There was one small engineering repair: the first result JSON did not extract
the HDF acceptance dataset, so its raw `contract_pass` boolean is false. A
direct HDF audit read `mcmc/accepted` and verified nonzero acceptance. The
runner was patched for future reruns; the backend was not modified.

The key scientific caveat is unchanged: this is not posterior evidence. It only
shows that the pydsge lane can run a short stored sampler pilot without
immediate backend, finite-log-probability, or acceptance failure.

Next major move: do not jump straight to a longer chain. First run a pydsge
executable-semantics audit to answer what model the sampler is actually running:
YAML equations, observables, priors, timing, ELB/ZLB handling, QE/CBL blocks,
and L64/L68/EQ8 ambiguity against the source-led baseline and Dynare diagnostic
family.
