# D98 Node 001: Loan-Quality Spread Scale And Measurement Variance Audit

Verdict: `D98_LOAN_QUALITY_SCALE_REPAIR_NODE_NOMINATED`.

D98 is a deterministic source/model audit. It does not edit source YAML, does not run a sampler, and does not claim posterior convergence or final BGS truth.

The decisive local fact is the source-preserved combination of `lamb_k = rho_lk*lamb_k(-1) + 10*e_lk` with a tight matched `GZSpread` measurement variance. This nominates a package-local scale sensitivity node before any further blind sampler-length run.
