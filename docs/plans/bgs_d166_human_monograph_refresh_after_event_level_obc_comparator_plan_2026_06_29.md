# BGS D166 Human Monograph Refresh After Event-Level OBC Comparator Plan

Date: 2026-06-29

## Objective

Create a new human-readable monograph snapshot that integrates the D160--D165
event-level OBC evidence into the committee-facing narrative. The reader should
not need to open the diagnostic packages to understand the current exact-OBC
boundary.

## Evidence Contract

Question:

Does the current monograph clearly explain the latest official-mask OBC
evidence, including the event-level binding inequality classifier and the
inactive diagnostic-margin reconciliation?

Baseline:

- D159 monograph already compiled to a 201-page PDF and stated the broad
  author-output replay versus exact-OBC validation boundary.
- D160 classified 145 official-mask OBC flag events and found 74
  binding-dominant events.
- D163 exported full event vectors for the 74 binding events.
- D164 independently found zero exact candidates for all 74 events but failed
  a stricter full five-family diagnostic-margin equality check.
- D165 reconciled the mismatch as inactive family-1 diagnostic entries at
  `l=0`, where pydsge's selector does not check family 1.

Primary criterion:

D166 passes if:

- it creates a new D166 monograph TeX/PDF snapshot rather than overwriting the
  D159 evidence;
- the reader-facing exact-OBC section explains the event-level test in plain
  English and equations;
- it preserves the nonclaim boundary: author-output replay is not exact
  structural OBC validation;
- it explains the inactive margin-vector mismatch without overclaiming;
- the PDF compiles and extracted text contains the new key claims.

Veto diagnostics:

- Any statement that the published paper is wrong blocks the refresh.
- Any statement that official mask effect sizes are exact structural OBC
  validated blocks the refresh.
- Any governance-only artifact with no body delta blocks progress.
- Any uncompiled PDF blocks the reader-facing snapshot.

Nonclaims:

- no final committee-ready submission;
- no full-path Dynare/OccBin counterfactual validation;
- no validation of official cumulative-mask effect sizes;
- no paper-error accusation;
- no source YAML/data/model/package edits;
- no unbounded posterior/MCMC.

## Skeptical Plan Audit

Wrong-baseline risk:

The latest evidence is event-level. It strengthens the exact-OBC blocker but
does not replace a full-path counterfactual comparator. The TeX must not
upgrade the claim to full validation or refutation.

Proxy-metric risk:

Counting flagged events is explanatory evidence, not a final scientific
verdict. The report must connect the counts to the lower-bound inequalities
and the selector guards.

Artifact-answer mismatch risk:

Adding a plan or readout alone would not help the committee reader. The body of
the monograph must change, the PDF must compile, and the text extraction must
show the new material.

Audit verdict:

```text
D166_PLAN_AUDIT_PASS_FOR_READER_FACING_EVENT_LEVEL_OBC_REFRESH
```

## Work Order

1. Create a D166 thesis snapshot directory by copying the D159 TeX as the base.
2. Patch the exact-OBC and numerical-evidence sections with the D160--D165
   findings in human-readable form.
3. Compile the new PDF.
4. Extract text and run targeted checks for key claims.
5. Write D166 phase result, gap ledger, and senior-PI readout.
6. Stage D164/D165/D166 evidence.

## Close Criteria

```text
D166_HUMAN_MONOGRAPH_REFRESH_COMPILED_WITH_EVENT_LEVEL_OBC_EVIDENCE
```
