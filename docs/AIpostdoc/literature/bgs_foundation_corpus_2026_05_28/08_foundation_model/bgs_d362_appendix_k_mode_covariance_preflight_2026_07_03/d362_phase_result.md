# D362 Phase Result: Appendix K Mode-Covariance Preflight

Date: 2026-07-03 HKT

Verdict: `D362_APPENDIX_K_REGULARIZED_SVD_PROPOSAL_PREFLIGHT_PASS`

D362 tested local curvature and proposal geometry around the D361 Appendix K
candidate. It did not edit source YAML/data/model files and did not run MCMC,
posterior sampling, counterfactuals, or Appendix-output replication.

## Summary

- Baseline lprob: `-598.7725069859783`
- Baseline guard: `True:ok`
- Diagonal curvature finite rate: `0.9444444444444444`
- Diagonal positive-curvature count: `0`
- Selected covariance status: `regularized_svd_proposal`
- Precision min eigenvalue: `-0.4397003279924545`
- Proposal finite rate: `1.0`
- Proposal improving rate: `0.16666666666666666`
- Proposal best gain: `0.10971970940806841`
- `pac`: `0.06242599999999979`
- `lamb_cbl`: `0.057623999999999787`

## Route Decision

- Route: `regularized_svd_proposal_preflight_pass`
- Status: `weak_pass`
- Evidence: baseline_lprob=-598.7725069859783 diag_finite=51/54 diag_positive=0 precision_min=-0.4397003279924545 cov_status=regularized_svd_proposal proposal_finite=1.0 proposal_improve=0.16666666666666666 proposal_best=0.10971970940806841 pac=0.06242599999999979 lamb_cbl=0.057623999999999787
- Next action: plan bounded sampler smoke test using regularized proposal, while preserving non-identification/boundary caveat

## Artifacts

- Baseline screen: `run/d362_baseline_screen.tsv`
- Diagonal curvature: `run/d362_diagonal_curvature.tsv`
- Selected Hessian matrix: `run/d362_selected_hessian_matrix.tsv`
- Hessian eigen diagnostics: `run/d362_selected_hessian_eigen.tsv`
- Proposal cloud: `run/d362_proposal_cloud.tsv`
- Summary: `run/d362_summary.tsv`
- Route matrix: `run/d362_route_matrix.tsv`
- Proposal artifact: `local_outputs/appendix_k_d361_d362_mode_covariance_preflight.json`

## Nonclaims

D362 is not a posterior mode, posterior covariance, MCMC convergence,
Appendix-output replication, final BGS truth, paper-error proof, or committee
submission completion.
