# BGS D164 Independent Event Binding-Sign Comparator Plan

Date: 2026-06-29

## Objective

Run an independent NumPy event-level comparator on the D163 full-vector payload.
The comparator should recompute all OBC inequality margins and exact-candidate
counts without calling pydsge's regime selector.

## Evidence Contract

Question:

Do the D163 full-vector events independently reproduce the pydsge conclusion
that the D162 binding-dominant official-mask events have negative family-4
binding margins and no exact `(l,k)` candidate?

Baseline:

- D163 exported 74 full-vector events with `q`, pre-state, masked shock,
  candidate pairs, and margins.
- pydsge accepts a candidate only if the five inequality-family sign tests
  pass.

Primary criterion:

D164 passes if:

- all 74 D163 events are read;
- independent NumPy margins match D163 best margins within tolerance;
- every D163 best-pair family-4 binding margin remains negative;
- an independent scan over all candidate `(l,k)` pairs finds zero exact
  candidates for every exported event.

Veto diagnostics:

- Any margin mismatch blocks comparator confidence.
- Any event with an exact candidate blocks the "no exact candidate" statement.
- This does not validate counterfactual effect sizes or the paper.
- No source model/package/data edits.
- No posterior/MCMC.

Nonclaims:

- no exact-OBC counterfactual validation;
- no full Dynare/OccBin comparator yet;
- no final committee-ready report;
- no paper-error accusation.

## Skeptical Plan Audit

Wrong-baseline risk:

Using the pydsge selector would make the comparator circular. D164 must only use
the exported matrices/vectors and NumPy inequality logic.

Proxy-metric risk:

Event-level agreement is not full-path validation. It only proves the
event-level blocker is well-posed.

Artifact-answer mismatch risk:

The output must include exact-candidate counts and sign checks, not only a
summary sentence.

Audit verdict:

```text
D164_PLAN_AUDIT_PASS_FOR_INDEPENDENT_EVENT_SIGN_COMPARATOR
```

## Work Order

1. Create D164 package directory.
2. Load D163 index and arrays.
3. For each event, independently recompute margins for the D163 best pair.
4. Independently scan all `(l,k)` candidates at that event horizon.
5. Write event comparison TSV, self-check JSON, result/readout/gap ledger.
6. Stage D164 evidence.

## Close Criteria

```text
D164_INDEPENDENT_EVENT_BINDING_SIGN_COMPARATOR_PASS_NO_EXACT_CANDIDATES
```
