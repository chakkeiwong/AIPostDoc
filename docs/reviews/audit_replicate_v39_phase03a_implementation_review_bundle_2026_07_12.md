# Audit-Replicate V39 Phase 03A Implementation Review Bundle

Date: 2026-07-12

Review name: `audit-replicate-v39-phase03a-implementation-r2`

Supervisor/executor: Codex

Reviewer role: fresh internal Codex read-only material reviewer

## Scope And Authority Boundary

Review only the Audit-Replicate Phase 03A implementation, tests, synthetic
fixtures, and result claims named below. Do not edit files, run mutating
commands, launch workers/models/APIs, inspect the concurrent AI Junior PI lane,
or treat review as execution authority.

Claude review is unavailable for this packet because external-disclosure
policy blocked the route before process creation. No content was sent. This
internal review is a lower evidence class and local adversarial tests retain
the evidence burden.

This review may accept or revise Phase 03A local synthetic quarantine
engineering only. It cannot authorize Phase 03B, real workers, real-run
promotion, retrieval, scientific runtime, model/data/YAML edits, publication,
commit/push, product claims, or scientific claims.

## Exact Implementation Binding

Aggregate SHA-256 over complete lexicographically sorted path-bearing
`sha256sum` rows for the three source files, three test files, and three
synthetic fixtures:

```text
b5b1f750609013bc60a60858cb87e2c08328ebf34327ea08671ddb529975d444
```

Named hashes:

```text
470bb2b538844fd9afd4b383877cc84ff9162d3b6ee1f062fe6d4e92cb40ecd3  src/dynaremcp/audit_replicate.py
2980becf5fe0fa57c56dcb22b9292c25f174e6d9f6c03652758bcce8af795345  src/dynaremcp/audit_replicate_quarantine.py
4eae4a19c4f291e4e9c6231d62802c2ffca6a7d13d4e76da42325ca6884970fa  src/dynaremcp/cli.py
cc57fe87ddd638d22386c9588eae797f3c943de033614e1d7db42dabd9b417f8  tests/test_audit_replicate_cli.py
1b39b70b0bf8771a34e9ab841411f50206d2afe133545f60ebf07e89fac6c387  tests/test_audit_replicate_quarantine.py
1c351e7646fba6353ae7c11b0d2bf3aa9714d818e3dc10791866f0b09c218ab8  tests/test_audit_replicate_mission_control.py
cb7dd8f29f337a756679bf0bb1131b0676069c1a0ed89c99b155ed7dfea6f7e1  tests/fixtures/audit_replicate_phase03a/generic_valid_envelope.json
961050cf3b129ea57d143d41bbc6b4c1990cbd64e1dcc863b6f822be2156ff9c  tests/fixtures/audit_replicate_phase03a/bgs_valid_envelope.json
f4993ac5b0967b5c5365f0e7e07ea17a48b46b08e141baa5db901b86b0690291  tests/fixtures/audit_replicate_phase03a/untyped_worker_output.txt
```

Recompute with:

```bash
paths='src/dynaremcp/audit_replicate.py src/dynaremcp/audit_replicate_quarantine.py src/dynaremcp/cli.py tests/test_audit_replicate_cli.py tests/test_audit_replicate_quarantine.py tests/test_audit_replicate_mission_control.py tests/fixtures/audit_replicate_phase03a/generic_valid_envelope.json tests/fixtures/audit_replicate_phase03a/bgs_valid_envelope.json tests/fixtures/audit_replicate_phase03a/untyped_worker_output.txt'
sha256sum $paths | LC_ALL=C sort | sha256sum
```

Supporting immutable/design hashes:

```text
05a99cf7f2661d87127250891f1c4714f34bc8c999e2e318585b72a90e7c995f  docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md
31b3bc27e5972b6d8d7679e956c04aee90fe78eee8c0549a6bc419b332e90083  docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md
be5fd0546cfc4e4566c9820dd469b5f96f8c87044fc203f8e6536115c4e90d02  docs/reviews/audit_replicate_v39_phase03a_lock_unification_codex_fallback_review_2026_07_12.md
```

