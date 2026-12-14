# BGS D203 Committee Synthetic Validation Boundary Decision Plan

Date: 2026-06-29

## Objective

D203 consolidates the synthetic-data evidence into a committee-facing boundary:
what the current independent pydsge and Dynare synthetic tests prove, what they
do not prove, and what remains required before committee submission can call the
selected candidate validated by known-truth or equivalent synthetic evidence.

## Skeptical Plan Audit

Wrong-baseline risk: D203 must not treat the pre-D198 misdeclared-scale
recovery pressure as evidence against the selected candidate. D198 reclassified
that pressure as a declared-DGP scale mismatch.

Proxy-metric risk: pydsge-Dynare likelihood parity is a code-bridge diagnostic,
not by itself known-truth recovery, posterior validity, or committee readiness.

Hidden-assumption risk: the accepted synthetic paths are low-amplitude
`0.15`-scale stability paths. D203 must not silently promote that to a
full-amplitude B16 DGP unless a reviewed accepted-amplitude protocol exists.

Artifact-answer risk: a useful artifact must state the exact pass/fail boundary
for pydsge, Dynare, shock-scale semantics, measurement covariance, and recovery
scope. A long list of prior D-run artifacts would not answer the committee
question.

Audit verdict:

```text
D203_PLAN_AUDIT_PASS_FOR_SYNTHETIC_BOUNDARY_DECISION_ONLY
```

## Evidence Contract

Question: Do we have independent synthetic-data validation for both pydsge and
Dynare sufficient for committee submission?

Baseline or comparator:

- D172/D173/D183/D193/D195/D196 pydsge-Dynare same-object synthetic likelihood
  parity and selected-point replays;
- D182 amplitude ladder;
- D192 corrected shock-to-sigma synthetic generation;
- D198 scale-consistent declared-truth repair.

Primary decision criterion:

- committee-ready synthetic validation requires a reviewed full-amplitude or
  accepted-amplitude known-truth protocol, with declared shock-scale semantics,
  measurement covariance contract, pydsge and Dynare replay, and recovery or
  accepted equivalent validation for the selected candidate.

Diagnostics that veto committee-ready promotion:

- full-amplitude and `0.2`-or-larger synthetic paths fail the current simulator
  ladder;
- accepted paths are low-amplitude `0.15` stability paths;
- D198 proves the low-amplitude scale-consistent truth dominates prior recovery
  points, but does not establish full-amplitude posterior recovery;
- no reviewed accepted-amplitude protocol has been adopted.

Diagnostics that are explanatory only:

- pydsge-Dynare likelihood residuals near numerical tolerance;
- Dynare confirmation of selected likelihood signs;
- three finite accepted low-amplitude samples;
- scale-consistent truth beating previous recovery points.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior/MCMC validity;
- no committee readiness;
- no final BGS truth;
- no source YAML/data/model edits.

## Work Order

1. Load D182, D193, D195, D196, and D198 result evidence.
2. Write a decision matrix and committee-readable synthetic-validation boundary
   memo.
3. Patch the master plan and monograph with the boundary.
4. Rebuild the PDF and extract text.

## Close Criteria

Current boundary accepted:

```text
D203_SYNTHETIC_LOW_AMPLITUDE_CODE_BRIDGE_PASS_BUT_COMMITTEE_VALIDATION_OPEN
```

Blocked:

```text
D203_SYNTHETIC_BOUNDARY_DECISION_BLOCKED_WITH_EXACT_NEXT_NODES
```
