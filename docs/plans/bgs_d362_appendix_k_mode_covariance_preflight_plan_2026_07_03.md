# BGS D362 Plan: Appendix K Mode-Covariance Preflight

Date: 2026-07-03 HKT

## Objective

Use the D361 Appendix K local-cloud-pass candidate to test whether a bounded
mode/covariance preflight is mechanically available. D362 should answer:

1. Does the D361 candidate remain finite and source-root guarded?
2. Is the local Hessian/proposal geometry usable enough to nominate a later
   bounded sampler smoke test?
3. If the raw Hessian is not positive definite after sign inversion, can a
   clearly labeled regularized SVD proposal be produced without pretending it
   is an exact covariance certificate?

This phase is pre-sampler. It does not run MCMC, posterior sampling,
counterfactuals, Appendix-output replication, or final BGS truth claims.

## Starting Evidence

- D361 route: `appendix_k_late_stage_cloud_gate_pass`.
- D361 candidate:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json`.
- D361 lprob: `-598.7725069859783`.
- D361 final cloud: finite `101/102`, improving rate `0.1881`, best gain
  `0.0653`.
- Boundary caveat: `pac=0.062426` versus source calibration `1` and prior
  center `2`; `lamb_cbl=0.057624` versus source calibration `2` and prior
  center `3`.

## Evidence Contract

Question: Does the D361 Appendix K candidate support a finite, bounded
mode-covariance preflight artifact suitable for a later explicitly planned
sampler smoke test?

Baseline/comparator: D361 candidate and D361 cloud gate.

Primary pass criterion:

- Candidate is finite and source-root guarded.
- Full diagonal curvature has finite rate at least `0.95`.
- A symmetric finite-difference Hessian over selected active dimensions is
  finite, sign-inverted Hessian has no strongly negative eigenvalues under the
  declared tolerance, and the resulting covariance or regularized SVD proposal
  passes a bounded deterministic proposal cloud:
  finite rate at least `0.95`, best gain below `1.0`, and improving rate below
  `0.25`.

Certificate classification:

- `raw_pd_covariance_preflight_pass`: raw sign-inverted Hessian is numerically
  positive definite and proposal cloud passes.
- `regularized_svd_proposal_preflight_pass`: raw Hessian is not PD but a
  documented SVD/jitter proposal passes. This is weaker than an exact
  covariance certificate.
- `curvature_or_proposal_blocker`: finite candidate exists but curvature or
  proposal cloud fails.

Veto diagnostics:

- Source-root guard violation.
- Non-finite candidate or non-finite local likelihood surface.
- Treating regularized covariance as exact Hessian evidence.
- Treating D362 as posterior convergence, MCMC readiness, Appendix replication,
  paper-error proof, final BGS truth, or committee submission completion.
- Editing source YAML/data/model files.

Explanatory diagnostics:

- Full diagonal curvature table for all parameters.
- Selected Hessian eigenvalues/eigenvectors and condition diagnostics.
- Proposal cloud under diagonal and selected-Hessian/SVD proposals.
- Boundary indicators for `pac`, `lamb_cbl`, `rho_z`, and any non-finite or
  positive-curvature dimensions.

Nonclaims:

- D362 does not certify a posterior mode, posterior covariance, MCMC
  convergence, Dynare agreement, Appendix table/figure replication, final BGS
  truth, or paper error.

Preserved artifacts:

- D362 plan, diagnostic script, baseline screen, diagonal curvature table,
  selected Hessian matrix/eigen diagnostics, proposal cloud tables, proposal
  NPZ/JSON if created, route matrix, phase result, node card, artifact manifest.

## Default And Assumption Audit

Hessian dimension:

- Provenance: D361 top cloud directions plus boundary/CBL dimensions.
- Justification: full 54x54 Hessian is costly and may be unnecessary for the
  first preflight; selected Hessian tests the active subspace.
- Failure mode: omitted cross-curvature could still break full sampler
  geometry.
- Early diagnostic: full diagonal curvature plus nonclaim that selected
  Hessian is not a full covariance certificate.
- Promotion status: bounded preflight choice.

Step sizes:

- Provenance: D357/D361 final cloud proposal scales.
- Justification: these scales already produced a local cloud pass.
- Failure mode: finite-difference curvature can be scale-sensitive near
  boundaries.
- Early diagnostic: record move statuses, symmetric-step flags, and boundary
  clipping.
- Promotion status: diagnostic default, not universal policy.

Regularized SVD proposal:

- Provenance: earlier user-suggested numerical fallback and standard
  near-singular covariance handling.
- Justification: can produce a bounded sampler-smoke proposal when exact
  Hessian PD fails.
- Failure mode: may hide non-identification or boundary curvature.
- Early diagnostic: route label separates regularized proposal from raw
  covariance certificate.
- Promotion status: weaker proposal-preflight artifact only.

## Skeptical Plan Audit

Wrong baseline risk: using old D310/D312 candidates would repeat stale failures.
Mitigation: start only from D361 candidate and compare to D361 gate.

Proxy-metric risk: covariance/proposal cloud could be over-read as posterior
success. Mitigation: D362 only nominates a later sampler smoke plan.

Boundary risk: `pac` and `lamb_cbl` are near-zero relative to source priors.
Mitigation: boundary indicators must appear in the route and result.

Artifact-answer risk: a proposal file without cloud testing would not answer
the question. Mitigation: D362 must evaluate a deterministic proposal cloud.

Audit verdict: pass. Execute bounded mode-covariance preflight.

## Planned Steps

1. Load D361 candidate; validate finite baseline and source-root guard.
2. Compute diagonal finite-difference curvature for all parameters.
3. Build selected active-dimension Hessian using D361/D357 proposal scales.
4. Attempt raw covariance from sign-inverted Hessian; if not PD, build
   regularized SVD proposal with explicit label.
5. Test deterministic proposal clouds.
6. Save proposal artifacts if finite.
7. Write route matrix, phase result, and next-action statement.

## Stop Conditions

- Stop as blocked if D361 candidate or D361 final cloud is missing.
- Stop as blocked if pydsge setup or baseline evaluation fails.
- Stop as classified if Hessian/proposal cloud fails.
- Stop before MCMC, posterior sampling, counterfactuals, or Appendix-output
  replication.
