# BGS D366 Plan: Appendix K Root-Block Full-54 Proposal Repair

Date: 2026-07-03 HKT

## Objective

Repair the D365 full-54 random proposal failure by applying the closest
source-backed delta: treat Appendix K QE root pairs as guarded blocks with
smaller root-gap-preserving movement. D366 asks whether this local proposal
repair can pass full-54 deterministic and random proposal-cloud gates.

D366 is still pre-sampler. It does not run full-54 MCMC or claim full posterior
convergence, Appendix K replication, Dynare agreement, final BGS truth, or
paper-error proof.

## Starting Evidence

- D365 deterministic one-at-a-time cloud passed: finite rate `0.98148`, source-
  guard reject rate `0.00926`, best gain `0.12867`.
- D365 random full-54 cloud failed: finite rate `0.5375`, source-guard reject
  rate `0.3125`.
- D365 rejection inspection localized the failure to root-gap violations:
  `root_gap_below_0.003` accounted for `49/50` source-guard rejects.
- `rootb2` had proposal SD `0.007`, much larger than the other root SDs around
  `0.00054`, so simultaneous root-pair movement broke the source gap.

## Evidence Contract

Question: Does root-block shrinking/coupling repair the full-54 proposal enough
to nominate a bounded full-54 sampler-smoke run?

Baseline/comparator:

- Baseline is D365 proposal feasibility failure.
- Comparator is D365 random cloud finite rate and source-guard rejection rate.
- Repair is limited to root-pair proposal scales/covariances; no source
  YAML/data/model edit is allowed.

Primary pass criteria:

- Baseline remains finite and source-root guarded.
- Repaired full-54 covariance remains finite and PD.
- Deterministic one-at-a-time cloud finite rate at least `0.95`, source-guard
  reject rate at most `0.05`, improving rate at most `0.25`, best gain below
  `1.0`.
- Random full-54 cloud finite rate at least `0.85`, source-guard reject rate at
  most `0.05`, and best gain below `2.0`.
- Root-gap source-guard rejects fall by at least 80 percent versus D365.

Veto diagnostics:

- Root-gap rejection remains dominant after repair.
- Candidate/proposal alignment fails.
- Best random gain indicates the candidate is visibly improvable.
- Treating proposal repair as posterior convergence or replication.

Nonclaims:

- No full-54 posterior convergence.
- No production MCMC validity.
- No Appendix K replication or Dynare agreement.
- No final BGS truth, paper-error proof, or committee readiness.

## Default And Assumption Audit

Root-block repair:

- Provenance: D365 rejection table and D356 source-root guard.
- Justification: the failed source-guard condition is the minimum root gap, not
  general model failure.
- Failure mode: the repair may make root posterior movement artificially small.
- Early diagnostic: the route must state that root-pair movement is guarded and
  source constrained.
- Promotion status: proposal repair only.

Random cloud:

- Provenance: same role as D365 but after localized repair.
- Justification: tests simultaneous full-54 movement before sampler use.
- Failure mode: cloud pass can still fail in sequential sampler dynamics.
- Early diagnostic: next gate remains a bounded full-54 sampler smoke.
- Promotion status: sampler nomination only.

## Skeptical Plan Audit

D365 did not prove full-54 impossibility; it showed a localized random-proposal
root-gap failure. The repair should therefore be local and testable. The plan
does not change model equations, source data, candidate values, or priors.

Audit verdict: pass. Execute root-block proposal repair and cloud retest.

## Planned Steps

1. Load D365 proposal and D365 rejection evidence.
2. Load D361 candidate and Appendix K model; validate baseline.
3. Build repaired covariance by shrinking/coupling `rootb1/rootb2` and
   `rootk1/rootk2` movement to preserve the source root gap.
4. Rerun deterministic and random full-54 proposal clouds.
5. Compare root-gap rejection rates to D365.
6. Save repaired proposal artifacts, route, result, and readout.

## Stop Conditions

- Stop as blocked if setup or alignment fails.
- Stop as blocked if repaired covariance is not PD.
- Stop as classified if clouds fail.
- Stop before full-54 MCMC, posterior inference, counterfactuals, or Appendix
  replication.
