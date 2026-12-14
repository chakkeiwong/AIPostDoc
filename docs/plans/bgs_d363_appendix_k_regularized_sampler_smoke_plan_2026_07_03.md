# BGS D363 Plan: Appendix K Regularized Sampler Smoke

Date: 2026-07-03 HKT

## Objective

Use the D361 Appendix K candidate and the D362 regularized SVD proposal to run a
bounded sampler-mechanics smoke test. D363 answers one narrow question:

Can the Appendix K posterior kernel be stepped by a short random-walk sampler
around the D361/D362 package-local candidate without immediate numerical
failure, zero movement, or boundary collapse?

D363 is not a convergence run, posterior inference run, Appendix K table or
figure replication, Dynare agreement claim, paper-error proof, or committee
submission completion.

## Starting Evidence

- D361 candidate:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d361_appendix_k_late_stage_boundary_closure_2026_07_03/local_outputs/appendix_k_extended_1983q1_2019q4_d361_late_stage_boundary_candidate.json`.
- D361 lprob: `-598.7725069859783`.
- D361 local cloud: finite `101/102`, improving rate `0.18811881188118812`,
  best gain `0.06528445403546357`.
- D362 proposal:
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d362_appendix_k_mode_covariance_preflight_2026_07_03/local_outputs/appendix_k_d361_d362_mode_covariance_preflight.npz`.
- D362 route: `regularized_svd_proposal_preflight_pass`, weak pass.
- D362 caveat: the raw selected precision was not PD; min eigenvalue was
  `-0.4397003279924545`.
- Source-sensitive boundary caveat: `pac=0.06242599999999979` and
  `lamb_cbl=0.057623999999999787`, both far below source calibration and prior
  center values.

## Evidence Contract

Question: Does the D361/D362 Appendix K candidate/proposal support short,
bounded sampler mechanics without immediate posterior-kernel failure?

Baseline/comparator:

- Baseline point is the D361 candidate.
- Proposal geometry is the D362 regularized SVD covariance, not a raw Hessian
  covariance certificate.
- Comparator is "no sampler mechanics evidence" after D362; D363 can only
  improve this to a bounded smoke certificate or a classified runtime blocker.

Primary pass criteria:

- Baseline lprior, llike, and lprob are finite and source-root guarded.
- At least two independent short chains run to completion with finite stored log
  probabilities.
- Each chain has nonzero accepted moves and acceptance fraction between `0.02`
  and `0.80`.
- No watched boundary parameter collapses to a support edge or source-root guard
  violation in stored samples.
- The best post-start log posterior improvement remains below `2.0`; this
  prevents a smoke pass from hiding an obvious non-mode problem.

Veto diagnostics:

- Missing D361/D362 artifacts.
- Parameter-name mismatch between D361/D362 artifacts and the live pydsge
  Appendix K model.
- Non-finite baseline.
- Source-root guard violation at baseline or for more than `5%` of stored
  finite samples.
- No accepted moves, all rejections, all acceptances, or persistent non-finite
  proposals.
- Treating this smoke as posterior convergence, posterior validity, final BGS
  truth, or Appendix K replication.
- Editing source YAML/data/model files.

Explanatory diagnostics:

- Per-chain acceptance, finite proposal rate, accepted proposal rate, best gain,
  and final lprob.
- Watched parameter ranges for `pac`, `lamb_cbl`, `sig_cbl`, `rho_z`, `rho_g`,
  and `LEV`.
- Rejection reasons classified as finite-kernel rejection, source-guard
  rejection, or exception.
- Parameter summary across stored draws.

Nonclaims:

- D363 does not certify posterior convergence, posterior covariance, MCMC
  production readiness, Appendix K table/figure replication, Dynare agreement,
  final BGS truth, a paper-error claim, or committee submission readiness.

Preserved artifacts:

- Plan, runner script, chain trace TSV, chain summary TSV, parameter summary
  TSV, rejection classification TSV, route matrix, JSON result, phase result,
  node card, senior-PI readout, and artifact manifest.

