# Senior-PI Readout: D412 Appendix L Proposal/Covariance Preflight

Verdict: `D412_APPENDIX_L_PROPOSAL_COVARIANCE_PREFLIGHT_BLOCKED`.

Route: `curvature_or_proposal_blocker`.

Evidence: candidate_lprob=-11192.523839860285 diag_finite=56/56 diag_negative=52 selected_hessian_finite_rate=0.9954648526077098 precision_min=-254972.61838689444 cov_status=regularized_svd_proposal proposal_finite=0.9285714285714286 proposal_improve=0.4358974358974359 proposal_best=34.20045658329764 appendix_l=ppremium:negative:-3663.1523;chi:negative:-3608.3586

Interpretation: D412 does not yet authorize sampler smoke. It localizes the next safe frontier: inspect the proposal-cloud failures and test a bounded source-scoped proposal repair. A regularized SVD route is explicitly weaker than a raw Hessian covariance and is not a posterior-covariance claim.
