# BGS D162 Event-Level Binding-Inequality Payload Plan

Date: 2026-06-29

## Objective

Export a concrete event-level payload for the D161
`event_level_binding_inequality_comparator` node. The payload should let a
future independent comparator evaluate the same lower-bound binding inequality
for the same flagged events, instead of reconstructing context from scattered
ledgers.

## Evidence Contract

Question:

Can we produce an auditable numerical payload for the binding-dominant official
mask events that preserves the event identity, mask semantics, candidate pair,
threshold, binding margin, and available state/shock context?

Baseline:

- D161 classified 74 binding-dominant official events.
- D153 event ledger contains state and shock context for source-default and
  some diagnostic horizons.
- D157 event ledger contains stronger-horizon best-pair and margin information.

Primary criterion:

Produce package-local TSV/JSON artifacts that:

- include all D161 binding-dominant official events;
- include source-code and author-mask provenance;
- include enough margin fields to verify that the family-4 binding condition is
  the dominant failure;
- pass a self-check that exported event counts match D161.

Veto diagnostics:

- Do not claim this payload validates the official masks.
- Do not fabricate missing pre-state vectors. If only summary state/shock
  context is available, label it as such.
- Do not edit source YAML/data/model/package files.
- Do not run posterior/MCMC.

Nonclaims:

- no exact-OBC validation;
- no independent comparator yet;
- no final BGS truth;
- no committee-ready final report.

## Skeptical Plan Audit

Wrong-baseline risk:

The payload could be mistaken for a comparator result. D162 must label itself
as export-only and self-check-only.

Proxy-metric risk:

Matching event counts does not validate the economics. It only proves the
payload faithfully captures the D161 event set.

Artifact-answer mismatch risk:

The payload must be useful to a future comparator. A prose-only note would not
meet the criterion.

Audit verdict:

```text
D162_PLAN_AUDIT_PASS_FOR_EVENT_PAYLOAD_EXPORT_NOT_VALIDATION
```

## Work Order

1. Create D162 package directory.
2. Read D153, D157, and D161 event ledgers.
3. Merge binding-dominant events with available state/shock context.
4. Write payload TSV, manifest JSON, self-check JSON, phase result, and readout.
5. Stage D162 evidence.

## Close Criteria

```text
D162_EVENT_LEVEL_BINDING_PAYLOAD_EXPORTED_SELF_CHECK_PASS
```
