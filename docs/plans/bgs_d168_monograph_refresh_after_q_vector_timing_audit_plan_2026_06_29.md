# BGS D168 Monograph Refresh After Q-Vector Timing Audit Plan

Date: 2026-06-29

## Objective

Refresh the D166 monograph into a D168 reading copy that incorporates the D167
q-vector timing audit. The report should state that the event-level comparator
uses the same state-and-shock vector that pydsge passes to the lower-bound
selector, while preserving the full-path nonclaim.

## Evidence Contract

Question:

Can the current reading copy explain why the D164--D165 event-level OBC
comparator is not based on a shifted or ad hoc event vector?

Baseline:

- D166 PDF already integrates D160--D165 event-level OBC evidence.
- D167 passes: all 74 q reconstructions match, all 74 runtime `(l,k,flag)`
  tuples replay, and all family-4 binding margins match.

Primary criterion:

D168 passes if:

- it creates a new D168 TeX/PDF snapshot;
- the exact-OBC section adds a short source-timing paragraph with the D167
  result;
- the numerical evidence section adds the same claim boundary in summary form;
- the PDF compiles and extracted text contains the D167 timing claim.

Veto diagnostics:

- Any upgrade to full-path validation blocks the refresh.
- Any missing PDF or missing rendered text evidence blocks the refresh.
- Any metadata-only delta blocks progress.

Nonclaims:

- no full-path Dynare/OccBin validation;
- no official effect-size validation;
- no paper-error accusation;
- no final committee-ready report.

## Skeptical Plan Audit

The plan is narrowly scoped: integrate a passed timing-source audit into the
reader-facing report. It does not claim final code/doc gates. The artifact
must be a compiled PDF with body text delta.

Audit verdict:

```text
D168_PLAN_AUDIT_PASS_FOR_READER_FACING_TIMING_AUDIT_REFRESH
```

## Work Order

1. Copy D166 TeX into a D168 snapshot.
2. Patch exact-OBC and numerical-evidence sections with D167 timing result.
3. Compile PDF.
4. Extract text and verify key phrases.
5. Write phase result/readout/gap ledger.
6. Stage D167/D168 evidence.

## Close Criteria

```text
D168_MONOGRAPH_REFRESH_COMPILED_WITH_Q_VECTOR_TIMING_AUDIT
```
