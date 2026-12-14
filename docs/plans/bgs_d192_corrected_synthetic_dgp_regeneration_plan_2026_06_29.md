# BGS D192 Corrected Synthetic DGP Regeneration Plan

Date: 2026-06-29

## Objective

D192 repairs the D182 synthetic-generator shock-sigma mapping package-locally
and reruns a first known-truth recovery preflight under a correctly declared
DGP.

## Skeptical Plan Audit

Wrong-baseline risk: D183-D190 used synthetic paths whose shock-generation
truth was misdeclared. Those results are useful diagnostics but cannot certify
known-truth recovery. D192 must regenerate paths rather than continue fitting
the misdeclared data.

Proxy-metric risk: a corrected short recovery preflight is still not
publication-grade posterior validation. It can only nominate or block the next
synthetic rung.

Artifact-answer risk: D192 must preserve the corrected generator code, a
shock-name-to-sigma mapping table, accepted/rejected path ledger, point and
local-search recovery tables, and a clear verdict.

Audit verdict: pass for bounded diagnostic execution.

## Evidence Contract

Question: Under a corrected shock-name to `sig_*` mapping, do bounded synthetic
paths still show the same known-truth recovery failure?

Baseline or comparator:

- D182 misdeclared generator evidence;
- D191 effective-scale diagnosis;
- corrected generator with `e_z -> sig_z`, `e_i -> sig_i`, `e_r -> sig_r`, etc.;
- nominal generating parameter vector used by D183.

Primary diagnostic:

- generate corrected finite no-flag synthetic paths at a bounded feasible
  amplitude;
- evaluate nominal truth and a small local recovery search on those corrected
  paths using the fixed measurement-covariance contract.

Diagnostics that can veto:

- corrected generator cannot produce finite no-flag paths at any bounded scale;
- corrected mapping table fails to resolve all pydsge shocks;
- evaluation setup differs from D183 fixed-R setup;
- all local-search/evaluation points are nonfinite.

Diagnostics that are explanatory only:

- accepted scale;
- realized residual and observable summaries;
- local-search displacement;
- per-observation recovery gap.

Nonclaims:

- no posterior convergence;
- no publication-grade synthetic recovery;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim.

## Execution Shape

1. Create a package-local corrected simulation probe.
2. Try bounded amplitudes, starting at the previous accepted scale and lowering
   if corrected `sig_*` mapping causes instability.
3. Preserve accepted arrays and mapping evidence.
4. Run a D183-style fixed-R nominal-vs-local-search recovery preflight on
   accepted corrected paths.
5. Classify the next frontier: corrected-DGP recovery promising, corrected-DGP
   still fails recovery, generation stability blocker, or broader model
   surface issue.

## Stop Conditions

Stop on missing inputs, corrected generation failure at all bounded scales,
evaluation support failure, source/model decision boundary, or declared budget
frontier. Do not run posterior/MCMC.
