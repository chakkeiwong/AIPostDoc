# BGS D238 Synthetic Validation Substitute-Evidence Certificate Plan

Date: 2026-06-30

## Objective

Close or precisely classify the independent pydsge/Dynare synthetic-data /
known-truth committee blocker by assembling a reproducible certificate from
existing evidence. D238 must not run another blind generated-data chain
extension. It must decide whether the current evidence is enough for
committee-grade validation, enough for a substitute-evidence certificate, or
still an unresolved blocker requiring a new validation protocol.

## Entry Conditions

- D207 defines the accepted-amplitude validation lane and shows the remaining
  missing row is posterior or accepted-equivalent known-truth validation.
- D218 confirms selected-point cross-implementation evidence but leaves
  generated-data posterior/equivalent validation open.
- D227, D228, and D231 provide finite generated-data chain continuations.
- D232 rejects another blind length extension as the next primary action.

## Skeptical Plan Audit

- Wrong-baseline risk: treating selected-point likelihood parity as
  known-truth validation. Mitigation: separate same-object likelihood parity
  from generated-data posterior/equivalent validation.
- Proxy-metric risk: treating finite chains as validation. Mitigation: target
  gap monotonicity, truth coverage, R-hat, drift, and unexplained misses are
  veto diagnostics.
- Hidden-assumption risk: treating low-amplitude validation as full-amplitude
  validation. Mitigation: all claims remain limited to the accepted
  \(0.15\)-scale lane.
- Runtime-drift risk: starting another long chain despite D232. Mitigation:
  D238 is an evidence-assembly and certificate run only.
- Artifact-risk: writing a certificate that nobody can audit. Mitigation:
  produce TSV matrices and a run manifest from existing artifacts.

Audit verdict: proceed. The next valid step is a certificate from existing
diagnostics, not another sampler extension.

## Evidence Contract

- Question: can the current limited-B16 synthetic evidence close the committee
  validation blocker, or can it support a defensible substitute-evidence /
  infeasibility certificate?
- Baseline: D207/D218/D227/D228/D231/D232 evidence.
- Pass criterion for validation closure: generated-data posterior/equivalent
  validation passes declared recovery, convergence, cross-software, and
  selected-surface gates.
- Pass criterion for substitute-evidence certificate: all validation-closure
  failures are classified, the evidence supports a bounded nonclaim, and the
  next required protocol is explicit enough for a fresh student to execute.
- Veto diagnostics: any generated-data target gap that worsens with longer
  chains, truth-coverage regression, R-hat/drift warnings, unexplained truth
  misses, missing final-candidate scope, or missing single end-to-end pipeline.
- Explanatory diagnostics: selected-point pydsge/Dynare residuals,
  accepted-amplitude DGP status, chain finiteness, acceptance fractions.
- Nonclaims: no final BGS truth, no final synthetic validation, no final
  committee readiness, no full-amplitude validation, and no paper-error claim.
- Artifacts: D238 script, TSV certificate tables, JSON result, phase result,
  senior-PI readout, and report/master-plan patches if warranted.

## Closure Rule

D238 closes with exactly one of:

- `D238_SYNTHETIC_VALIDATION_CLOSED`;
- `D238_SUBSTITUTE_EVIDENCE_CERTIFICATE_ACCEPTED_BLOCKER_BOUNDARY`;
- `D238_SYNTHETIC_VALIDATION_BLOCKER_OPEN_REQUIRES_NEW_PROTOCOL`.
