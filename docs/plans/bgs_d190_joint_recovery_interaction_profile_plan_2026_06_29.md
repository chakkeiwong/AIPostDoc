# BGS D190 Joint Recovery-Interaction Profile Plan

Date: 2026-06-29

## Objective

D190 asks whether the D188/D189 known-truth recovery gap is separable or
joint. The active directions are `sig_i`, `phi_pi`, `sig_r`, and `sig_z`.

## Skeptical Plan Audit

Potential wrong baseline: replaying the D107 SW/Pfeifer capital-shock
coefficient would be redundant, because the live B16 synthetic surface already
uses the `k_1*gamma^2*phiss*eps_i` capital-law coefficient. D190 therefore
does not repeat D107. It profiles the live B16 surface used by D183-D189.

Proxy-metric risk: grid likelihood profiles are diagnostic only. They cannot
certify posterior validity, synthetic recovery, or committee readiness.

Artifact-answer risk: the run must preserve seed-level profile rows and a
summary explaining whether joint movement changes the interpretation of D189.

Audit verdict: pass for bounded diagnostic execution.

## Evidence Contract

Question: Does a joint movement in `sig_i`, `phi_pi`, `sig_r`, and `sig_z`
explain the D183 known-truth recovery gap better than one-at-a-time profiles?

Baseline or comparator:

- nominal D183 generating vector;
- D183 local-best coordinate search;
- D188 one-at-a-time wider profiles;
- D189 fine `sig_i` profile.

Primary diagnostic:

- fixed-R pydsge log prior, log likelihood, and log posterior on a bounded
  joint grid for the three accepted D183 scale-`0.15` samples.

Diagnostics that can veto:

- missing D183 setup/evaluation script or accepted sample manifest;
- missing D188/D189 profile evidence;
- nonfinite evaluations for the whole joint grid;
- evidence that the live surface is not the D183-D189 B16 surface.

Diagnostics that are explanatory only:

- seed-level best grid points;
- posterior gains over the generating vector;
- comparison to D188/D189 one-at-a-time best values.

Nonclaims:

- no posterior convergence;
- no publication-grade synthetic recovery;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Execution Shape

1. Create a package-local D190 diagnostic script.
2. Load the same D183 accepted scale-`0.15` synthetic samples and fixed-R model
   setup.
3. Evaluate a bounded joint grid for `sig_i`, `phi_pi`, `sig_r`, and `sig_z`.
4. Write seed-level full grid and summary tables.
5. Classify the next frontier: joint scaled-shock profile, policy-response
   interaction, investment-specific residual, or broader identification
   certificate.

## Stop Conditions

Stop on missing inputs, whole-grid nonfinite failure, source/model decision
boundary, or declared budget frontier. Do not run posterior/MCMC.
