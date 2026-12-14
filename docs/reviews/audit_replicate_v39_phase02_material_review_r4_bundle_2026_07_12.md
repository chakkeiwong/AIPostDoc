# Audit-Replicate V39 Phase 02 Material Review R4 Bundle

Date: 2026-07-12

Review name: `audit-replicate-v39-phase02-material-r4`

Supervisor/executor: Codex

Reviewer: fresh internal Codex read-only fallback reviewer

## Review Boundary

Review only the bound Audit-Replicate source, tests, plan, CLI, and frozen V38
fixture regions named below. Do not edit files, run mutating commands, launch
agents, inspect the concurrent AI Junior PI implementation, or infer authority
from review agreement.

Claude review was blocked by external-disclosure policy before process
creation. No probe ran and no repository content was sent. This fallback is a
lower evidence class; local tests retain the evidence burden.

This review can return `AGREE` or `REVISE` on Phase 02 implementation
correctness. It cannot promote or close Phase 02 while the trusted full
repository suite is red in the concurrent lane. It cannot authorize Phase 03A,
workers, retrieval, runtime, model/data/YAML changes, publication, commit/push,
product claims, or scientific claims.

## Exact Candidate Binding

Aggregate SHA-256 over complete lexicographically sorted path-bearing
`sha256sum` rows for the five named files plus all 47 regular files under the
frozen V38 fixture:

```text
7ea9393ade9c50e71cb54da62d931583ff99976b293beafa15db255998874aee
```

Named file hashes:

```text
a4c044a0a68384ae9a9fddedd7df4d1756c4c69ea099eeeb4773b6c4ccaee757  src/dynaremcp/audit_replicate.py
cf1364987d85cb34a465e3674a0cc7926b032f0e06fe242c38f8bbcbd19af024  src/dynaremcp/audit_replicate_profiles.py
613fd3ab64a5648a2aedf8e8213c466ee8d57169df60c9f0d13930c8efc55643  src/dynaremcp/cli.py
158b9b13b4c66e88551c5f6913066392ea7a5209aa892cbf395deae07af08124  tests/test_audit_replicate_cli.py
9446d4d9aadba6be68d8c0574a9eb3b3e6ea4746e61fe1eea2f435410b3d3859  docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
```

Frozen fixture aggregate:

```text
1ac097399257f57ebb005fa0cede2bb1344f646b2e403ebdc72fe5eb321cce40  tests/fixtures/audit_replicate_v38_golden (47 files)
```

Recompute the aggregate first. If it differs, return `REVISE` without
reviewing a changed candidate.

## Objective

Determine whether the replacement closes the prior run-authored authority
bypass without weakening target-neutral isolation, exact legacy V38
compatibility, evidence-neutral migration, or the Phase 3A hard stop.

The intended authority rule is deliberately conservative:

```text
authorization_records.jsonl == [exact canonical built-in safe-local row]
-> built-in safe-local scope may be used

any mutation, relabel, omission, malformed row, or appended row
-> validation fails and authority lookup returns no authorization
```

Phase 02 has no trusted out-of-band human grant channel. Writable run-local
JSON is evidence only and cannot create external authority. A future human
grant mechanism needs its own reviewed invocation or receipt boundary.

## Bounded Source Regions

Use these frozen line spans and named functions. Do not substitute inherited
R3 line windows.

### Profiles, Generic Isolation, And Legacy Resolution

```bash
sed -n '12,130p' src/dynaremcp/audit_replicate_profiles.py
sed -n '240,385p' src/dynaremcp/audit_replicate_profiles.py
sed -n '390,570p' src/dynaremcp/audit_replicate_profiles.py
sed -n '590,930p' src/dynaremcp/audit_replicate_profiles.py
```

Required targets include:

- `GENERIC_REQUIRED_*`, `GENERIC_FORBIDDEN_FILES`, and Phase-3 token guards;
- both immutable profile records and `resolve_run_profile()`;
- recursive schema/semantic projections and the exact built-in-row digest;
- `legacy_bgs_tree_shape_errors()` and `_validate_legacy_bgs_shape()`.

### Generic Factories And Validation

```bash
sed -n '90,115p' src/dynaremcp/audit_replicate.py
sed -n '590,1065p' src/dynaremcp/audit_replicate.py
sed -n '1130,1490p' src/dynaremcp/audit_replicate.py
```

Confirm generic initialization constructs target-neutral state, keeps
scientific ledgers empty, rejects BGS signatures and Phase-3 schemas, and does
not infer profiles from run-authored definitions.

### Migration And Mutable Prefixes

```bash
sed -n '3650,4025p' src/dynaremcp/audit_replicate.py
sed -n '7320,7575p' src/dynaremcp/audit_replicate.py
```

Confirm migration binds exact historical stop/progress/heartbeat prefixes,
does not invent closure evidence, and leaves post-migration mutable ledgers
governed by prefix commitments rather than frozen to all future bytes.

### Authorization Factory, Lookup, And Validator

```bash
sed -n '9745,9920p' src/dynaremcp/audit_replicate.py
sed -n '14025,14135p' src/dynaremcp/audit_replicate.py
sed -n '1p' tests/fixtures/audit_replicate_v38_golden/run/authorization_records.jsonl
```

