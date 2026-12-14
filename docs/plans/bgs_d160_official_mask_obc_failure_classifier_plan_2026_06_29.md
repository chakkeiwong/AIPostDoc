# BGS D160 Official-Mask OBC Failure Classifier Plan

Date: 2026-06-29

## Objective

Classify the D157 exact-OBC validation failures for the official cumulative
policy masks into economically interpretable failure families. The point is to
decide what the next comparator or repair attempt must address, not to run a
blind larger-horizon search.

## Baseline Evidence

- D153 localized pydsge OBC flag-1 events for the official masks.
- D155 showed forced nearby regime paths are finite but materially different.
- D157 showed that the strongest tested horizon `(l,k)=(6,64)` still left
  sixteen official masked rows flagged, with no accepted BGS Dynare/OccBin
  comparator.
- D159 integrated this evidence into the human-readable monograph.

## Evidence Contract

Question:

Which lower-bound inequality families dominate the remaining official-mask
exact-OBC failures?

Baseline:

Use the D157 event ledger and horizon summary. Do not rerun the BGS model unless
the existing ledgers are missing or internally inconsistent.

Primary criterion:

Produce a package-local D160 classifier report that answers:

- how many flagged events remain by mask, draw, horizon, date, and dominant
  violation family;
- whether the failures are mainly binding-condition, relaxation, exit-condition,
  or entry-condition failures;
- whether stronger horizons monotonically improve or worsen the failure surface;
- what exact comparator or repair node follows from the observed failure
  families.

Veto diagnostics:

- Do not treat count reduction as validation when material path deltas remain.
- Do not treat baseline-mask flags as official counterfactual flags.
- Do not make a paper-error accusation.
- Do not claim exact structural OBC validation unless D157-style exact pass
  conditions are met.

Nonclaims:

- no source YAML/data/model/package edits;
- no unbounded MCMC;
- no posterior convergence claim;
- no final committee-ready report;
- no exact-OBC validation unless a future comparator passes.

## Skeptical Plan Audit

Wrong-baseline risk:

Running a still larger horizon could create the appearance of progress while
ignoring why the inequalities fail. Classification comes first.

Proxy-metric risk:

Fewer flags at a stronger horizon is not enough if the resulting paths differ
materially from the source-default path. D160 must preserve the D157 path-delta
nonclaim.

Artifact-answer mismatch risk:

A table of events alone would not answer the scientific question. The report
must translate the failure families into the next source-backed comparator or
repair node.

Audit verdict:

```text
D160_PLAN_AUDIT_PASS_FOR_FAILURE_CLASSIFICATION_NOT_VALIDATION
```

## Work Order

1. Create a package-local D160 directory.
2. Read D157 summary, event, and path-delta ledgers.
3. Aggregate flagged official-mask events by horizon, mask, draw, date, and
   dominant violation family.
4. Compare source-default and strongest-horizon behavior without treating
   stronger-horizon output as validated.
5. Write a classifier result, senior-PI readout, and gap-ledger update.
6. Stage D160 evidence.

## Close Criteria

```text
D160_OFFICIAL_MASK_OBC_FAILURE_CLASSIFIED_NEXT_COMPARATOR_NODE_DECLARED
```
