# BGS D372 Plan: Appendix K Source/Model Identification Replay

Date: 2026-07-03 HKT

## Objective

Turn the D371 Appendix K geometry route into defensible source/model evidence.
D372 asks whether the broad D368/D370 chain separation is explained by a
likelihood/posterior ridge around the D361 point, by drifting into clearly worse
posterior regions, or by a source/model/measurement block that needs a new
repair node before any more sampler runtime.

D372 is a bounded replay and profile diagnostic. It does not run MCMC, does not
change source model files, and cannot certify Appendix K replication.

## Starting Evidence

- D368 full-54 all-at-once sampler: finite/moving/source-safe but only `8/54`
  R-hat proxy passes.
- D370 block sampler: finite/moving/source-safe but only `1/54` R-hat proxy
  pass.
- D371 classifier: `41/54` persistent chain-separation hints, no root-gap
  collapse, no boundary-collapse flags, and all eight families broad.
- D89 precedent: when sampler variants fail broadly, the next legitimate move
  is source/model identification evidence, not blind sampler lengthening.

## Evidence Contract

Question: Does D371's `ridge_nonidentification_candidate` route survive direct
replay/profiling evidence, and what is the next Appendix K debugging branch?

Baseline/comparator:

- Baseline is the D361 Appendix K candidate at lprob `-598.7725069859783`.
- Comparators are representative D368/D370 chain states and one-dimensional
  profiles around D361 for the worst D371 parameters.

Primary outputs:

- representative-state replay table: per-chain high, median, and low stored
  lprob states replayed through pydsge with lprior, llike, lprob, source guard,
  root gaps, and family deviations from D361;
- parameter-profile table: bounded one-dimensional profiles for the top
  persistent D371 dimensions, decomposing posterior movement into likelihood
  and prior components;
- source/YAML anchor table for each profiled parameter;
- route decision:
  - `ridge_supported_source_model_audit_next` if profiles are flat or contain
    comparable likelihood/posterior values across separated states/families.
  - `sampler_drift_from_sharp_d361_next` if representative states are uniformly
    far worse and profiles are locally sharp, nominating a local-mode sampler
    rather than ridge reporting.
  - `source_anchor_specific_repair_next` if a small source/model block explains
    the weak geometry and nominates a concrete repair node.

Pass criterion:

- D372 passes if it produces a concrete next branch and report-ready evidence.
  It does not need to solve convergence.

Veto diagnostics:

- Missing D368/D370/D371 artifacts or model setup failure.
- Treating replayed short-chain states as posterior samples.
- Treating flat profiles as proof of non-identification without source/model
  explanation.
- Treating uniformly worse drifting states as posterior evidence.
- Running new MCMC or editing source YAML/data/model files.

## Default And Assumption Audit

Top D371 dimensions:

- Provenance: D371 parameter geometry table.
- Justification: they are the actual full-54 dimensions blocking Appendix K
  posterior coherence.
- Failure mode: D371 labels may overemphasize short-chain R-hat.
- Early diagnostic: D372 directly replays states and profiles lprior/llike.
- Promotion status: diagnostic target list.

D361 as baseline:

- Provenance: D361 late-stage source-root-guarded Appendix K candidate.
- Justification: D368/D370 both start there, and it remains the best lprob
  reference in current Appendix K chain diagnostics.
- Failure mode: D361 may be a local point, not the global mode.
- Early diagnostic: profile best gains and representative-state best gains.
- Promotion status: current baseline, not truth.

One-dimensional profiles:

- Provenance: standard likelihood-surface debugging and D309/D348-style local
  diagnostics.
- Justification: smallest bounded evidence for flatness/sharpness by parameter.
- Failure mode: ridges can be multivariate and invisible in one-dimensional
  slices.
- Early diagnostic: pair with representative-state family deviations and
  nonclaim boundary.
- Promotion status: explanatory evidence only.

## Skeptical Plan Audit

Wrong-baseline risk is controlled by using D361, the common start and current
best Appendix K lprob reference. Proxy-metric risk is controlled by using D371
only to choose targets, then replaying the actual pydsge objective. Artifact
mismatch risk is controlled by validating parameter order and source guard
status. The plan explicitly avoids the tempting but weak move of simply making
D370 chains longer after D370 showed no breakthrough.

Audit verdict: pass. Execute bounded replay/profile audit.

## Planned Steps

1. Load D361 candidate, D368/D370 draws, D371 parameter table, D369 family
   mapping, and Appendix K YAML/data.
2. Set up the Appendix K pydsge model with the same package-local data and
   observation covariance pattern used in D309/D368.
3. Replay representative D368 and D370 states selected by chain and lprob
   quantile.
4. Profile the top persistent D371 parameters and watched financial/root
   parameters around D361.
5. Map profiled parameters to source/YAML anchors and role hints.
6. Write D372 result, tables, phase result, node card, and senior-PI readout.
7. Patch D373 according to the D372 route before further runtime.

## Stop Conditions

- Stop as setup blocked if pydsge/model setup fails.
- Stop after D372 route decision and artifacts.
- Do not claim posterior convergence, Appendix K replication, paper error,
  final BGS truth, or committee readiness from D372.

