# BGS D163 Binding Event Full-Vector Export Plan

Date: 2026-06-29

## Objective

Regenerate the D162 binding-dominant official-mask events from the B16 pydsge
wrapper and export full pre-state, masked-shock, and `q` vectors for each
payload event. This is the comparator-grade input needed before an independent
event-level binding-inequality comparator can be trusted.

## Evidence Contract

Question:

Can we reproduce the 74 D162 binding events from the live B16 wrapper and store
the full vectors needed to evaluate the pydsge family-4 binding inequality?

Baseline:

- D162 exported 74 binding-dominant event IDs with mask/date/horizon/candidate
  metadata.
- D162 has only summary state/shock context for 42 events and no full `q`
  vectors.
- D157/D153 runners show how to load B16, apply official masks, and compute
  margins.

Primary criterion:

Produce package-local compressed arrays and metadata such that:

- all 74 D162 payload IDs are matched;
- exported `q` vectors reproduce the D162/D157 family-4 binding margins within
  numerical tolerance;
- all exported binding margins remain negative;
- no source YAML/data/model/package files are edited.

Veto diagnostics:

- If any D162 event cannot be regenerated, report it explicitly and do not
  claim comparator readiness.
- If recomputed margins do not match D162/D157, stop at a blocked diagnostic.
- Do not run posterior/MCMC.
- Do not claim exact-OBC validation.

Nonclaims:

- no independent comparator result yet;
- no exact-OBC validation;
- no paper-error accusation;
- no final committee-ready report.

## Skeptical Plan Audit

Wrong-baseline risk:

Using D153 source-default logic alone would miss stronger-horizon events. D163
must replay the exact `(rank, mask, horizon, date)` event keys from D162.

Proxy-metric risk:

Exporting vectors is not validation. It only prepares a real comparator.

Artifact-answer mismatch risk:

A TSV with summary context is insufficient. D163 must write compressed numerical
arrays and an index.

Audit verdict:

```text
D163_PLAN_AUDIT_PASS_FOR_FULL_VECTOR_EXPORT_NOT_VALIDATION
```

## Work Order

1. Create D163 package directory.
2. Load D162 payload, D149 setup, and D153 helper functions.
3. Regenerate each official mask/horizon/draw path needed by D162.
4. Export pre-state, masked shock, `q`, candidate metadata, and recomputed
   family margins.
5. Self-check against D162 event count and binding margins.
6. Write phase result/readout/gap ledger and stage evidence.

## Close Criteria

```text
D163_BINDING_EVENT_FULL_VECTOR_EXPORT_SELF_CHECK_PASS
```
