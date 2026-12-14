# D348 Phase Result: Appendix I/J/K Prior-Boundary And Source Audit

Date: 2026-07-02

Verdict: `D348_PRIOR_BOUNDARY_AUDIT_ACCEPTED`

D348 audited the remaining D347 local-improvement directions against the live
package-local Appendix I/J/K YAML calibration and prior specifications plus
pydsge support bounds. It did not edit source YAML/data/model files and did not
run posterior, covariance, sampler, counterfactual, or Appendix replication
commands.

## Route Matrix

| seed | route | evidence | next action |
| --- | --- | --- | --- |
| appendix_i_endogenous_qe_source_seed | source_hypothesis_required | max_gain=4.26482; routes=committee_blocker_preserve:1;continue_unconstrained:13;continue_with_constraints_or_reparam:1;source_hypothesis_required:1; source_hyp=sig_l | create constrained source-hypothesis node before any further runtime |
| appendix_j_strict_1983q1_2008q2 | continue_unconstrained | max_gain=5.36646; routes=committee_blocker_preserve:8;continue_unconstrained:8; source_hyp=none | patch bounded D349 interior continuation from D347 |
| appendix_j_strict_1983q1_2008q3 | continue_with_constraints_or_reparam | max_gain=5.188; routes=committee_blocker_preserve:8;continue_unconstrained:7;continue_with_constraints_or_reparam:1; source_hyp=none | patch D349 constrained continuation/reparameterization preflight |
| appendix_k_extended_1983q1_2019q4 | source_hypothesis_required | max_gain=8.31625; routes=continue_unconstrained:12;continue_with_constraints_or_reparam:4;source_hypothesis_required:2; source_hyp=sig_l | create constrained source-hypothesis node before any further runtime |

## Interpretation

- Appendix I/K still contain material slopes in ordinary persistence and CBL
  scale/persistence directions.
- Negative `sig_l` in Appendix I/K is not a defensible unconstrained
  continuation target because the source role is labor-supply curvature, not a
  shock standard deviation.
- Appendix K still has root-pair movement, so any further movement must remain
  under ordered/stationary root constraints.
- Appendix J remaining slopes are mostly ordinary persistence, nominal-shape,
  and shock-scale directions; they can continue only as pre-sampler
  mode-construction diagnostics.

## Artifacts

- Parameter audit: `run/d348_parameter_direction_audit.tsv`
- Seed route decisions: `run/d348_seed_route_decisions.tsv`

## Nonclaims

- No Appendix I/J/K posterior mode, covariance, sampler readiness, table/figure
  replication, final BGS replication, or paper-error claim is certified.
