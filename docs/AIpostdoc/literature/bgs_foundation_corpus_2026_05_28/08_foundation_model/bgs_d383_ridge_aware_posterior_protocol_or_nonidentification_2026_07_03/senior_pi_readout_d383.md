# Senior PI Readout: D383

Date: 2026-07-03 HKT

D383 says: do not launch ordinary posterior runtime yet. The theta/sig_i/sig_r
ridge is a real preposterior identification problem.

The good news is that the restricted implementation is not obviously broken:
D296 pydsge-Dynare parity has worst residual `3.8259173607002595e-11`.
The bad news is that validation is not clean: D298 has material winners in all
accepted paths, D299 says `7/8` are combined
theta/sigma ridges, and D301 transfers in `3/4`
held-out paths. Actual-data alignment is only `2/4`.

So the next posterior step must be a ridge-aware protocol with pre-sampler
gates, or the report should carry the D383 nonidentification certificate. A
generic longer MCMC run would not answer the committee question.
