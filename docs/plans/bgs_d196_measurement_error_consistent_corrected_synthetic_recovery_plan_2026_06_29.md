# BGS D196 Measurement-Error-Consistent Corrected Synthetic Recovery Plan

Date: 2026-06-29

## Objective

D196 tests whether the persistent D195 corrected-DGP recovery gap is caused or
amplified by a validation-design mismatch: synthetic observations were generated
as structural observables without measurement-error draws, while the likelihood
was evaluated with the fixed Dynare measurement-error covariance.

## Skeptical Plan Audit

Wrong-baseline risk: using D182/D183 samples would reintroduce the old
shock-sigma mapping bug. D196 must use the corrected `e_* -> sig_*` shock map.

Proxy-metric risk: this is not posterior validation. It is a bounded diagnostic
for whether the synthetic validation design is internally coherent.

Hidden-assumption risk: adding measurement noise changes the DGP. That is
legitimate only because the evaluation likelihood already includes fixed
measurement noise. D196 must report this as a measurement-contract diagnostic,
not as final model evidence.

Artifact-answer risk: pydsge-only recovery would not answer cross-software
consistency. D196 must run a Dynare truth/local-best replay if accepted samples
are generated.

Audit verdict: pass for bounded diagnostic execution. No posterior/MCMC,
source YAML/data/model edits, or committee-ready claims are authorized.

## Evidence Contract

Question: Does adding measurement-error draws consistent with the fixed-R
likelihood materially reduce the corrected synthetic recovery gap?

Baseline or comparator:

- D195 structural-only corrected longer samples, mean per-observation gap
  `0.0865662`, ratio `0.992` relative to D192;
- D193/D195 Dynare same-object residuals below `4.4e-05`.

Primary diagnostic:

- per-observation best-minus-truth likelihood/posterior gap on
  measurement-error-consistent corrected synthetic samples.

Diagnostics that can veto:

- generation fails for all samples;
- fixed-R pydsge true/local-best evaluation is nonfinite;
- Dynare replay fails parser/objective/prior extraction;
- pydsge-Dynare likelihood residual exceeds tolerance.

Diagnostics that are explanatory only:

- total gaps;
- accepted scale;
- local displacement directions;
- measurement-error sample summary.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior/MCMC;
- no committee submission readiness;
- no final BGS truth;
- no paper-error claim;
- no source YAML/data/model edits.

## Execution Shape

1. Generate corrected synthetic samples with structural shocks and independent
   measurement-error draws using the D170/Dynare measurement `stderr` vector.
2. Use lengths `372`, `372`, and `744` at scale `0.15`, matching D195.
3. Run the same bounded local recovery search.
4. Replay truth/local-best points in Dynare under the same fixed-R contract.
5. Classify whether D195 is a structural-only synthetic-design artifact or a
   persistent corrected-DGP recovery problem.

## Stop Conditions

Stop on all-sample generation failure, nonfinite fixed-R evaluation, Dynare
same-object parity failure, source/model edit boundary, or declared budget
frontier. Do not run posterior/MCMC.
