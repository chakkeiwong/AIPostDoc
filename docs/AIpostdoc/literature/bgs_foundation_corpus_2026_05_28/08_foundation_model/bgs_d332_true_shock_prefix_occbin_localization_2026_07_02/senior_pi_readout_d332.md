# Senior-PI Readout: D332

D332 proves a true shock-prefix boundary: after repairing the h=1 one-period
array inspection bug, both zero-init and lag-aware same-surface Dynare/OccBin
branches pass through horizon 96 and first fail on the coarse ladder at horizon
128 with `PERIODIC_SOLUTION_NO_CONVERGENCE`. The h=1 prefixes are now confirmed
clean runtime passes, so this is not a first-shock failure.
