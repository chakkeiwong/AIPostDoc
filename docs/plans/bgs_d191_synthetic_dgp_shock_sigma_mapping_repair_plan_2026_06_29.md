# BGS D191 Synthetic DGP Shock-Sigma Mapping Repair Plan

Date: 2026-06-29

## Objective

D191 tests whether the D182/D183 synthetic paths were generated with effective
shock standard deviations equal to the amplitude `scale` rather than
`scale * sig_*`, because the generator maps pydsge shock names (`e_i`) against
parameter names (`sig_i`).

## Skeptical Plan Audit

Wrong-baseline risk: D187 tested `0.15 * sig_*` and found it worse, but that
does not test the observed code path if the generator fell back to `1.0` for
shock sigmas. D191 must test the actual mapping implied by the generator.

Proxy-metric risk: a point comparison is diagnostic only. Passing would repair
the synthetic-DGP interpretation; it would not certify posterior validity or
committee readiness.

Artifact-answer risk: D191 must preserve a table that shows the shock-name to
parameter-name mapping, the realized residual standard deviations, and the
likelihood comparison for nominal, D187-scaled, D190 joint-best, and
effective-scale vectors.

Audit verdict: pass for bounded diagnostic execution.

## Evidence Contract

Question: Were the D182/D183 synthetic recovery failures driven by a
misdeclared known-truth parameter vector for the generated shocks?

Baseline or comparator:

- nominal D183 generating vector;
- D187 `0.15 * sig_*` scaled-shock vector;
- D190 joint best;
- D191 effective-scale vector with `sig_z`, `sig_i`, and `sig_r` set to the
  D182 scale `0.15`, plus optional all-shock effective-scale diagnostic.

Primary diagnostic:

- fixed-R pydsge log prior, log likelihood, and log posterior on the three
  accepted D183 scale-`0.15` samples.

Diagnostics that can veto:

- inability to locate D182 generator and accepted arrays;
- inability to locate D183 setup/evaluation script;
- evidence that shock names already map to `sig_*` in the generator;
- nonfinite effective-scale evaluations.

Diagnostics that are explanatory only:

- realized residual standard deviations;
- prior penalty changes;
- comparison to D190 joint best.

Nonclaims:

- no posterior convergence;
- no publication-grade synthetic recovery;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Execution Shape

1. Create a package-local D191 diagnostic script.
2. Read the D182 generator, D182 arrays, D183 setup/evaluation helper, D187
   point comparison, and D190 joint summary.
3. Build point comparisons for nominal, D187 scaled, D191 effective-scale, and
   D190 joint-best vectors.
4. Classify whether the known-truth blocker is mainly a synthetic-DGP mapping
   error, a residual policy/interaction problem, or still a broad model-surface
   issue.

## Stop Conditions

Stop on missing evidence, nonfinite effective-scale evaluation, source/model
decision boundary, or declared budget frontier. Do not run posterior/MCMC.
