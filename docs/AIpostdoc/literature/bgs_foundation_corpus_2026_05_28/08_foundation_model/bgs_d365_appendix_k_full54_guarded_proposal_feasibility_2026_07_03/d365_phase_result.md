# D365 Phase Result: Appendix K Full-54 Guarded Proposal Feasibility

Date: 2026-07-03 HKT

Verdict: `D365_APPENDIX_K_FULL54_GUARDED_PROPOSAL_FEASIBILITY_BLOCKED_OR_PARTIAL`

D365 built and tested a guarded full-54 proposal around the D361 Appendix K candidate. It did not run full-54 MCMC or certify posterior convergence.

## Summary

- covariance min eigenvalue: `2.8689626765112303e-07`
- deterministic finite rate: `0.9814814814814815`
- deterministic source-guard reject rate: `0.009259259259259259`
- deterministic best gain: `0.1286702165192537`
- random finite rate: `0.5375`
- random source-guard reject rate: `0.3125`
- random best gain: `-0.08453003480656207`

## Route Decision

- Route: `appendix_k_full54_guarded_proposal_feasibility_blocked_or_partial`
- Status: `blocked_or_partial`
- Evidence: det_finite=0.9814814814814815 det_guard=0.009259259259259259 det_improve=0.08333333333333333 det_best=0.1286702165192537 random_finite=0.5375 random_guard=0.3125 random_best=-0.08453003480656207 min_eig=2.8689626765112303e-07
- Next action: repair root guards, diagonal scales, or selected/nonselected covariance bridge before full-54 sampler

## Nonclaims

D365 is proposal-feasibility evidence only. It is not full-54 posterior convergence, production MCMC, Appendix K replication, Dynare agreement, final BGS truth, paper-error proof, or committee readiness.
