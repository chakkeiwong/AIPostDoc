# BGS D367 Plan: Appendix K Full-54 Sampler Smoke

Date: 2026-07-03 HKT

## Objective

Use the D366 repaired full-54 root-block proposal to run a bounded full-54
sampler-mechanics smoke test around the D361 Appendix K candidate.

D367 asks whether the full 54-parameter posterior kernel can be sequentially
stepped without immediate numerical failure, source-root guard collapse, or
zero movement. It does not ask whether the full posterior has converged.

## Starting Evidence

- D364 selected-subspace posterior mechanics support.
- D365 full-54 proposal failed only because simultaneous random root moves
  broke source root gaps.
- D366 root-block proposal repair passed:
  - deterministic finite rate `0.99074`,
  - random finite rate `0.85`,
  - source-guard rejection rate `0`,
  - root-gap rejects fell from `49` to `0`.

## Evidence Contract

Question: Does the D366 repaired proposal support bounded full-54 sampler
mechanics?

Baseline/comparator:

- Baseline is D366 proposal-cloud pass.
- Center is still the D361 candidate.
- Comparator is no full-54 sampler mechanics evidence.

Primary pass criteria:

- Three independent short chains complete.
- Stored log probabilities are finite.
- Each chain has nonzero accepted moves and acceptance fraction between `0.02`
  and `0.75`.
- Finite proposal rate is at least `0.70`.
- Source-root guard rejection rate is at most `0.05`.
- Best gain over D361 candidate is below `2.0`.
- Root gaps remain above source guard in stored samples.

Veto diagnostics:

- Non-finite baseline.
- Source-root guard collapse.
- Zero movement or all acceptance.
- Large best gain indicating the candidate is not locally adequate.
- Treating smoke as convergence, replication, or final BGS truth.

Nonclaims:

- No full-54 posterior convergence.
- No production MCMC validity.
- No Appendix K table/figure replication.
- No Dynare agreement.
- No final BGS truth, paper-error proof, or committee readiness.

## Default And Assumption Audit

Run size:

- Provenance: first full-54 sequential test after D366.
- Justification: enough to expose immediate mechanics failure before a longer
  full-54 diagnostic.
- Failure mode: chains can pass smoke while still mixing poorly.
- Early diagnostic: next gate must be longer full-54 convergence dossier if
  smoke passes.
- Promotion status: smoke only.

Proposal scale:

- Provenance: D366 proposal cloud barely hit random finite-rate threshold.
- Justification: use conservative scale `0.15` for sequential smoke.
- Failure mode: too conservative to reveal some full posterior geometry.
- Early diagnostic: acceptance and best-gain rows.
- Promotion status: mechanics default.

## Skeptical Plan Audit

The D366 repaired proposal makes full-54 sequential testing legitimate, but not
automatic posterior inference. D367 therefore keeps chains short, labels the
result as smoke, and stops before convergence or Appendix replication claims.

Audit verdict: pass. Execute bounded full-54 sampler smoke.

## Planned Steps

1. Load D361 candidate and D366 repaired proposal.
2. Load Appendix K pydsge model and validate baseline.
3. Run three bounded full-54 random-walk chains.
4. Store trace, chain summaries, watched ranges, root-gap ranges, and rejection
   classifications.
5. Classify route as full-54 smoke pass, partial/tuning issue, or blocked.
6. Write phase result, route, node card, senior-PI readout, and manifest.

## Stop Conditions

- Stop as blocked on setup/alignment failure.
- Stop as blocked if chains cannot move or source-root rejects dominate.
- Stop before convergence claims, production MCMC, counterfactuals, or Appendix
  replication.