The current result hash is printed separately when the reviewer starts. If the
nine-file aggregate differs, return `REVISE` without reviewing changed bytes as
this candidate.

## Objective

Determine whether one hostile or structured existing local file can be
quarantined as a retained-head-tamper-evident sibling receipt/proposal history
without any run-tree write attempt or authority effect, and whether crash,
retry, tamper, replay, capacity, and concurrent-writer paths fail closed under
the accepted exact schema.

The exact skeptical question is:

```text
Can any input, filesystem race, incomplete operation, retained-store forgery,
lock interleaving, or caller retry produce a projected proposal or alter a
run authority consumer without one valid finalization over the exact stored
operation and unchanged live run comparator?
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Exact comparator | Accepted Phase 02 binding `f12b7b0d...`, accepted Phase 03A design `05a99cf7...`, and the same run before a sibling quarantine exists. |
| Primary criterion | One exact valid envelope finalizes one receipt and ordered typed proposals; static and dynamic guards record zero attempted run-tree targets; recursive run bytes and all fixed authority probes remain identical. |
| Vetoes | Pre-screen lock/write; symlink or hard-link alias; overwrite-capable bootstrap; unfinalized/forged projection; incomplete-operation bypass; caller-controlled recovery; run/authority drift; bound-writer lock bypass; worker-declared authority; coherent-history rollback overclaim; Phase 3B surface. |
| Explanatory only | Test count, receipt/proposal count, CLI success, payload size, or synthetic fixture title. |
| Not concluded | Worker correctness, trusted provenance, scientific validity, rollback resistance against coherent complete local-history replacement, real-run readiness, Phase 3B readiness, or product readiness. |

## Bounded Source Spans

Inspect these relevant regions rather than reading unrelated repository code:

```bash
sed -n '29,334p' src/dynaremcp/audit_replicate_quarantine.py
sed -n '415,846p' src/dynaremcp/audit_replicate_quarantine.py
sed -n '847,1315p' src/dynaremcp/audit_replicate_quarantine.py
sed -n '1330,1865p' src/dynaremcp/audit_replicate_quarantine.py
sed -n '1850,2180p' src/dynaremcp/audit_replicate_quarantine.py
sed -n '2246,2649p' src/dynaremcp/audit_replicate_quarantine.py
```

Check exact constants/fields, pre-lock one-descriptor screening, frozen run
bindings, two-lock order, descriptor capability, no-replace bootstrap, complete
store validation, closed proposal classification, content-derived IDs,
stored-operation recovery, commit ordering, and zero-row blocked projection.

Shared-lock and bound-writer spans:

```bash
sed -n '430,570p' src/dynaremcp/audit_replicate.py
sed -n '681,930p' src/dynaremcp/audit_replicate.py
sed -n '1960,2345p' src/dynaremcp/audit_replicate.py
sed -n '2940,3015p' src/dynaremcp/audit_replicate.py
sed -n '3160,3225p' src/dynaremcp/audit_replicate.py
sed -n '3820,3905p' src/dynaremcp/audit_replicate.py
sed -n '4800,4895p' src/dynaremcp/audit_replicate.py
```

CLI spans:

```bash
sed -n '1,47p' src/dynaremcp/cli.py
sed -n '888,913p' src/dynaremcp/cli.py
sed -n '1517,1531p' src/dynaremcp/cli.py
```

Confirm there are exactly two Phase 03A commands and no worker launcher,
promotion, definition evolution, scheduler/stop/authorization adoption, or
final-packet surface.

## Bounded Test Spans

```bash
sed -n '69,121p' tests/test_audit_replicate_quarantine.py
sed -n '122,459p' tests/test_audit_replicate_quarantine.py
sed -n '460,535p' tests/test_audit_replicate_quarantine.py
sed -n '575,1003p' tests/test_audit_replicate_quarantine.py
sed -n '1004,1374p' tests/test_audit_replicate_quarantine.py
sed -n '1549,1847p' tests/test_audit_replicate_cli.py
sed -n '2097,2260p' tests/test_audit_replicate_cli.py
```

Skeptically determine whether these prove, rather than assume:

- all disposition, binding, reserved-field, and proposal-class boundaries;
- run-tree and authority-output identity for both accepted profiles;
- interruption and recovery from exact stored state at every commit stage;
- whole-store tamper rejection, payload-to-stored-semantics reclassification,
  and explicit coherent-history rollback nonclaim;
- exact size/count/depth/node/member/array/string/reference/ID boundaries;
- descriptor confinement, path/link/mode/inode checks, and dynamic target trace;
- serialization against every bound writer class;
- absence of execution and promotion surfaces.

## Result Claim Spans

```bash
sed -n '1,125p' docs/AIpostdoc/results/audit_replicate_v39_phase03a_worker_output_quarantine_result_2026_07_11.md
sed -n '126,308p' docs/AIpostdoc/results/audit_replicate_v39_phase03a_worker_output_quarantine_result_2026_07_11.md
sed -n '309,475p' docs/AIpostdoc/results/audit_replicate_v39_phase03a_worker_output_quarantine_result_2026_07_11.md
```

Return `REVISE` if the result overstates the implementation, test coverage,
review state, rollback threat model, or authorization boundary.

## Local Evidence On This Binding

All Python tests deliberately hid GPU devices before import.

```text
quarantine suite: 90 passed
lock-unification proof: 20 passed, 284 deselected
full Audit-Replicate lane: 444 passed
restricted CPU-only repository diagnostic: 1297 passed, 1 skipped,
  4 unrelated AI Junior PI socket tests failed with sandbox EPERM,
  78 subtests passed
