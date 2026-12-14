# Audit-Replicate V39 Phase 03A Implementation Codex Fallback Review

Date: 2026-07-12

Reviewer class: fresh internal Codex read-only material reviewer

Authority: advisory Phase 03A local synthetic implementation review only. It
cannot authorize Phase 03B, real workers, model/API calls, retrieval,
scientific runtime, model/data/YAML edits, publication, commit/push, product
claims, or scientific claims.

Claude review was unavailable because external-disclosure policy blocked the
route before process creation. No repository content was sent. Internal review
is a lower evidence class; local adversarial tests retain the evidence burden.

## Round R1

Review target:

```text
5690634555b9e71de07050f16c3816c37aed1fefbceff0594bfc9e887eda346e
```

The reviewer independently recomputed and matched the exact nine-file target.

### Finding

1. `HIGH` - Retained-store validation did not prove payload-to-operation
   semantic correlation. `_validate_operation` verified payload bytes/hash and
   self-consistent receipt/proposal IDs but never reparsed the retained payload,
   reclassified it against the frozen run, or reran typed/reserved-field
   validation. A forged store could leave the payload unchanged, add a reserved
   field such as `authorization_status` to a stored proposal, recompute the
   proposal/receipt/operation/ledger/finalization hashes, and potentially pass
   projection. The incomplete equivalent could be finalized by recovery. This
   is distinct from the documented coherent complete-history rollback nonclaim
   because the retained payload stays unchanged while its stored interpretation
   changes.

Required repair: reparse retained payload bytes with the ingestion parser,
reclassify them against the frozen run, require exact derived
disposition/rejection/receipt/proposal semantics, rerun typed and reserved-field
checks through classification, and add finalized and incomplete
self-consistent-forgery attacks requiring zero projection and no recovery
finalization.

```text
VERDICT: REVISE
```

## R1 Repair Disposition

The same Phase 03A implementation was repaired without changing the accepted
plan. The repair:

- extracted one shared strict payload-byte parser used by both ingestion and
  retained-operation validation;
- reclassifies every retained payload against the frozen run binding;
- requires exact equality for stored worker-output ID, disposition, rejection
  reasons, producer claim, receipt semantics, proposal count, proposal class,
  and proposal payload;
- thereby reruns typed proposal and reserved-authority-field checks through the
  existing classifier;
- adds one finalized self-consistent forged-proposal attack with unchanged
  payload and one incomplete forged-operation recovery attack;
- requires blocked projection with zero receipts, proposals, and finalized IDs,
  and requires that recovery create no finalization.

R2 target:

```text
b5b1f750609013bc60a60858cb87e2c08328ebf34327ea08671ddb529975d444
```

R2 status: `PENDING_READ_ONLY_REVIEW`.

## Round R2

The reviewer independently recomputed and matched exact nine-file aggregate
`b5b1f750609013bc60a60858cb87e2c08328ebf34327ea08671ddb529975d444`.

No material findings remained. The reviewer confirmed:

- retained payloads use the ingestion parser and are reclassified against the
  frozen run before projection or recovery;
- derived disposition, rejection reasons, receipt semantics, proposal count,
  proposal class, and exact proposal payload must match stored rows;
- finalized and incomplete self-consistent forged interpretations of unchanged
  payload bytes are both rejected with zero projection;
- incomplete forged recovery creates no finalization;
- the future Phase 3B stop requires a blocked frontier, exact blocked reason,
  `execution_authorized=false`, and new explicit human authorization;
- adversarial tests reject inferred Phase 3B authority, missing acceptance
  history, candidate drift, plan drift, and evidence reordering.

This verdict accepts Phase 3A local synthetic quarantine engineering only and
does not authorize Phase 3B.

```text
VERDICT: AGREE
```
