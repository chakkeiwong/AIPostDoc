# BGS D187 Source-Constrained Recovery Geometry Audit Plan

Date: 2026-06-29

## Objective

D186 found endpoint pressure in most active synthetic recovery directions,
especially `sig_i`, `sig_r`, `sig_z`, and `phi_pi`. D187 must determine whether
that pressure is a genuine candidate-surface problem or a synthetic test-design
problem caused by calling the unscaled B16 shock-standard-deviation vector the
"truth" after generating lower-amplitude synthetic data.

## Evidence Contract

Question: For the D182/D183 scale-`0.15` synthetic samples, does a
scale-corrected shock-standard-deviation vector explain the recurring shock
scale endpoint pressure?

Baseline or comparator:

- nominal D183 generating vector;
- shock-scale-corrected vector where `sig_i`, `sig_r`, and `sig_z` are adjusted
  by the synthetic amplitude scale;
- D183 local-best vector and D186 profile evidence.

Primary pass/fail diagnostic:

- Compare likelihood, prior, and posterior at the nominal vector,
  scale-corrected shock vector, and D183 local-best vector for each accepted
  D182 scale-`0.15` sample.

Diagnostics that can veto:

- pydsge setup cannot be imported in the accepted BGS environment;
- D182 generator does not actually scale innovations by `scale * shock_sigma`;
- scale-corrected vectors are outside support or non-finite;
- fixed-R evaluation contract diverges from D183.

Diagnostics that are explanatory only:

- amount of local-best gap explained by scale-corrected shock standard
  deviations;
- residual non-shock gap after shock correction;
- whether `phi_pi` remains an active residual direction.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Execution Shape

1. Inspect and record the D182 synthetic generator contract.
2. Build a package-local diagnostic script using the D183 fixed-R pydsge setup.
3. Evaluate nominal, shock-scale-corrected, and local-best points on the three
   D183 samples.
4. Classify whether shock endpoint pressure is largely explained by the
   amplitude-scaled DGP.
5. Record the residual recovery geometry and next legitimate frontier.

## Stop Conditions

Stop only on a real missing artifact, environment import failure after using the
accepted pydsge environment, non-finite support failure, source/model decision
boundary, or declared budget frontier.
