# D238 Phase Result: Synthetic Validation Substitute-Evidence Certificate

Date: 2026-06-30

## Verdict

```text
D238_SUBSTITUTE_EVIDENCE_CERTIFICATE_ACCEPTED_BLOCKER_BOUNDARY
```

## What Was Tested

D238 assembled the existing D207, D218, D227, D228, D231, and D232 synthetic
validation evidence into a committee certificate. It did not run another blind
chain extension.

## Main Findings

- The accepted-amplitude \(0.15\)-scale DGP, scale-consistent truth vector, and
  selected-point pydsge/Dynare replay rows pass.
- A single end-to-end pydsge/Dynare generated-data posterior or
  accepted-equivalent validation pipeline is still missing.
- Generated-data posterior/equivalent known-truth validation still fails the
  committee closure criterion.
- For all three generated-data samples, best-minus-truth target gaps worsen
  monotonically from D227 to D228 to D231.
- At D231, the watched diagnostics contain 6 truth-coverage failures, 7 R-hat
  failures, 12 drift failures, and 16 watched rows failing at least one local
  validation check.

## Committee Claim Boundary

Allowed claim: limited B16 has a preserved accepted-amplitude synthetic DGP,
selected-point pydsge/Dynare likelihood parity, and finite generated-data
posterior mechanics on three \(0.15\)-scale samples.

Forbidden claim: limited B16 has passed publication-grade synthetic
known-truth validation.

Next protocol: either write and run a reviewed generated-data posterior or
accepted-equivalent validation protocol, or formally accept a narrower
substitute-evidence standard. Another blind chain extension is rejected as the
next primary action.

## Artifacts

```text
run/d238_synthetic_validation_substitute_evidence_certificate.py
run/d238_synthetic_validation_substitute_evidence_certificate_result.json
run/d238_validation_closure_matrix.tsv
run/d238_target_gap_progression.tsv
run/d238_substitute_evidence_claims.tsv
```
