# D148 Node 001: Kalman Shock-Domain Admissibility

Verdict: `D148_KALMAN_SHOCK_DOMAIN_AUDIT_ACCEPTS_NONFINAL_PREFLIGHT_CANDIDATE_WITH_NONCLAIMS`

Node decision:
The live B16 extraction branch is Kalman linear inversion. Rank-0 original residuals are not nonlinear/OBC-admissible, but strict shock-domain clipping yields finite zero-flag diagnostic candidates. This supports continued source-faithful extraction debugging, not final counterfactual replication.

Next nodes:
- build or recover a nonlinear/source-faithful extraction path for B16 and compare against the Kalman residuals
- repeat extraction-domain audit on a larger bounded ranked-draw sample before trusting source-style masks
- repair or quarantine high-level pydsge simulate instability before final code packaging
- integrate the Kalman-branch correction into the human-readable report and keep D147 nonfinal
