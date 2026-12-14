# BGS D361 Plan: Appendix K Late-Stage Boundary Closure

Date: 2026-07-03 HKT

## Objective

Continue from the D360 Appendix K guarded profile candidate and determine
whether the remaining late-stage local cloud pressure can be closed under the
same package-local source-root guards. The special scientific issue is that the
largest D360 remaining direction is `pac:minus`, while the source YAML
calibrates `pac` at `1` and gives an estimation prior `[gamma,2.0,4.0]`. D361
therefore must distinguish ordinary late-stage mode construction from a
near-boundary `pac` result that needs explicit committee-report treatment.

This phase remains pre-sampler. It does not run covariance construction,
posterior sampling, MCMC, counterfactuals, or Appendix table/figure replication.

## Starting Evidence

- D360 final candidate is finite and source-root guarded.
- D360 lprob improved from `-1168.1961` to `-616.2189`.
- D360 eliminated the large initial `sig_cbl` monotone profile: final
  `sig_cbl:plus` best profile gain is about `0.0218`, not the original
  `171.2`.
- D360 still fails the local cloud gate only on improving-rate:
  finite rate `101/102`, best gain `0.2792`, improving rate `0.3168`.
- Top D360 final cloud directions:
  `pac:minus`, `rho_lk:plus`, `alpha:minus`, `rho_u:minus`, `h:plus`,
  `mu_w:plus`, `LEV:plus`, `zeta_w:minus`, `Phi_p:plus`, `sig_c:minus`,
  `sig_i:plus`, `zeta_p:plus`.
- Source YAML anchors:
  `pac : 1`, `pac : [gamma,2.0,4.0]`; `rho_lk : 0.9`,
  `rho_lk : [beta,0.5,0.20]`; `alpha : 0.1901`,
  `alpha : [normal,0.3,0.05]`.

## Evidence Contract

Question: Can the D360 Appendix K candidate be pushed through the local cloud
gate without violating source-root/positivity guards, and if not, is the
remaining failure primarily a `pac`/financial-boundary issue or ordinary
pre-mode incompleteness?

Baseline/comparator: D360 final candidate and D360 final cloud.

Primary promotion criterion:

- Pass only if final candidate is finite and source-root guarded, final cloud
  is complete, finite evaluated cloud rate is at least `0.95`, improving cloud
  rate is below `0.20`, and best final cloud gain is below `1.0`.

Boundary classification criteria:

- If the final candidate pushes `pac` to or below `0.02`, or the best remaining
  `pac:minus` profile still improves at the lower edge, classify as
  `pac_near_zero_boundary`.
- If `lamb_cbl` remains below `0.10` and further negative movement improves
  materially, classify as `cbl_shadow_value_near_zero_boundary`.
- If the cloud gate fails but no boundary criterion fires and best gains remain
  small, classify as `ordinary_late_stage_pre_mode`.

Veto diagnostics:

- Any source-root guard violation in a promoted candidate.
- Any non-finite final candidate.
- Treating a local cloud pass as posterior mode, covariance validity, sampler
  readiness, final Appendix K replication, paper-error proof, or final BGS
  truth.
- Editing source YAML/data/model files.
- Running covariance, MCMC, posterior sampling, counterfactuals, or
  Appendix-output replication.

Explanatory diagnostics:

- One-dimensional final profiles for `pac`, `rho_lk`, `alpha`, `rho_u`, `h`,
  `mu_w`, `LEV`, `zeta_w`, `Phi_p`, `sig_c`, `sig_i`, `zeta_p`, `sig_cbl`,
  and `lamb_cbl`.
- Prior/likelihood split for accepted moves when available.
- Final top cloud directions and guard status.

Nonclaims:

- D361 does not certify posterior mode, covariance, sampler readiness, Dynare
  agreement, Appendix K table/figure replication, final BGS truth, paper error,
  or committee submission readiness.

Preserved artifacts:

- D361 plan, diagnostic script, source-anchor table, baseline screen, profile
  table, line-search trace, round summary, final cloud, summary, route matrix,
  candidate JSON/NPZ when finite, artifact manifest, node card, and phase
  result.

## Default And Assumption Audit

Starting candidate:

- Provenance: D360 package-local candidate.
- Justification: live best source-root-guarded Appendix K state.
- Failure mode: D360 candidate may be on a boundary induced by local search
  rather than a meaningful posterior mode.
- Early diagnostic: D361 boundary profiles for `pac` and `lamb_cbl`.
- Promotion status: warm start only.

`pac` lower-bound treatment:

- Provenance: pydsge prior support and D360 final cloud pressure.
- Justification: moving below zero is not legitimate, but testing near-zero
  behavior is needed because the likelihood pushes down from `0.062`.
- Failure mode: accepting a near-zero `pac` candidate without economic/source
  interpretation would overclaim.
- Early diagnostic: source-anchor table and boundary classification.
- Promotion status: diagnostic boundary hypothesis.

Cloud gate:

- Provenance: D349-D360 local mode-readiness phases.
- Justification: maintains comparability across Appendix I/J/K pre-sampler
  diagnostics.
- Failure mode: local cloud stability is not posterior validity.
- Early diagnostic: explicit nonclaim boundary and next covariance preflight
  only if pass.
- Promotion status: preflight criterion only.

## Skeptical Plan Audit

Wrong baseline risk: Restarting from D357 would re-debug the already-improved
`sig_cbl` issue. Mitigation: D361 starts only from the D360 candidate.

Proxy metric risk: A cloud pass could be mistaken for posterior convergence.
Mitigation: pass only authorizes a covariance/mode-certificate preflight.

Boundary overclaim risk: `pac` moving toward zero conflicts with source
calibration/prior scale and may be economically important. Mitigation: D361
records the source anchors and classifies near-boundary behavior explicitly.

Environment risk: pydsge requires the known py38 environment and local cache
directories. Mitigation: use the established BGS py38 Python and package-local
`MPLCONFIGDIR`/`NUMBA_CACHE_DIR`.

Artifact-answer risk: Another higher-lprob candidate without boundary
classification would not answer the phase question. Mitigation: route matrix
must state pass, `pac_near_zero_boundary`, `cbl_shadow_value_near_zero_boundary`,
or ordinary late-stage pre-mode.

Audit verdict: pass. Execute bounded D361 diagnostics from D360 candidate.

## Planned Steps

1. Load D360 candidate and validate finite baseline under source-root guards.
2. Record source/calibration/prior anchors for D360 top dimensions.
3. Profile D360 top dimensions, especially `pac` and `lamb_cbl`.
4. Run bounded guarded line-search continuation from D360.
5. Evaluate final deterministic cloud over all estimated parameters.
6. Save candidate if finite and guarded.
7. Write route matrix, node card, phase result, and next-action statement.

## Stop Conditions

- Stop as blocked if D360 candidate or required D360 artifacts are missing.
- Stop as blocked if pydsge setup or baseline evaluation fails.
- Stop as route-classified if the bounded budget ends before the cloud gate.
- Stop before covariance, MCMC, counterfactuals, or Appendix-output
  replication.
