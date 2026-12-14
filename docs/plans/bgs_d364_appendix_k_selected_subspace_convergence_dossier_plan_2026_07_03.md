# BGS D364 Plan: Appendix K Selected-Subspace Convergence Dossier

Date: 2026-07-03 HKT

## Objective

Extend the D363 Appendix K sampler-smoke pass into a bounded selected-subspace
posterior diagnostics dossier. D364 asks:

Do longer bounded random-walk chains in the D362 selected 18-parameter subspace
remain finite, moving, and mutually coherent enough to support a selected-
subspace posterior-mechanics statement?

D364 cannot certify the full 54-parameter Appendix K posterior, Appendix K
tables/figures, Dynare agreement, final BGS truth, paper-error proof, or
committee submission readiness.

## Starting Evidence

- D361 candidate lprob: `-598.7725069859783`.
- D362 proposal route: `regularized_svd_proposal_preflight_pass`; raw selected
  precision was not PD.
- D363 route: `appendix_k_regularized_sampler_smoke_pass_with_boundary_caveat`.
- D363 chains moved with acceptance fractions about `0.30` to `0.38` and finite
  proposal rates about `0.83` to `0.87`.
- D363 boundary caveat: `pac` remained small; `lamb_cbl` moved widely from near
  zero toward order-one values; `rho_z` stayed close to the persistence
  boundary.

## Evidence Contract

Question: Does the selected 18-dimensional Appendix K subspace have bounded
posterior mechanics that survive a longer multi-chain diagnostic?

Baseline/comparator:

- Baseline is D363 smoke pass.
- Candidate/proposal lineage is D361/D362.
- Comparator is "smoke mechanics only"; D364 may promote only to selected-
  subspace posterior-mechanics evidence.

Primary pass criteria:

- Four independent chains run to completion.
- Stored log probabilities are finite in every chain.
- Acceptance fractions stay between `0.05` and `0.65`.
- Finite proposal rates are at least `0.75`.
- Source-root guard rejection rates are at most `0.05`.
- Best log posterior is not more than `2.0` above the D361 start; otherwise the
  mode/candidate remains visibly improvable.
- For selected parameters, split R-hat proxy is at most `1.25` for at least
  `80%` of selected dimensions, and watched dimensions have explicit pass/fail
  rows.
- The result states that this is selected-subspace evidence only.

Veto diagnostics:

- Non-finite baseline or chain log probabilities.
- Zero movement, all acceptance, or all rejection.
- Source-root guard failure or boundary collapse for watched parameters.
- Treating selected-subspace diagnostics as full-54 posterior convergence.
- Treating D364 as Appendix K replication or final BGS truth.
- Editing source YAML/data/model files.

Explanatory diagnostics:

- Per-chain acceptance, finite proposal, rejection classification, final and
  best lprob.
- Split-chain R-hat proxy, between/within variance, and quantiles for selected
  parameters.
- Watched parameter ranges for `pac`, `lamb_cbl`, `sig_cbl`, `rho_z`, `rho_g`,
  `LEV`, `sig_l`, and `rho_w`.
- Cross-chain median spreads for watched parameters.

Nonclaims:

- No full-54 posterior convergence.
- No exact posterior covariance.
- No production MCMC validity.
- No Appendix K table/figure replication.
- No Dynare agreement.
- No final BGS truth or paper-error claim.
- No committee submission readiness.

## Default And Assumption Audit

Selected subspace:

- Provenance: D362 selected the 18 active dimensions from local curvature/cloud
  evidence.
- Justification: the raw full 54-dimensional geometry is not available; this is
  the honest next step after D363.
- Failure mode: fixed non-selected dimensions may hide full-posterior ridges or
  correlations.
- Early diagnostic: D364 labels every result as selected-subspace only and
  carries a next full-54 or code-surface gate.
- Promotion status: bounded diagnostic frontier, not final posterior.

Run length and chain count:

- Provenance: D363 moved in 3x240 short chains.
- Justification: 4x1200 gives a materially larger selected-subspace signal
  without being unbounded posterior/MCMC.
- Failure mode: still too short for publication-grade convergence.
- Early diagnostic: R-hat proxy and quantile spread are explanatory, not final
  posterior proof.
- Promotion status: bounded posterior-mechanics dossier.

R-hat proxy:

- Provenance: standard split-chain variance diagnostic adapted to local stored
  draws.
- Justification: useful for detecting gross multi-chain incoherence.
- Failure mode: short random-walk chains and constrained selected subspace make
  R-hat only a rough diagnostic.
- Early diagnostic: explicit proxy label and no final convergence claim.
- Promotion status: veto/support diagnostic, not publication-grade convergence.

## Skeptical Plan Audit

Wrong baseline risk: the plan could drift back to stale D75/D246/D258 evidence.
Mitigation: require D361/D362/D363 exact artifacts and hashes.

Proxy-metric risk: short-chain R-hat could be over-read as posterior validity.
Mitigation: D364 only supports selected-subspace posterior mechanics.

Boundary risk: `pac`, `lamb_cbl`, and `rho_z` may create a ridge or boundary
posterior. Mitigation: watched ranges and cross-chain spreads are required
outputs and can veto.

Hidden full-dimension risk: selected proposal ignores many parameters.
Mitigation: full-54 convergence is a declared nonclaim and next gate.

Artifact-answer risk: another smoke trace would not answer the dossier question.
Mitigation: D364 must write R-hat proxy and cross-chain watched spread tables.

Audit verdict: pass. Execute bounded selected-subspace dossier only.

## Planned Steps

1. Load and validate D361/D362/D363 artifacts.
2. Load Appendix K pydsge model through the D309/D349/D356 setup path.
3. Run four bounded selected-subspace chains using the D362 proposal.
4. Store chain trace and compact draws.
5. Compute per-chain summaries, rejection classifications, selected-parameter
   R-hat proxy, and watched cross-chain spreads.
6. Classify route as selected-subspace support, weak/incoherent partial, or
   blocker.
7. Write phase result, node card, senior-PI readout, result JSON, route matrix,
   and artifact manifest.

## Stop Conditions

- Stop as blocked if required artifacts are missing or setup fails.
- Stop as blocked if chains cannot move or finite proposal rates fail.
- Stop as weak/incoherent if chains move but split diagnostics are poor.
- Stop before full-54 posterior claims, production MCMC, counterfactuals,
  Appendix replication, or final BGS truth claims.
