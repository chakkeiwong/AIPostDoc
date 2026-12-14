# BGS D360 Plan: Appendix K Guarded Profile Mode Construction

Date: 2026-07-03 HKT

## Objective

Continue the supervised BGS committee-closure debugging run by attacking the
live Appendix K pre-sampler blocker identified in D357-D359. Determine whether
the source-root-guarded Appendix K candidate can be moved to a finite,
guarded, locally less-improvable pre-mode candidate, or whether the remaining
`sig_cbl`/persistence/measurement pressure must be preserved as a real
committee-report blocker.

This phase is a bounded local mode-construction and likelihood-profile
diagnostic. It is not MCMC, not covariance construction, not Appendix table or
figure replication, and not a final BGS truth claim.

## Endpoint Backward Chain

Final committee submission needs a defensible code/report package. The current
same-object Appendix K route cannot support that endpoint until it has at least
one of:

1. a finite, source-root-guarded, locally stable pre-mode candidate that can
   justify the next covariance/mode-certificate preflight; or
2. a precise source/data/model blocker explaining why no such candidate is
   available under the accepted package-local guards.

D360 therefore tries to close this immediate prerequisite. If it passes, the
next phase is a covariance/mode-certificate preflight. If it fails, the next
phase must not be blind optimizer branching; it must inspect the remaining top
directions and decide whether they represent data pressure, source mismatch,
   or a model-boundary nonclaim.

## Starting Evidence

- D357 best source-root-guarded Appendix K candidate:
  `published_named_roots_sigl_0.1_d356`, final lprob about `-1168.196132`.
- D357 final cloud: finite evaluated points but still locally improvable,
  improvement rate about `0.451`, best gain about `1.9034`.
- D359 decomposed the top `sig_cbl:plus` pressure as likelihood-dominated:
  prior delta about `-0.0051`, likelihood delta about `+1.9085`.
- D359 data summary: `CBL` is nonzero in `63/148` quarters, starts in `2002Q4`,
  and reaches about `7.9121`.
- D359 route: `appendix_k_cbl_likelihood_pressure_pre_mode_node`.

## Evidence Contract

Question: Starting from the D357 best Appendix K candidate, can bounded,
source-root-guarded local profile and coordinate construction materially reduce
the remaining cloud pressure enough to justify a covariance/mode-certificate
preflight?

Baseline/comparator: D357 best candidate and D357/D359 final cloud evidence.

Primary promotion criterion:

- Pass only if the final candidate is finite, source-root-guarded, has a
  complete final cloud, finite evaluated cloud rate at least `0.95`, improving
  cloud rate below `0.20`, and best final cloud gain below `1.0`.

Diagnostic classification if the primary criterion fails:

- If lprob improves materially but final cloud still has a large best gain,
  classify as unfinished pre-mode construction and report the remaining top
  directions.
- If final `sig_cbl` profile remains monotone upward across the bounded search
  range, classify as Appendix K CBL likelihood/data pressure rather than an
  already stationary mode.
- If source-root, positivity, or pydsge evaluation guards block movement,
  classify the exact guard or runtime blocker.
- If no source/code mismatch is found, do not create a source-repair node.

Veto diagnostics:

- Any source-root guard violation in a promoted candidate.
- Any non-finite baseline or final candidate.
- Treating local cloud pass as posterior convergence, covariance validity,
  sampler readiness, paper error, or final replication.
- Editing source YAML/data/model files.
- Running MCMC, posterior sampling, covariance construction, counterfactuals,
  or Appendix table/figure replication in this phase.

Explanatory diagnostics:

- One-dimensional profile rows for `sig_cbl`, `rho_z`, `rho_g`,
  `mean_term_spread`, `lamb_cbl`, and related top D357/D359 dimensions.
- Round-by-round coordinate-search trace and lprob gains.
- Prior/likelihood decomposition for accepted moves.
- Final cloud top directions and pressure classification.

Nonclaims:

