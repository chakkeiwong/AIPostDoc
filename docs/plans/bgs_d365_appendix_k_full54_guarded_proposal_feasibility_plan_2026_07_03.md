# BGS D365 Plan: Appendix K Full-54 Guarded Proposal Feasibility

Date: 2026-07-03 HKT

## Objective

After D364 selected-subspace support, test whether a guarded full-54 proposal is
mechanically feasible before any full-54 sampler is attempted. D365 asks:

Can we build a clearly labeled full-54 proposal that preserves the D362 selected
covariance where available, uses diagonal curvature/cloud scales elsewhere, and
passes bounded proposal-cloud checks around the D361 Appendix K candidate?

D365 is pre-sampler. It does not run full-54 MCMC, production posterior
sampling, Appendix K table/figure replication, Dynare agreement, final BGS truth
claims, or paper-error claims.

## Starting Evidence

- D361 candidate is finite and source-root guarded with lprob
  `-598.7725069859783`.
- D362 selected covariance is a regularized SVD proposal, not a raw PD Hessian
  covariance.
- D362 full diagonal curvature is finite for `51/54` parameters; the nonfinite
  parameters are source-root guarded root-pair directions.
- D364 supports selected 18-parameter posterior mechanics but cannot certify the
  full 54-parameter posterior.

## Evidence Contract

Question: Is a guarded full-54 Appendix K proposal mechanically feasible enough
to nominate a bounded full-54 sampler-smoke run?

Baseline/comparator:

- Baseline is D361 candidate.
- Selected 18 dimensions inherit D362 regularized covariance.
- Nonselected dimensions use diagonal curvature or D361 cloud scales.
- Comparator is D364 selected-subspace-only evidence.

Primary pass criteria:

- Baseline remains finite and source-root guarded.
- Full-54 proposal covariance is finite, symmetric, and positive definite after
  explicit diagonal/SVD construction.
- Deterministic one-at-a-time proposal cloud over all 54 parameters has finite
  rate at least `0.90`, source-guard rejection rate at most `0.10`, improving
  rate at most `0.25`, and best gain below `1.0`.
- Random full-54 proposal cloud has finite rate at least `0.75`, source-guard
  rejection rate at most `0.10`, and best gain below `2.0`.
- Root-pair/source-guard constraints are explicitly identified and not hidden.

Veto diagnostics:

- Non-finite baseline or parameter-name mismatch.
- Non-finite or non-PD proposal covariance after declared construction.
- Source-root guard violations dominating proposal draws.
- Best proposal gain large enough to show the D361 candidate is not locally
  adequate.
- Treating the proposal cloud as full posterior convergence or replication.
- Editing source YAML/data/model files.

Explanatory diagnostics:

- Proposal-scale table for all 54 parameters with provenance.
- Deterministic one-at-a-time cloud with rejection reasons.
- Random full-54 cloud with accepted/finiteness/source-guard status.
- Root-guard blocker rows for `rootb1`, `rootb2`, `rootk1`, `rootk2`.

Nonclaims:

- No full-54 posterior convergence.
- No production MCMC.
- No Appendix K replication.
- No Dynare agreement.
- No final BGS truth, paper-error proof, or committee readiness.

## Default And Assumption Audit

Full-54 proposal construction:

- Provenance: D362 selected covariance plus D362 diagonal curvature and D361
  cloud scales.
- Justification: this is the smallest safe bridge from selected-subspace support
  to full-54 feasibility.
- Failure mode: diagonal treatment of nonselected dimensions ignores
  correlations and may understate full posterior geometry.
- Early diagnostic: D365 only nominates a full-54 sampler smoke; it does not
  certify posterior validity.
- Promotion status: proposal feasibility artifact.

Root guards:

- Provenance: D356 source-root guard and D362 nonfinite diagonal rows.
- Justification: Appendix K root parameterization is source-sensitive; invalid
  moves should be classified rather than forced.
- Failure mode: overly tight guards may hide source ambiguity or posterior
  mass outside the chosen source band.
- Early diagnostic: root rows get separate source-guard classification and
  remain a live report caveat.
- Promotion status: source-backed guard, not truth proof.

Random cloud size:

- Provenance: bounded pre-sampler diagnostic budget after D364.
- Justification: enough to catch gross full-54 proposal failure without running
  MCMC.
- Failure mode: finite random draws do not prove tail behavior.
- Early diagnostic: D365 pass nominates only a bounded full-54 sampler smoke.
- Promotion status: smoke preflight only.

## Skeptical Plan Audit

Wrong baseline risk: using D364 draws as a center would blur the candidate of
record. Mitigation: center only at D361 candidate.

Proxy risk: proposal clouds could be over-read as full posterior evidence.
Mitigation: D365 route labels are pre-sampler feasibility only.

Hidden diagonal-risk: nonselected dimensions may need cross-covariances.
Mitigation: proposal provenance table labels nonselected dimensions as
diagonal-only.

Root risk: three root directions were nonfinite in D362. Mitigation: D365 must
write root guard rows and can still pass only if source-guard rejection remains
bounded.

Audit verdict: pass. Execute guarded full-54 proposal feasibility only.

## Planned Steps

1. Load D361 candidate, D362 proposal/curvature/cloud, and D364 support record.
2. Load Appendix K model and validate baseline.
3. Construct a 54x54 proposal covariance with the D362 selected block and
   diagonal scales elsewhere.
4. Run deterministic one-at-a-time cloud over all 54 parameters.
5. Run random full-54 proposal cloud.
6. Save proposal artifacts, route matrix, phase result, node card, senior-PI
   readout, and artifact manifest.

## Stop Conditions

- Stop as blocked if required artifacts or setup fail.
- Stop as blocked if proposal construction is non-finite/non-PD.
- Stop as classified if deterministic or random full-54 clouds fail.
- Stop before full-54 MCMC, production posterior inference, counterfactuals, or
  Appendix replication.
