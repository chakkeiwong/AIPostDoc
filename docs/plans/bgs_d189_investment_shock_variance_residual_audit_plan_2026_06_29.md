# BGS D189 Investment-Shock Variance Residual Audit Plan

Date: 2026-06-29

## Objective

D188 showed that `sig_i` peaks at the lower grid boundary on all three
D183 scale-`0.15` synthetic samples. D189 audits this as an investment-shock
and capital-accumulation residual, not as a monetary-policy-shock residual.

## Evidence Contract

Question: Why does the intermediate-amplitude synthetic likelihood strongly
prefer much smaller `sig_i` values on the current B16 candidate surface?

Baseline or comparator:

- D183 nominal generating vector and accepted scale-`0.15` synthetic samples;
- D188 wider profile for `sig_i`;
- prior D106-D110 evidence that the SW/Pfeifer executable capital-shock
  convention materially improved the `sig_i` residual surface.

Primary diagnostic:

- inspect the source/code contract for `sig_i`, investment shock naming, and
  capital-accumulation equation provenance;
- compare D188 `sig_i` profile gains with investment-observable sample
  variation and synthetic investment-shock innovations;
- classify whether the residual is likely synthetic-data weak investment-shock
  identification, investment-observable/measurement scaling, known
  capital-shock convention residual, or still inconclusive.

Diagnostics that can veto:

- inability to locate D188 profile evidence;
- inability to locate D182/D183 synthetic arrays;
- missing prior D106-D110 evidence needed for source-backed interpretation;
- evidence that `sig_i` was misidentified again.

Diagnostics that are explanatory only:

- sample standard deviations of investment observations;
- realized investment-shock innovation summaries;
- D188 best multipliers and gains;
- D106-D110 historical residual-improvement summary.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Execution Shape

1. Create a package-local D189 diagnostic script.
2. Read D188 profile summaries, D182 synthetic arrays, and D106-D110 evidence
   rows from the master plan or local package records.
3. Produce a source/code/data audit table for `sig_i`.
4. Produce investment-observable and investment-shock summaries for the D183
   synthetic samples.
5. Classify the next frontier:
   - source-backed capital-shock convention comparison on the synthetic
     recovery protocol;
   - stronger synthetic sample design;
   - investment observable scaling audit;
   - or inconclusive with a named missing diagnostic.

## Stop Conditions

Stop on real missing evidence, support/schema failure, source/model decision
boundary, or declared budget frontier. Do not start posterior/MCMC.