- D360 does not certify posterior mode, covariance, sampler readiness, Dynare
  agreement, Appendix K table/figure replication, final BGS truth, paper error,
  or committee submission readiness.

Preserved artifacts:

- D360 plan, diagnostic script, profile table, trace, round summary, final
  cloud, route matrix, candidate JSON/NPZ when finite, artifact manifest, node
  card, and phase result.

## Default And Assumption Audit

Active parameter set:

- Provenance: D357/D359 top-pressure rows.
- Justification: these dimensions are the current local obstruction.
- Failure mode: excluding a lower-ranked parameter could leave hidden pressure.
- Early diagnostic: final full cloud over all estimated dimensions.
- Promotion status: hypothesis for local construction only.

Source-root guards:

- Provenance: D356/D357 source-root projection guard.
- Justification: prevents drifting away from the source-compatible Appendix K
  interpretation already accepted as the live route.
- Failure mode: a true mode may require leaving the guard band, which would be a
  source/model-boundary decision rather than a local debug success.
- Early diagnostic: guard rejection counts and final guard report.
- Promotion status: reviewed phase constraint.

Coordinate/profile search:

- Provenance: existing D349/D356 deterministic cloud and bounded continuation
  machinery.
- Justification: cheap, inspectable, and appropriate for pre-mode debugging.
- Failure mode: may fail on curved or interacting likelihood ridges.
- Early diagnostic: persistent top directions and monotone profiles.
- Promotion status: diagnostic/construction hypothesis, not optimizer default.

Cloud pass thresholds:

- Provenance: D349/D356 local readiness gates.
- Justification: same gate keeps this comparable to earlier Appendix I/J/K
  pre-sampler phases.
- Failure mode: a cloud can be quiet at one scale while the candidate is not a
  real posterior mode.
- Early diagnostic: nonclaim boundary and next covariance/mode-certificate
  preflight if the cloud gate passes.
- Promotion status: preflight criterion only.

## Skeptical Plan Audit

Wrong baseline risk: Reusing D341/D354 would resurrect superseded evidence.
Mitigation: start only from D357 best candidate and D359 decomposition.

Proxy metric risk: Cloud improvement is a local diagnostic, not posterior
validity. Mitigation: promotion is only to the next preflight, never to final
replication or sampler readiness.

Hidden assumption risk: `sig_cbl` may encode a transformed shock scale in
pydsge. Mitigation: record local parameter values and avoid interpreting it as
paper truth without later source/code alignment.

Environment risk: pydsge requires the BGS py38 environment and local cache
directories. Mitigation: run only
`/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python` with local
`MPLCONFIGDIR` and `NUMBA_CACHE_DIR`.

Artifact-answer risk: Another improved candidate without classification would
not answer the phase question. Mitigation: final route must state pass,
unfinished pre-mode, CBL monotone/data pressure, or exact guard/runtime blocker.

Audit verdict: pass. The plan is bounded, source-root-guarded, starts from the
live candidate, and preserves nonclaims.

## Planned Steps

1. Load the D357 best candidate and validate baseline source-root guard and
   finite posterior-kernel components.
2. Build one-dimensional bounded profiles for `sig_cbl`, `rho_z`, `rho_g`,
   `mean_term_spread`, `lamb_cbl`, `rho_cbl`, and the remaining top D357
   pressure dimensions.
3. Run bounded coordinate/profile construction using D356 source-root guards,
   pydsge bounds, positivity guards, and deterministic cloud scales.
4. Evaluate the final full deterministic cloud over all estimated parameters.
5. Save a package-local candidate only if finite and guarded.
6. Write a route matrix, node card, phase result, and next-action statement.

## Stop Conditions

- Stop as blocked if D357 candidate, D357 cloud, or Appendix K local YAML/data
  artifacts are missing.
- Stop as blocked if pydsge setup or baseline evaluation fails in the BGS py38
  environment.
- Stop as route-classified if the final cloud fails the primary gate after the
  bounded evaluation budget, but preserve the exact remaining top directions.
- Stop before covariance, MCMC, counterfactuals, or Appendix-output replication.
