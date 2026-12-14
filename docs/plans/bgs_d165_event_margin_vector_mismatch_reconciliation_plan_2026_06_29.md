# BGS D165 Event Margin-Vector Mismatch Reconciliation Plan

Date: 2026-06-29

## Objective

Reconcile the D164 margin-vector mismatch without weakening the scientific
evidence contract. D164 independently found the same family-4 binding signs,
the same best `(l,k)` pairs, and zero exact candidates for all 74 D163 events,
but its broader five-family margin-vector equality check failed. D165 tests
whether that failure is a real event-comparator blocker or an overbroad
self-check relative to the D163 event contract.

## Evidence Contract

Question:

Does the D164 five-family margin-vector mismatch affect the event-level claim
that all 74 binding-dominant official-mask events have negative binding
conditions and no exact `(l,k)` candidate?

Baseline:

- D163 exported event-level `q` vectors, best pairs, and best margins.
- D163's explicit next-comparator contract required reproducing the sign of
  `recomputed_best_binding_margin_f4`, not exact equality of every nonbinding
  family margin.
- D164 independently scanned all candidate pairs using NumPy sign logic.

Primary criterion:

D165 may accept the event-level no-exact-candidate statement if and only if:

- all 74 events are read;
- every D164/D163 family-4 binding margin agrees within tolerance;
- every D164/D163 binding sign agrees;
- every D164 independent full candidate scan finds zero exact candidates;
- the mismatched margin families are localized and shown not to create any
  exact candidate under D164's independent scan.

Veto diagnostics:

- Any family-4 binding-margin mismatch above tolerance blocks acceptance.
- Any event with a D164 exact candidate blocks acceptance.
- Any mismatch that changes the exact-candidate decision blocks acceptance.
- Any unexplained broad mismatch must be recorded as a comparator limitation,
  not silently ignored.

Explanatory diagnostics:

- mismatch counts by horizon, rank, mask, date, best pair, and family;
- whether mismatches concentrate in nonbinding or inactive condition families;
- whether D163 array contents are internally consistent with the D163 TSV.

Nonclaims:

- no full-path Dynare/OccBin validation;
- no validation of official counterfactual effect sizes;
- no paper-error accusation;
- no source YAML, data, model, or package edits;
- no unbounded posterior/MCMC;
- no final committee-ready report.

## Skeptical Plan Audit

Wrong-baseline risk:

Relaxing D164 after a failed self-check could hide a real numerical mismatch.
D165 therefore must preserve the failed full-vector equality result, localize
the mismatch, and only accept the narrower event-level claim if the actual
binding and exact-candidate decisions are unchanged.

Proxy-metric risk:

Event-level no-exact-candidate evidence is not a full counterfactual
validation. It cannot validate published effect sizes or replace a full-path
comparator.

Artifact-answer mismatch risk:

A prose-only explanation would not answer the question. D165 must write a
family-level mismatch table, a self-check JSON, and a phase result that states
the exact accepted and blocked claims.

Stop conditions:

- Stop as blocked if family-4 binding margins mismatch.
- Stop as blocked if any exact candidate appears.
- Stop as blocked if mismatch localization cannot be reproduced from D163 and
  D164 artifacts.
- Otherwise close with a narrow event-level verdict and keep the full-path
  comparator as the next scientific gap.

Audit verdict:

```text
D165_PLAN_AUDIT_PASS_FOR_EVENT_MARGIN_MISMATCH_RECONCILIATION
```

## Work Order

1. Create a package-local D165 diagnostic script.
2. Load D163 full-vector arrays, D163 index rows, and D164 comparison rows.
3. Recompute D164 margins from exported `q` vectors and source horizon matrices.
4. Compare D164 against D163 family by family.
5. Localize mismatches and test whether they affect family-4 signs or exact
   candidate counts.
6. Write result JSON, family mismatch TSV, event mismatch TSV, phase result,
   gap ledger, and senior-PI readout.
7. Stage D165 evidence.

## Close Criteria

Accepted narrow event-level close:

```text
D165_EVENT_BINDING_AND_NO_EXACT_CANDIDATE_ACCEPTED_WITH_NONBINDING_VECTOR_MISMATCH_NOTE
```

Blocked close:

```text
D165_EVENT_COMPARATOR_BLOCKED_BY_DECISION_RELEVANT_MARGIN_MISMATCH
```
