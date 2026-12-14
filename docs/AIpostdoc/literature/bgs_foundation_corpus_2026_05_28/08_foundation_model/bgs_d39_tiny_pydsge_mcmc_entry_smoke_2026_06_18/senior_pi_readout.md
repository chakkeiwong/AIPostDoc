# D39 Senior-PI Readout

Date: 2026-06-18

D39 got the pydsge sampler through the door.

The BGS model can now parse, load data, prepare the TEnKF likelihood, generate
prior starts, instantiate the DIME move, run one MCMC step, and write/read an
HDF backend. That is a real executable milestone.

It is still not a posterior run. The one-step backend has shape `1 x 108 x 54`
and only 107 of 108 log probabilities are finite. The next useful block is to
understand that one nonfinite start before scaling anything.

