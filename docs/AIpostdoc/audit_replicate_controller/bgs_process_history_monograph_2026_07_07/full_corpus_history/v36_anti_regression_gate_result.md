# V36 Anti-Regression Gate Result

Date: 2026-07-10

Status: `ACCEPTED_AS_FAILURE_CASE_EXECUTABLE_DESIGN_DELTA_WITH_LIMITS`

## Gate Question

Does V36 avoid the known V35 failure risk: a design/remedy chapter that names
good controller ideas without proving that the same BGS false-progress patterns
can be rejected by a local executable surface?

## Verdict

Accepted with limits. V36 adds a reader-facing chapter,
`Failure Cases As Executable Validator Tests`, and implements the local
`audit-replicate objective-delta` CLI surface with regression tests. It also
adds a V35-style invalid-stop regression test against the existing
`audit-replicate stop-check` surface.

## Required Anchors Found

- `The V36 repair rule`
- `Failure Cases As Executable Validator Tests`
- `report_objective_deltas.jsonl`
- `delta_metadata_only_v31_style`
- `design_slogan_without_mechanism`
- `delta_v36_failure_case_validator_contract`
- `What V36 proves and does not prove`

## Failure-Mode Coverage

- FM01 early stop: covered by the V35-style body-repair frontier stop test.
- FM03 PDF/artifact-as-progress: covered by metadata-only and sidecar-only
  objective-delta rejection.
- FM05 design slogan without mechanism: covered by slogan-only objective-delta
  rejection.
- FM04 governance text not binding: narrowed because objective delta is now a
  local CLI validator surface, not prose only.

## Veto Checks

- PDF build passed.
- Rendered text extract contains V36 anchors.
- Focused CLI tests passed: `39 passed`.
- Nonclaims are preserved in V36 boundary language.

No veto fired.

## Limits

V36 does not implement the full frontier-node scheduler. The existing
stop-check still receives frontier state as explicit command arguments rather
than reading a first-class `frontier_node_ledger.jsonl`. Objective-delta
validation rejects common false-progress modes but does not certify prose
quality or reader comprehension.
