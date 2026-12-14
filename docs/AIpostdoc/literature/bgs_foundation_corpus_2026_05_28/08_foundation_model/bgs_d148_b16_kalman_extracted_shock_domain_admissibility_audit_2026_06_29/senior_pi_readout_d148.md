# Senior PI Readout: D148

The key result is a correction, not a final win. The B16 shock path that failed in D144 comes from a local linear Kalman extraction branch, so D147's NPAS/bound-sigma discussion was attached to the wrong operative branch for this exact run.

The rank-0 Kalman residuals contain very large shock-domain exceedances. Strict 6-filter-sigma clipping can make the nonlinear manual simulation finite, including tiny source-style masks, but that is only a diagnostic bridge. It does not prove the paper's counterfactuals or committee readiness.

The next serious work is to choose and justify an extraction policy: either reconstruct a nonlinear/source-faithful extraction path or explicitly label the Kalman path as diagnostic and block final counterfactual replication until source-faithful extraction passes.
