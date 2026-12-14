# BGS D185 Known-Truth Recovery Geometry Cause Classification Plan

Date: 2026-06-29

## Objective

D184 shows that the D183 local-best synthetic likelihood improvements are
cross-implementation facts on the tested scale-`0.15` paths, not pydsge-only
artifacts. D185 should classify the cause of that recovery geometry before any
posterior-validity or committee-ready synthetic claim is attempted.

## Candidate Explanations To Separate

1. Finite-sample weak identification: the generated samples are too short or too
   low-amplitude for the generating vector to dominate nearby shock-scale and
   trend/policy directions.
2. Prior/parameterization geometry: the raw prior and transformed sampler
   parameterization may favor nearby points even when likelihood differences
   are modest.
3. Candidate-surface/model-design mismatch: the restricted B16 surface may have
   a synthetic likelihood geometry that systematically prefers different shock
   standard deviations, policy response, trend, or inflation mean, which would
   require a deeper model-surface decision.

## Evidence Contract

Question: Which explanation is best supported by the D177-D184 synthetic
evidence, and what is the next smallest posterior or identification protocol
that could close or honestly certify the independent synthetic-data blocker?

Required diagnostics:

- aggregate D177, D178, D183, and D184 local-search movements by parameter;
- decompose local-best gains into likelihood and prior components;
- compare total and per-observation gains across sample length and amplitude;
- check whether the dominant movements are shock-scale-only or include
  structural/policy/mean-trend directions;
- propose a bounded posterior/identification protocol only after the above
  classification is written.

Pass states:

- `finite_sample_identification_likely`: gains shrink materially with longer
  samples/amplitude and are mostly shock-scale directions.
- `prior_parameterization_geometry_likely`: prior or transform terms explain a
  material fraction of the local-best displacement.
- `model_surface_recovery_blocker_likely`: gains are likelihood-dominated,
  persist per observation, and involve non-shock structural/mean directions.
- `classification_inconclusive`: current artifacts are insufficient and the
  next run must collect a named missing diagnostic.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Next Execution Shape

D185 should first be a bounded aggregation/classification script over existing
D177-D184 artifacts. It should not launch posterior/MCMC until the classifier
has selected a cause class and a protocol with pass/fail criteria.