Compare `_authorization_record_rows()` directly with the frozen fixture row
and `LEGACY_BGS_V38_BUILTIN_AUTHORIZATION_SHA256`. Trace both
`_active_authorization_for_action()` and `_validate_authorization_records()`.
Do not accept self-declared provenance as authority.

## Bounded Test Regions

```bash
sed -n '1260,1540p' tests/test_audit_replicate_cli.py
sed -n '2025,2300p' tests/test_audit_replicate_cli.py
sed -n '2350,2725p' tests/test_audit_replicate_cli.py
sed -n '3690,3845p' tests/test_audit_replicate_cli.py
```

Named coverage to verify:

- generic empty-ledger and BGS-signature isolation;
- generic rejection of BGS writers, definition changes, migration, worker
  receipts, proposals, promotion records, and final packets;
- same-shape legacy semantic permutations;
- legacy built-in scope/type/status rejection before migration lock;
- explicit-profile built-in mutation and relabel rejection;
- appended typed and untyped run-authored grant rejection;
- authority lookup returns no grant and `protected-actions` cannot erase a
  forged row by rewriting it;
- exact V38 migration is evidence-neutral and idempotent;
- historical prefix tampering fails closed.

Also inspect:

```bash
sed -n '1,120p' tests/fixtures/audit_replicate_v38_golden/fixture_manifest.json
sed -n '1,220p' tests/fixtures/audit_replicate_v38_golden/README.md
```

## Prior Review Trail

- R1: six material generic-isolation, legacy-exactness, writer-authority,
  scheduler-authentication, identity, and rejected-lock findings; repaired.
- R2: same-shaped semantic permutations survived structural hashes; repaired
  with ordered semantic commitments.
- Withdrawn R3 `64678c64...`: supervisor found `authorized_scope` omission
  before verdict.
- R3 `fd0153dc...`: reviewer found built-in discriminator relabel bypass and
  legacy type/status pre-lock omission; repaired.
- Replacement `946fee3a...`: reviewer recomputed exactly and returned
  `REVISE` because a run-authored row claiming human provenance granted
  `bounded_public_retrieval`. The review also found drifted bounded ranges.

R4 rejects all appended authorization rows and refreshes every named review
surface after freezing the candidate.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Does Phase 02 provide target-neutral static profiles and exact read-only V38 compatibility without allowing writable run data to manufacture authority? |
| Baseline | Reviewed Phase 01 authority behavior plus the exact 47-file V38 fixture. |
| Primary criterion | Generic state is target-neutral; exact V38 resolution/migration works; any semantic mutation or noncanonical authorization set fails before authority or unsafe writes. |
| Vetoes | Run-authored protected grant accepted; legacy mutation reaches migration lock; valid fixture rejected; generic BGS/Phase-3 leakage; migration invents evidence or freezes future mutable ledgers; Phase 3A authority appears. |
| Explanatory only | Test counts, source size, runtime, and the concurrent-lane repository failure count. |
| Not concluded | Arbitrary-paper support, worker safety, scientific validity, replication success, product readiness, Phase 02 promotion, or Phase 03A authorization. |
| Preservation | Exact bound source/tests/fixture/plan plus review and blocked-gate records. |

## Local Evidence

All Python tests used `CUDA_VISIBLE_DEVICES=-1` before import.

```text
run-authored authority and built-in mutation checks: 14 passed, 269 deselected
focused profile/generic/migration/legacy/authorization suite: 115 passed, 168 deselected
full Audit-Replicate suite: 283 passed
combined AI Junior PI CLI + Audit-Replicate suite: 383 passed
mission-control tests: 31 passed
Python compilation: passed
both mission-control validators: accepted, zero errors
git diff --check: passed
```

The trusted full repository suite is currently red only in the concurrent AI
Junior PI lane: `20 failed, 1107 passed, 78 subtests passed`. A focused trusted
rerun reported `17 failed, 233 passed`, all retained failures arising from a
stale generated Phase 4 G1 manifest identity. No Audit-Replicate test failed.
This is a promotion veto, not evidence against or for the R4 implementation.
Do not waive it and do not inspect or repair that lane in this review.

## Required Skeptical Checks

1. Recompute the exact R4 binding and state whether it matches.
2. Trace protected-action checking with a forged appended row. Validation and
   lookup must independently fail closed, and no writer may erase the row.
3. Confirm the untouched canonical row still supports safe-local lifecycle
   behavior while never authorizing a protected action.
4. Confirm canonical factory, fixture row, and exact legacy digest agree.
5. Confirm legacy type/status/scope mutations fail before sibling-lock
   creation and leave the complete run tree unchanged.
6. Confirm generic profile files and content cannot carry BGS evidence or any
   Phase-3 receipt/proposal/promotion/final-packet schema.
7. Confirm successful migration is evidence-neutral and idempotent, with
   historical prefixes bound and future valid V39 rows remaining appendable.
8. Look for another path where run-local claims, types, provenance strings,
   scopes, or IDs become authority.
9. Keep the repository-suite promotion blocker separate from implementation
   findings. `AGREE` may mean implementation-correct-pending-external-gate;
   it cannot mean Phase 02 closed.
10. Return `REVISE` for any material authority bypass, false exactness claim,
    omitted review surface, or unexamined silent default.

## Required Output

Return concise findings ordered by severity with exact function or file/line
references. State whether `7ea9393a...` was recomputed and reviewed. State
separately whether implementation correctness agrees and whether promotion is
blocked by the repository gate. End with exactly one line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
