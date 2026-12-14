# BGS D207 Accepted-Amplitude Synthetic Validation Closure Gate Plan

## Objective

Audit whether the newly declared independent synthetic-data or known-truth
committee blocker is closed, partially evidenced, or still open after D206.
The immediate output is a closure-gate matrix for the accepted-amplitude lane,
not a new posterior run and not a claim that the report is committee-ready.

## Skeptical Plan Audit

Audit verdict: pass for a bounded closure-gate audit.

The risky failure mode after D206 is to treat a nominated low-amplitude
protocol lane as if it were validation closure. D207 prevents that by checking
each required closure condition separately: final candidate, DGP, shock scale,
measurement covariance, truth vector, recovery criterion, pydsge evidence,
Dynare evidence, posterior or equivalent validation, and report-ready
nonclaims.

Material risks checked:

- wrong baseline: use D206 as a protocol nomination and D203 as the prior
  boundary, not older pre-D198 recovery-pressure artifacts;
- proxy metric drift: same-object likelihood parity can support code
  consistency, but cannot by itself close known-truth recovery;
- missing stop condition: stop after classifying closure requirements and
  identifying the next progress-bearing node;
- unfair comparison: do not require full-amplitude validation if the accepted
  lane is explicitly low-amplitude, but do require the report to label that
  limitation plainly;
- environment mismatch: D207 is a TSV/JSON synthesis from existing artifacts,
  so it does not depend on Dynare, pydsge, or MCMC runtime;
- artifact mismatch: generate machine-readable and senior-PI-readable closure
  records, not a governance-only note.

## Evidence Contract

Question: Does D206 close the independent synthetic-data or known-truth
committee blocker, and if not, which exact closure conditions remain open?

Baseline: D206 verdict
`D206_ACCEPTED_AMPLITUDE_PROTOCOL_NOMINATED_BUT_SYNTHETIC_BLOCKER_OPEN`.

Primary criterion:

- D207 may classify the synthetic blocker as closed only if every closure
  condition is `PASS`: selected final candidate, package-local pydsge and
  Dynare candidate surfaces, declared DGP, accepted shock-scale semantics,
  fixed measurement covariance, scale-consistent truth vector, declared
  recovery criterion, pydsge evidence, Dynare replay, posterior or equivalent
  known-truth validation, and report-ready nonclaims.

Veto diagnostics:

- final candidate is still limited or nonfinal;
- DGP or truth vector is not declared for the final selected candidate;
- accepted-amplitude lane lacks posterior/equivalent validation;
- evidence only establishes likelihood parity, not known-truth recovery;
- required D182/D198/D203/D204/D206 artifacts cannot be resolved.

Explanatory diagnostics:

- highest accepted amplitude;
- accepted and rejected amplitude counts;
- worst pydsge-Dynare selected-point likelihood residual;
- scale-consistent truth dominance over previous recovery points;
- which closure rows are pass, partial, fail, or blocked.

Nonclaims:

- no publication-grade synthetic recovery unless the closure matrix passes;
- no posterior/MCMC validity;
- no final BGS truth;
- no committee submission readiness;
- no claim that scale `0.15` represents the full-amplitude B16 DGP.

## Required Artifacts

- D207 closure matrix TSV;
- D207 result JSON;
- D207 phase result;
- D207 gap-ledger update;
- D207 senior-PI readout;
- D207 node card;
- master-program update;
- monograph refresh only if the closure audit materially improves
  reader-facing clarity.

## Stop Conditions

Stop D207 after the closure gate classifies the synthetic blocker and records
the next source-backed node. Do not start unbounded posterior/MCMC or edit
source YAML/data/model files. If the closure matrix unexpectedly passes all
rows, stop for a separate final-report verification gate rather than calling
the overall project complete.
