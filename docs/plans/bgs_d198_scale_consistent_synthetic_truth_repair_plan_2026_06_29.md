# BGS D198 Scale-Consistent Synthetic Truth Repair Plan

Date: 2026-06-29

## Objective

D198 tests the validation-contract issue exposed by D197. The D196 synthetic
samples were generated with structural residuals equal to `scale * B16 sigma`,
where `scale = 0.15`, but the truth vector used for likelihood evaluation kept
the full B16 shock standard deviations. D198 asks whether declaring the
synthetic truth with the same scaled shock standard deviations used in the DGP
collapses the recovery gap.

## Skeptical Plan Audit

Wrong-baseline risk: D198 must use D196 measurement-consistent corrected
samples, because D182/D183 samples still carry the old shock-name fallback bug.

Proxy-metric risk: a scale-consistent likelihood test is still a bounded
diagnostic, not posterior validation. It can repair or reject the synthetic
validation contract, but it cannot certify committee readiness.

Hidden-assumption risk: scaling shock standard deviations changes the
declared parameter vector. This is legitimate only because the synthetic
source residuals were explicitly generated with that scale. D198 must report
this as a declared-DGP correction, not as a model re-estimation.

Artifact-answer risk: pydsge-only evidence is insufficient after D193-D197.
D198 must replay truth and selected comparator points in Dynare if pydsge
evaluations are finite.

Audit verdict: pass for bounded corrective diagnostic execution. No
posterior/MCMC, source YAML/data/model edits, final candidate certification,
paper-error claim, or committee-readiness claim is authorized.

## Evidence Contract

Question: Does the D196/D197 recovery gap persist when the synthetic truth
vector declares `sig_i`, `sig_r`, `sig_z`, and the other structural shock
standard deviations at the same `scale * sigma` values used to generate the
synthetic residuals?

Baseline or comparator:

- D196 full-sigma truth vector and D196 local-best point;
- D197 endpoint-active joint profile;
- D196 measurement-consistent synthetic samples and fixed-R likelihood.

Primary diagnostic:

- pydsge and Dynare truth-versus-comparator likelihood/posterior gaps under a
  scale-consistent declared truth vector.

Diagnostics that can veto:

- scale-consistent truth evaluation is nonfinite;
- Dynare selected-point replay fails parser/objective/prior extraction;
- pydsge-Dynare same-object likelihood residual exceeds tolerance;
- scaled shock-sigma vector violates support bounds.

Diagnostics that are explanatory only:

- prior contribution from scaled shock standard deviations;
- one-parameter residual profiles after the scale correction;
- comparison against D196 local-best and D197 joint-profile endpoint.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior/MCMC;
- no committee submission readiness;
- no final BGS truth or paper-error claim;
- no source YAML/data/model edits.

## Execution Shape

1. Load D196 measurement-consistent corrected samples.
2. Build a scale-consistent truth vector by multiplying every structural shock
   standard deviation by the sample scale.
3. Evaluate the full-sigma truth, the scale-consistent truth, the D196
   local-best point, and the D197 joint endpoint point.
4. Run a small residual profile around the scale-consistent truth on the four
   active parameters.
5. Replay selected finite points in Dynare under the same fixed-R contract.
6. Classify whether the synthetic blocker is a declared-DGP scale error,
   remains a recovery/identification problem, or is blocked by parity.

## Stop Conditions

Stop on missing D196/D197 artifacts, nonfinite scale-consistent truth,
Dynare same-object parity failure, source/model edit boundary, or declared
budget frontier. Continue through isolated failed profile rows if the main
truth/comparator evidence remains finite.
