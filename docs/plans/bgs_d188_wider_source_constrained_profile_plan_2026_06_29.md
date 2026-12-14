# BGS D188 Wider Source-Constrained Profile Plan

Date: 2026-06-29

## Objective

D186 found endpoint pressure and D187 ruled out the naive scale-corrected shock
truth explanation. D188 widens the profile for the main endpoint-pressure
directions to determine whether the profile has a finite interior optimum or
continues toward source/prior boundaries.

## Directions

- `sig_i`
- `sig_r`
- `sig_z`
- `phi_pi`

## Evidence Contract

Question: On the D183 scale-`0.15` synthetic samples, do the main D186
endpoint-pressure directions peak inside a wider source-constrained profile, or
do they keep moving toward support/prior boundaries?

Baseline or comparator: nominal D183 generating vector, D183 local-best
direction, and D186 bounded profile.

Primary diagnostic: one-dimensional fixed-R pydsge likelihood/prior/posterior
profiles over wider but bounded grids for `sig_i`, `sig_r`, `sig_z`, and
`phi_pi`.

Diagnostics that can veto:

- accepted pydsge environment cannot import/setup the D183 model;
- true-vector evaluation is non-finite;
- profile support handling silently changes model/source files;
- most grid evaluations are non-finite.

Diagnostics that are explanatory only:

- best grid location;
- likelihood versus prior contribution;
- whether optimum sits at grid boundary;
- seed-by-seed consistency.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Execution Shape

1. Create a package-local D188 diagnostic script.
2. Reuse the D183 fixed-R pydsge setup and D183 scale-`0.15` samples.
3. Evaluate wider parameter profiles:
   - shock scales as multipliers of nominal truth over a bounded positive grid;
   - `phi_pi` over a bounded grid inside its prior/support region.
4. Classify each seed/parameter profile as interior peak, lower-bound pressure,
   upper-bound pressure, flat/weak, or nonfinite.
5. Write a phase result and update the committee report if the result changes
   the blocker interpretation.
