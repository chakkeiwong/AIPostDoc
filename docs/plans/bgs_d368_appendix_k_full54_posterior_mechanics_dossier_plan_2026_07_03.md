# BGS D368 Plan: Appendix K Full-54 Posterior-Mechanics Dossier

Date: 2026-07-03 HKT

## Objective

Extend the D367 full-54 sampler smoke into a bounded full-54 posterior-
mechanics dossier. D368 asks whether longer full-54 chains remain finite,
moving, source-guard safe, and at least grossly coherent by split-chain
diagnostics.

D368 does not certify publication-grade convergence, Appendix K replication,
Dynare agreement, final BGS truth, or paper-error proof.

## Starting Evidence

- D366 repaired the full-54 proposal by root-block coupling.
- D367 full-54 smoke passed: three chains moved with acceptance fractions
  `0.55`, `0.6083`, and `0.6722`.
- D367 caveats: `lamb_cbl` has wide spread, `rho_z` is near one, `sig_l` can
  approach its lower guard, and all smoke chains drifted below the D361 start.

## Evidence Contract

Question: Does the repaired full-54 Appendix K proposal produce bounded
posterior-mechanics evidence beyond a smoke test?

Baseline/comparator:

- Baseline is D367 full-54 sampler smoke pass.
- Proposal is D366 root-block repaired full-54 covariance.

Primary pass criteria:

- Four independent chains complete.
- Stored log probabilities finite in every chain.
- Acceptance fractions between `0.08` and `0.70`.
- Finite proposal rates at least `0.75`.
- Source-root guard rejection rates at most `0.05`.
- Best gain over D361 candidate below `2.0`.
- Root gaps remain above `0.003`.
- Split R-hat proxy at most `1.35` for at least `80%` of all 54 dimensions.
- Watched boundary parameters have explicit rows and no support collapse.

Veto diagnostics:

- Non-finite baseline or stored log probabilities.
- Root-gap collapse or source-root guard dominance.
- Zero movement or all acceptance.
- Large best gain showing the mode/candidate is still inadequate.
- Treating D368 as final posterior convergence or Appendix replication.

Nonclaims:

- No publication-grade posterior convergence.
- No production MCMC validity.
- No Appendix K table/figure replication.
- No Dynare agreement.
- No final BGS truth, paper-error proof, or committee readiness.

## Default And Assumption Audit

Run size:

- Provenance: larger than D367 but bounded for an agent-run diagnostic.
- Justification: enough to expose gross cross-chain incoherence before report
  integration or a much longer sampler.
- Failure mode: still short for publication-grade convergence.
- Early diagnostic: split R-hat proxy is labeled as proxy, not final
  convergence.
- Promotion status: posterior-mechanics dossier only.

Proposal scale:

- Provenance: D367 acceptance was high, so D368 uses scale `0.18`, still
  conservative.
- Justification: slightly larger movement tests coherence without undoing the
  root repair.
- Failure mode: may reduce finite proposal rate or increase guard rejects.
- Early diagnostic: source-guard and finite proposal rates veto.
- Promotion status: diagnostic setting.

## Skeptical Plan Audit

D367 permits longer full-54 diagnostics but not final claims. The D368 artifact
must answer whether full-54 mechanics are coherent enough to report or whether
the remaining frontier is mixing/non-identification around `lamb_cbl`, `rho_z`,
`rho`, `sig_l`, and root gaps.

Audit verdict: pass. Execute bounded full-54 posterior-mechanics dossier.

## Planned Steps

1. Load D361 candidate, D366 proposal, and D367 smoke pass.
2. Load Appendix K pydsge model and validate baseline.
3. Run four bounded full-54 chains.
4. Compute chain summaries, watched ranges, root-gap ranges, split R-hat proxy,
   and cross-chain watched spreads.
5. Classify route as full-54 mechanics support, weak/incoherent partial, or
   blocked.
6. Write phase result, route, node card, senior-PI readout, and manifest.

## Stop Conditions

- Stop as blocked on setup/alignment failure.
- Stop as blocked if finite, movement, or source-root gates fail.
- Stop as weak/incoherent if chains move but split diagnostics fail.
- Stop before production posterior inference, Appendix replication,
  counterfactuals, or final BGS truth claims.
