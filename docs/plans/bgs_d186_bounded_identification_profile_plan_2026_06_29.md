# BGS D186 Bounded Identification Profile Plan

Date: 2026-06-29

## Objective

D185 classified the remaining independent synthetic-data blocker as a
model-surface or identification recovery problem on the current B16 candidate
surface. D186 profiles the active directions before any posterior/MCMC run.

## Active Directions From D185

- `mean_Pi`
- `phi_pi`
- `trend`
- `sig_i`
- `sig_r`
- `sig_z`

## Evidence Contract

Question: Around the D183 intermediate-amplitude synthetic samples, does the
known-truth recovery failure look like a smooth identification ridge, a boundary
or prior artifact, or a candidate-surface/model-design problem that requires a
new model decision before posterior claims?

Baseline or comparator: the D183 generating vector and D183 bounded local-best
vectors, with fixed measurement-error covariance and the D184 pydsge-Dynare
same-object likelihood contract.

Primary diagnostic: bounded one-dimensional likelihood/prior/posterior profiles
for the six D185 active directions on the three D183 samples.

Diagnostics that can veto:

- inability to evaluate the D183 generating vector;
- profile evaluations dominated by numerical errors or non-finite likelihoods;
- missing local-best vectors or displacement evidence;
- any discovered mismatch with the D184 fixed-R likelihood contract.

Diagnostics that are explanatory only:

- shape of one-dimensional profiles;
- size of prior contribution;
- whether local-best movement sits near an endpoint of the bounded profile;
- parameter-by-parameter consistency across seeds.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Execution Shape

1. Build a package-local D186 script.
2. Read D183 displacement evidence and D184 best-mode vectors.
3. For each seed and active direction, evaluate a bounded profile connecting
   the generating value to and beyond the local-best value where safe.
4. Record likelihood, prior, posterior, non-finite states, and best grid
   location.
5. Classify each direction as smooth interior improvement, endpoint pressure,
   weak/flat direction, or blocked/nonfinite.
6. Classify the aggregate next action:
   - source-backed model-surface review,
   - longer/stronger synthetic identification protocol,
   - posterior pilot justified,
   - or true blocker requiring senior-PI decision.

## Stop Conditions

Stop only if the profile cannot be evaluated because of missing artifacts,
repeated non-finite numerical failures, a source/model decision boundary, or the
declared execution budget frontier. A single direction failure should be
recorded and the remaining directions should still be profiled.
