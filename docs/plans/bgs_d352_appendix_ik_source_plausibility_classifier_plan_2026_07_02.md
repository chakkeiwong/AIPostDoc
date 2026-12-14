# BGS D352 Appendix I/K Source-Plausibility Classifier Plan

Date: 2026-07-02

## Objective

Classify the remaining Appendix I and Appendix K D350 constrained-continuation
blockers against source/published anchors before any further runtime search.
D352 decides whether I/K should continue as source-backed mode construction,
continue only after tighter source guards, or be preserved as source/model
blockers for the committee report.

## Starting Evidence

- D350 Appendix I remains pre-covariance with best cloud gain `2.4405`,
  improving-cloud rate `0.4234`, `sig_l=0.05`, `rootb1=0.9926`,
  `rootb2=0.6036`, `rootk1=0.9869`, `rootk2=0.6366`.
- D350 Appendix K remains pre-covariance with best cloud gain `2.4735`,
  improving-cloud rate `0.5047`, `sig_l=0.0884`, `rootb1=0.8733`,
  `rootb2=0.8698`, `rootk1=0.8783`, `rootk2=0.8656`.
- D344 establishes the source root formulas
  `rho_qe_b1=rootb1+rootb2`, `rho_qe_b2=-rootb1*rootb2`,
  `rho_qe_k1=rootk1+rootk2`, `rho_qe_k2=-rootk1*rootk2`.
- D344 published root anchors are:
  Appendix I bond `(0.883, 0.899)`, capital `(0.891, 0.872)`;
  Appendix K bond `(0.896, 0.892)`, capital `(0.899, 0.886)`.

## Evidence Contract

Question: Are the D350 Appendix I/K remaining blocked dimensions plausible
source-backed continuation directions, or do they require source-anchor repair
or preservation as source/model blockers?

Baseline/comparator:

- D350 I/K candidates and D350 final clouds.
- D344 official published root anchors and source YAML root formulas.
- D305/D306 package-local YAML prior/calibration rows.

Primary decision criterion:

- For each seed, classify top remaining improving directions and key active
  parameters by source proximity, prior plausibility, root geometry, boundary
  pressure, and CBL/QE source sensitivity.

Diagnostics that can veto further runtime:

- `sig_l` at or near the positive floor with source-prior conflict.
- root geometry far from official published anchors while the cloud still
  pushes toward non-source geometry.
- near-unit persistence/root pressure with positive improving directions.
- active CBL/QE dimensions with no source-backed repair route.

Explanatory diagnostics only:

- simple prior z-scores;
- distance from YAML calibration;
- local cloud gain ranking;
- candidate-versus-published root distance.

Nonclaims:

- D352 does not certify a posterior mode, covariance, sampler readiness,
  Appendix I/K table or figure replication, final BGS replication, paper error,
  or committee submission readiness.

Artifact preserving result:

- D352 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d352_appendix_ik_source_plausibility_classifier_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D352 starts from D350 candidates and clouds, not older D341/D343 geometry. |
| proxy promotion | PASS: classification can authorize a next pre-sampler source-anchor screen only; it cannot promote I/K to covariance or sampler work. |
| missing stop conditions | PASS: route decisions are continue-with-guards, source-anchor screen, preserve-blocker, or blocked classifier. |
| unfair comparison | PASS: published root anchors are used as plausibility anchors, not as proof that local candidates are wrong or right. |
| hidden assumptions | PASS: prior z-scores and root distances are explanatory unless paired with a source-sensitive route issue. |
| stale context | PASS: D350 and D344 are explicit entry artifacts. |
| artifact irrelevance | PASS: output directly determines whether D353 should run source-anchor repair or stop I/K runtime. |

Audit verdict:

```text
D352_PLAN_AUDIT_PASS_SOURCE_PLAUSIBILITY_CLASSIFIER
```

## Work Order

1. Parse D350 I/K summaries, candidates, and final-cloud rows.
2. Parse D344 official root anchors and source formula rows.
3. Parse D305/D306 YAML calibration and prior rows for active parameters.
4. Produce row-level classifier for top cloud directions and active source
   dimensions.
5. Produce seed-level route matrix and node cards.
6. If source-backed next runtime is justified, write exact next-phase handoff
   conditions.

## Allowed

- Package-local scripts and evidence tables.
- Source/YAML/code inspection.
- No likelihood evaluations beyond recomputing static classifications from
  existing D350 evidence.

## Forbidden

- Source YAML/data/model edits.
- Optimizer, covariance, MCMC, posterior, counterfactual, or Appendix-output
  replication commands.
- Final BGS truth, paper-error, or committee-submission claims.

## Stop Conditions

- Stop with `D352_SOURCE_PLAUSIBILITY_CLASSIFIER_ACCEPTED` if both I/K receive
  explicit route decisions.
- Stop with `D352_SOURCE_PLAUSIBILITY_CLASSIFIER_BLOCKED` if required D350,
  D344, D305, or D306 evidence is missing or inconsistent.
