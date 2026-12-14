# BGS D195 Longer Corrected Synthetic Recovery And Dynare Replay Plan

Date: 2026-06-29

## Objective

D195 tests whether the D192-D193 corrected-DGP recovery gap shrinks with longer
corrected synthetic samples, and whether any remaining gap is confirmed by
Dynare under the same fixed measurement-covariance contract.

This is the next source-backed move after D194. D194 refreshed the report, but
the independent synthetic-data or known-truth committee blocker remains open.

## Skeptical Plan Audit

Wrong-baseline risk: using D182/D183 samples would reintroduce the shock-sigma
mapping bug. D195 must generate fresh corrected samples using the explicit
`e_* -> sig_*` map from D192.

Proxy-metric risk: a bounded local recovery search on longer samples is not
publication-grade posterior recovery. It can classify finite-sample versus
persistent local recovery geometry only.

Artifact-answer risk: a longer sample without Dynare replay would leave open
whether the result is pydsge-only. D195 therefore runs Dynare replay for the
truth and local-best points on accepted longer corrected samples.

Budget risk: full posterior/MCMC is forbidden here. Runtime commands are
bounded probes/objective evaluations only.

Audit verdict: pass for bounded diagnostic execution.

## Evidence Contract

Question: Does the corrected-DGP recovery gap shrink materially when corrected
synthetic samples are longer?

Baseline or comparator:

- D192 corrected 186-observation samples, with local-best gains near `16.2`
  posterior units, or about `0.087` per observation;
- D193 corrected 186-observation Dynare replay, with worst same-object residual
  below `4.4e-05`.

Primary diagnostic:

- per-observation best-minus-truth posterior/likelihood gap from a bounded local
  recovery search on corrected 372/744-observation samples.

Diagnostics that can veto:

- corrected generation fails for all length/scale attempts;
- pydsge true/local-best evaluations are nonfinite;
- Dynare parser/objective/prior extraction fails;
- pydsge-Dynare same-object likelihood residual exceeds tolerance.

Diagnostics that are explanatory only:

- selected accepted scale;
- displacement size and direction;
- total log-likelihood gaps.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior/MCMC;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim;
- no source YAML/data/model edits.

## Execution Shape

1. Generate corrected synthetic samples at lengths `372`, `372`, and `744`,
   trying scale `0.15` first and smaller scales only if needed for finite
   no-flag paths.
2. Run the same small corrected-DGP local recovery search used in D192.
3. Compare total and per-observation gaps with D192.
4. Replay truth and local-best points in Dynare for accepted samples.
5. Write a phase result, gap ledger update, node card, and senior-PI readout.

## Stop Conditions

Stop on all-sample generation failure, nonfinite fixed-R evaluation, Dynare
same-object parity failure, source/model edit boundary, or declared budget
frontier. Do not run posterior/MCMC.
