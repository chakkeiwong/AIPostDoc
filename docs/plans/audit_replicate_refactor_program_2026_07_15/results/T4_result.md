# T4 Adapter Contracts Result

Date: 2026-07-15  
Status: `PASS`

## Skeptical Preflight And Repair

The initial `StageResult` type allowed an adapter to provide a
`ScientificOutcome`. That contradicted the phase contract because an evidence
producer could thereby inject a scientific decision. The field was removed.
Deserialization now rejects `outcome`, `claim_authority`, and
`promotion_decision` fields. The controller's frozen `EvidenceContract`, not an
adapter result, binds the allowed completion outcome.

The adapter surface now includes strict typed serialization, explicit
`replay_safe` semantics, a deterministic reviewed-evidence adapter, and
source-hashed artifact receipts. Paper equations and paths remain outside the
generic core.

## Checks

Two deterministic fake adapters completed consecutive stages through the same
protocol. Authority-field rejection, artifact provenance, request round-trip,
and architecture tests passed as part of the combined T4/T5 run:

```text
17 passed in 0.53s
```

## Decision

T4 passes as an engineering adapter contract. It establishes neither
scientific validity nor promotion authority. T5 may proceed.