trusted exact four-test socket rerun: 4 passed
both mission-control validators: accepted
compileall, JSON parsing, and git diff --check: passed
```

The full suite emitted only two known TensorFlow Probability `distutils`
deprecation warnings.

## Required Skeptical Checks

1. Recompute and state the exact nine-file aggregate.
2. Trace unsafe input from open/fstat/read through the zero-lock/zero-write
   return; include FIFO, symlink, over-cap, invalid encoding, and JSON limits.
3. Red-team bootstrap publication and partial cleanup for replacement,
   aliasing, unexpected-entry deletion, and durability gaps.
4. Red-team `_QuarantineCapability` for path traversal, final-component and
   parent symlinks, hard links, descriptor swaps, mode/owner drift, and raw
   mutation escape.
5. Confirm whole-store validation reparses every retained payload with the
   ingestion parser, reclassifies it against the frozen run, and correlates its
   exact disposition, rejection reasons, receipt semantics, ordered typed
   proposal payloads, predecessor, and finalization with no orphan or competing
   head. Red-team both finalized and incomplete self-consistent forged stored
   interpretations while leaving payload bytes unchanged.
6. Confirm incomplete recovery uses only stored verified bytes, performs at
   most one attempt per invocation, and cannot accept caller retry fields.
7. Confirm post-ledger run and authority probes are recomputed before the
   finalization commit and that projection rechecks the current live binding.
8. Confirm every reachable authority writer shares the exact frontier lock and
   ingestion/projection use the fixed frontier-then-quarantine order.
9. Confirm proposal classes and reserved-field checks make worker prose inert
   with respect to definitions, scheduling, stopping, review, authorization,
   scientific truth, and final packets.
10. Confirm the result distinguishes retained-head tamper evidence from
    coherent complete local-history rewrite or rollback resistance.
11. Separate material blockers from optional hardening. Do not return `AGREE`
    if a plausible authority bypass, corruption acceptance, or unsupported
    result claim remains.

## Required Output

Findings first, ordered by severity, with exact file/line or function
references. State whether the exact aggregate was independently recomputed and
matched. End with exactly one line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
