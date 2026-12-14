# BGS D223 Limited-B16 Known-Truth Validation After Posterior Gate Plan

## Objective

Reclassify the independent synthetic-data/known-truth blocker after D221/D222
accepted limited-B16 posterior interpretation. The question is whether D198,
D213, D218, D221, and D222 together close known-truth validation for the
limited-B16 surface, or whether known-truth validation remains a separate open
target.

D223 is a closure gate, not a new sampler run.

## Skeptical Plan Audit

Audit verdict: pass for target-class separation.

Risks checked:

- Wrong baseline: D223 uses limited B16 as the D219 surface of record, not as a
  final BGS candidate.
- Proxy drift: clean selected-point likelihood parity and real-data posterior
  interpretation cannot automatically certify known-truth recovery.
- Hidden assumption: D222 accepted append-only equivalence for empirical
  limited-B16 posterior interpretation only; D223 must not transfer it to
  synthetic known-truth validation unless the target object matches.
- Artifact mismatch: D223 must output a closure matrix and next runtime target,
  not another generic blocker memo.
- Stop condition: if posterior known-truth validation is absent, keep the
  synthetic blocker open and name the smallest legitimate next run.

## Evidence Contract

Question: Does the project now have accepted synthetic/known-truth validation
for the limited-B16 surface?

Baseline/comparator:

- D198 scale-consistent accepted-amplitude truth repair;
- D213 clean Dynare selected-point harness;
- D218 synthetic/known-truth cross-implementation gate;
- D221 posterior interpretation packet;
- D222 append-only posterior equivalence defense.

Primary pass criterion:

- Known-truth validation closes for limited B16 only if the same declared
  accepted-amplitude DGP, truth vector, measurement covariance, pydsge
  likelihood, Dynare likelihood, recovery target, and posterior/equivalent
  validation object all pass under one consistent surface.

Veto diagnostics:

- selected-point parity only, no end-to-end validation command;
- real-data posterior evidence transferred to synthetic known-truth target
  without a matching DGP;
- no posterior/equivalent validation on generated data;
- no accepted recovery tolerance or posterior target for generated data;
- final BGS claims made from limited-B16 synthetic evidence.

Explanatory diagnostics:

- closure matrix;
- target-class transfer audit;
- next bounded runtime protocol recommendation.

Nonclaims:

- no final BGS truth;
- no full-amplitude validation;
- no synthetic posterior recovery claim unless the D223 closure rows pass;
- no committee-readiness claim.

## Required Artifacts

- `run/d223_known_truth_validation_closure_matrix.tsv`
- `known_truth_validation_after_posterior_gate.md`
- `d223_phase_result.md`
- `d223_gap_ledger_update.md`
- `senior_pi_readout_d223.md`
- master-program and report update if the blocker status changes.

## Stop Conditions

Stop after classifying the synthetic/known-truth blocker and naming the next
bounded runtime protocol. Do not run posterior/MCMC in D223.
