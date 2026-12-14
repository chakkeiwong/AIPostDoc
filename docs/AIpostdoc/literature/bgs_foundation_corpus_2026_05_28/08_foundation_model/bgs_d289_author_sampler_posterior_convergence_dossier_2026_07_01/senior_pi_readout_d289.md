# Senior-PI Readout: D289

D289 closes the vague part of the posterior/convergence question but not the
publication-grade convergence gate.

The captured author sampler remains strong evidence for printed posterior
table reproduction. It has finite parameter draws, it matches the exact
`mcmc_summary()` route already used for Tables 1--2 and Appendix Table D.1,
and the Appendix-N-style `emcee` integrated-time diagnostic with window size
50 is small on the last-500 retained window.

The limit is equally important. The public HDF object is not the exact object
described in Appendix N: it has 4,500 stored iterations and 199 chains, while
Appendix N describes 5,000 total samples and 200 chains. Additional
split-chain and stricter autocorrelation diagnostics are adverse, especially
for `pac`. Therefore the committee report can say that the posterior lane is
now evidence-backed and no longer vague, but it must still say that
publication-grade posterior convergence is not certified.

Next scientific blockers remain OBC or accepted approximation, final surface
authority, Appendix I--L same-object robustness, independent regeneration from
model/data/primitives, and pydsge/Dynare identity beyond the bounded checked
surface.
