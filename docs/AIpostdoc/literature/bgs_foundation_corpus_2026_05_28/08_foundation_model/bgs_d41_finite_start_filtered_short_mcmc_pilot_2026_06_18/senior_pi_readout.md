# D41 Senior-PI Readout

Date: 2026-06-18

D41 is the first multi-step pydsge sampler success in this run.

After filtering starts for finite likelihood, the BGS pydsge stack ran three
stored MCMC steps with 108 walkers. The backend has shape `3 x 108 x 54`; all
324 log-probability entries are finite; 67 moves were accepted.

This is still not a posterior. It is enough to justify writing a short sampler
pilot protocol for the next step, with runtime and diagnostic gates.