## Default And Assumption Audit

Sampler type:

- Provenance: earlier local BGS posterior diagnostics used bounded sampler
  mechanics and stored chain summaries; D363 uses a simpler random-walk
  Metropolis kernel to avoid depending on a production posterior harness before
  mechanics are established.
- Justification: the current question is finite stepping and acceptance, not
  convergence or efficiency.
- Failure mode: a random-walk smoke can pass while a production sampler remains
  poorly tuned or non-converged.
- Early diagnostic: D363 pass label is `sampler_smoke`, and the next gate must
  be a longer posterior/convergence dossier.
- Promotion status: smoke-test mechanism only.

Proposal scale:

- Provenance: D362 regularized SVD proposal after raw precision failed PD.
- Justification: D362 deterministic proposal cloud passed finite and improving
  gates.
- Failure mode: regularization may hide a ridge or boundary non-identification.
- Early diagnostic: record D362 proposal status, best gains, and watched
  parameter ranges; classify boundary caveats in the route.
- Promotion status: weak proposal for smoke, not exact covariance.

Run length:

- Provenance: bounded smoke-test budget appropriate after the first proposal
  preflight.
- Justification: enough to see immediate numerical failure, zero movement, or
  gross boundary collapse without running unbounded posterior/MCMC.
- Failure mode: short chains cannot diagnose convergence or tail behavior.
- Early diagnostic: nonclaim plus next gate must be a bounded convergence
  dossier if smoke passes.
- Promotion status: convenience choice for first mechanics gate.

## Skeptical Plan Audit

Wrong baseline risk: using earlier Appendix K candidates would repeat stale
failures and obscure D361 progress. Mitigation: require D361 candidate and
D362 proposal artifacts by exact path and hash.

Proxy-metric risk: acceptance/finiteness could be misreported as posterior
success. Mitigation: route labels distinguish smoke from convergence and final
replication.

Hidden assumption risk: the D362 proposal is regularized after a non-PD raw
precision. Mitigation: D363 carries the regularized-proposal caveat into every
result and cannot promote it to raw covariance evidence.

Boundary risk: `pac` and `lamb_cbl` are near zero relative to source/prior
anchors. Mitigation: watched-parameter ranges and boundary collapse checks are
veto diagnostics.

Artifact-answer risk: a script that only evaluates a cloud would duplicate D362
instead of testing sampler mechanics. Mitigation: D363 must run sequential
accept/reject chains and write trace artifacts.

Environment risk: pydsge shims/cache and matplotlib/numba cache can fail in the
agent sandbox. Mitigation: set package-local `MPLCONFIGDIR` and
`NUMBA_CACHE_DIR`; stop with classified setup blocker if the live model cannot
be loaded.

Audit verdict: pass. Execute bounded sampler smoke only under the stated
nonclaim boundary.

## Planned Steps

1. Load D361 candidate and D362 proposal; validate required hashes and
   parameter-name alignment.
2. Load the Appendix K pydsge model through the existing D309/D349/D356 setup
   path with package-local cache directories.
3. Evaluate baseline lprior, llike, lprob, and source-root guard.
4. Run two or more short independent random-walk chains using the D362 proposal
   covariance with conservative scale.
5. Store per-step trace and rejection classifications.
6. Summarize chain acceptance, finite rates, best gains, and watched-parameter
   ranges.
7. Classify route as smoke pass, weak/boundary pass, or blocker.
8. Write phase result, node card, senior-PI readout, route matrix, and artifact
   manifest.

## Stop Conditions

- Stop as blocked if required D361/D362 artifacts are missing.
- Stop as blocked if pydsge setup or baseline evaluation fails.
- Stop as blocked if no chain can move or finite proposal rate is below the
  declared threshold.
- Stop as classified weak pass if sampler mechanics are finite but boundary
  caveats remain binding.
- Stop before unbounded MCMC, posterior inference, counterfactuals, or Appendix
  replication.
