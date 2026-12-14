# Audit-Replicate V39 Phase 02 Material Review R3 Bundle

Date: 2026-07-12

Review name: `audit-replicate-v39-phase02-material-r3`

Supervisor/executor: Codex

Reviewer: fresh internal Codex read-only fallback reviewer

Claude review boundary: the approved Claude review was blocked by the external-
disclosure policy before process creation. No probe ran and no repository
content was sent. The fresh Codex fallback is a lower evidence class; local
tests retain the evidence burden.

## Role And Scope Boundary

Review only the bounded Audit-Replicate artifacts and source/test regions named
below. Do not edit files, run mutating commands, launch agents, inspect the
whole repository, or inspect the concurrent AI Junior PI lane.

This review can accept or revise V39 Phase 02 local target-neutral controller
engineering. It cannot authorize Phase 03A, worker ingestion or execution,
retrieval, scientific runtimes, model/data/YAML authoring, publication,
commit/push, product claims, or scientific claims. Phase 03A remains a hard
stop pending a separate human authorization even if this review agrees.

## Objective

Decide whether the exact fresh R3 candidate closes the R2 compatibility
defect and the supervisor's subsequent built-in-authority escalation finding.
Same-shaped legacy V38 rows could previously be permuted because structural
schema hashes erased scalar semantic identities. During pre-close review, the
supervisor then found that the built-in `safe_local_control_actions`
authorization scope could substitute a protected action while remaining
syntactically valid.

The repaired contract retains recursive shape commitments and adds an
orthogonal recursive semantic-order commitment over stable `*_id`/`*_ids`
fields, the ordered `authorized_scope`, and scheduler/endpoint decisions. It
deliberately excludes the run-directory-derived `run_id`, absolute paths,
content hashes, sizes, and prose so exact compatible V38 runs are not tied to
one temporary directory. A dedicated exact commitment binds the complete
canonical first built-in authorization row before any legacy migration lock.
The live BGS authorization validator independently requires that same exact
row. Because this phase has no trusted out-of-band grant channel, every later
run-authored authorization row is invalid and non-authoritative. External
human authorization cannot be represented by writable run-local JSON.

The residual question is:

```text
Can a legacy V38 run change ordered identity, built-in authorization scope, or
endpoint/scheduler meaning and still resolve/migrate as the reviewed frozen
profile? Can an explicit current-profile BGS run smuggle a protected action
into built-in local authority? Can the new guards reject a valid exact V38
source or mutate state before rejection?
```

## Exact Review Binding

Aggregate SHA-256 over sorted path-bearing `sha256sum` rows for the five named
files plus all 47 regular files under the frozen V38 fixture:

```text
PENDING_REPLACEMENT_BINDING
```

Named file hashes:

```text
PENDING_REPLACEMENT_NAMED_FILE_HASHES
```

Frozen fixture aggregate:

```text
1ac097399257f57ebb005fa0cede2bb1344f646b2e403ebdc72fe5eb321cce40  tests/fixtures/audit_replicate_v38_golden (47 files)
```

Do not review a changed binding as if it were this R3 target.

## Bounded Artifacts To Inspect

Use narrow reads only. Do not read either source or test file in full.

1. Static profile contracts and both frozen commitments:

```bash
sed -n '275,345p' src/dynaremcp/audit_replicate_profiles.py
```

2. Profile resolution, recursive projections, exact tree validation, and
legacy resolution:

```bash
sed -n '590,845p' src/dynaremcp/audit_replicate_profiles.py
```

Pay particular attention to:

- `LEGACY_BGS_V38_SCHEMA_SHAPE_SHA256`;
- `LEGACY_BGS_V38_SEMANTIC_ORDER_SHA256`;
- `_json_semantic_order_projection`;
- `legacy_bgs_tree_shape_errors`;
- `_validate_legacy_bgs_shape`;
- `resolve_run_profile`.

3. Initialization, profile dispatch, validation dispatch, and migration
pre-lock resolution:

```bash
sed -n '560,1125p' src/dynaremcp/audit_replicate.py
sed -n '3635,3815p' src/dynaremcp/audit_replicate.py
sed -n '6135,6210p' src/dynaremcp/audit_replicate.py
sed -n '9875,9920p' src/dynaremcp/audit_replicate.py
sed -n '14035,14120p' src/dynaremcp/audit_replicate.py
```

4. Exact compatibility and same-shape adversarial tests:

```bash
sed -n '1490,1545p' tests/test_audit_replicate_cli.py
sed -n '2245,2695p' tests/test_audit_replicate_cli.py
sed -n '3375,3485p' tests/test_audit_replicate_cli.py
```

5. Frozen V38 provenance, without broad fixture inspection:

```bash
sed -n '1,220p' tests/fixtures/audit_replicate_v38_golden/README.md
sed -n '1,120p' tests/fixtures/audit_replicate_v38_golden/fixture_manifest.json
sed -n '1,3p' tests/fixtures/audit_replicate_v38_golden/run/source_witnesses.jsonl
sed -n '1,45p' tests/fixtures/audit_replicate_v38_golden/run/protected_actions.json
sed -n '1,3p' tests/fixtures/audit_replicate_v38_golden/run/scheduler_progress_ledger.jsonl
sed -n '1,3p' tests/fixtures/audit_replicate_v38_golden/run/scheduler_heartbeat.jsonl
sed -n '1,2p' tests/fixtures/audit_replicate_v38_golden/run/stop_checks.jsonl
```

6. Phase 02 contract, evidence boundary, repair ledger, and Phase 03A stop:

```bash
sed -n '1,220p' docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
sed -n '220,430p' docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
```

## Prior Review Trail

R1 returned `REVISE` on six material findings, all repaired before R2:

1. generic close evidence could smuggle claims through unchecked extra fields;
2. legacy compatibility accepted non-exact tree/schema additions;
3. legacy BGS content writers remained mutable;
4. scheduler wrote heartbeat/progress state before authenticating a pending
   close bundle;
5. BGS-derived generic identity was rejected only after run creation;
6. stripped generic profile markers could cause rejected migration to create a
   sibling lock.

R2 found one remaining material issue. Recursive shape hashes retained array
length and per-position shape but erased scalar identity, so same-shaped
`source_witnesses.jsonl`, `protected_actions.json`, and scheduler rows could be
permuted and still migrate. R3 keeps the structural hash and adds the frozen
semantic-order projection plus four direct permutation tests.

The first R3 binding `64678c64e705d62b8253ee91d634b8edd8b4efad9f40d54e4bb2fae2334c23c0`
was withdrawn before verdict when the supervisor found that
`authorized_scope` did not match the generic `*_id` rule. A protected action
could replace one built-in safe-local scope entry, and the old downstream
validator accepted any known action ID. The fresh R3 binding adds:

- `authorized_scope` to the legacy semantic-order commitment;
- an exact canonical first-row legacy authorization commitment, including the
  built-in authorization type and active status before migration lock;
- exact built-in ID/scope/type/active-status checks in the live validator;
- a legacy substitution test covering validation, action checking, migration,
  zero writes, and absent sibling lock;
- an explicit-profile BGS substitution test covering validation and action
  checking.

The next R3 binding
`fd0153dce1045cfe2ca0ab4b484acd01f5a18c4bc42451363a92b7f9949346d8`
received `REVISE`: the canonical built-in record could be relabeled by changing
both `authorized_action_id` and `authorized_scope`, which skipped the
conditional built-in checks. Follow-up inspection also found that legacy
profile resolution did not bind built-in `authorization_type` or `status`, so
migration could acquire its sibling lock before downstream rejection. The
replacement candidate requires exact row-1 equality, reserves the built-in
identity discriminators on later rows, adds an exact legacy row-1 pre-lock
commitment, and directly tests both exploit classes.

The exact replacement binding
`946fee3a1067e7cdee9843302d7de844aa346921dccf114def3284a472262474`
was independently recomputed and received `REVISE`. Its positive control
proved that writable run-local JSON could self-assert
`explicit_human_authorization` and gain protected authority. The same review
also found that several bounded source/test windows had drifted and no longer
exposed all named review targets. The next candidate rejects every appended
authorization row, makes the lookup independently ignore any noncanonical
record set, and refreshes review coverage from frozen function locations.

A frozen-source volatility audit generated two complete terminal V38 runs
using the exact source blob and the historical init/close/stop sequence under
different run and seed directories. The only 27 value differences were
directory-derived `run_id` and absolute seed/run/stop paths. This audit
supports the explicit exclusions; it is diagnostic evidence, not a claim that
the golden terminal state is the only valid V38 state.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Does Phase 02 provide a static generic profile without BGS evidence leakage while preserving exact, read-only, evidence-neutral V38 compatibility? |
| Exact baseline | Final reviewed Phase 01 authority behavior and the 47-file frozen V38 fixture. |
| Primary criterion | Generic state remains target-neutral; exact V38 resolution/migration succeeds; any same-shaped ordered identity, built-in authority scope, or endpoint/scheduler decision mutation fails before authority or migration writes. |
| Veto diagnostics | Semantic permutation accepted; protected action gains built-in authority; valid frozen V38 fixture rejected; volatile path/run ID accidentally bound; post-migration mutable ledgers frozen by the pre-migration commitment; invalid profile gains authority; rejected migration writes or creates a lock; Phase 3 schema or authority appears. |
| Explanatory diagnostics | Hash-map size, source line count, test count, and runtime. |
| Not concluded | Arbitrary-paper support, cryptographic authenticity against whole-tree rewrite, worker safety, scientific validity, replication success, report quality, product readiness, or Phase 03A authorization. |
| Preservation artifact | Hash-bound source/tests/fixture, Phase 02 result/reset/review records, and a blocked Phase 03A handoff. |

## Local Evidence On This Binding

All Python tests used `CUDA_VISIBLE_DEVICES=-1` before import.

```text
run-authored authority and built-in mutation checks: 14 passed, 269 deselected
focused profile/generic/migration/legacy/authorization suite: 115 passed, 168 deselected
full Audit-Replicate suite: 283 passed
combined AI Junior PI CLI + Audit-Replicate suite: 383 passed
mission-control tests: 31 passed
trusted full repository suite: BLOCKED_BY_CONCURRENT_LANE_REGRESSION
Python compilation: passed
both mission-control validators: accepted, zero errors
git diff --check: passed
```

The latest trusted repository suite reported `20 failed, 1107 passed, 78
subtests passed`; all failures were in concurrent AI Junior PI G1/Phase 4
artifacts, and a focused rerun retained 17 stale-manifest failures. No Audit-
Replicate test failed. This external regression blocks promotion but does not
authorize this lane to edit or waive the other lane's evidence.

## Required Skeptical Checks

1. Recompute or inspect enough of the exact binding to state whether the fresh R3
   candidate above was actually reviewed.
2. Confirm the projection preserves list position and stable scalar/list IDs,
   including `source_id`/`artifact_id`, `action_id`, `authorized_scope`,
   `node_id`, `rung_id`, `bridge_id`, `blocker_id`, `verdict_id`, scheduler
   event/heartbeat IDs, and endpoint/next-target decisions.
3. Confirm `run_id`, absolute paths, hashes, sizes, and prose are not silently
   used as the semantic-order baseline.
4. Check the four tests are true same-shape changes. In particular, the
   heartbeat case swaps only identity/decision fields because the full rows
   have different nested list shapes.
5. Trace invalid legacy resolution through validation, action checking, and migration. Rejection
   must occur before `_frontier_mutation_lock`, and tests must compare the
   complete run tree plus absence of the sibling lock.
6. Confirm explicit-profile BGS validation rejects any mutation of the built-in
   authorization ID, exact safe-local scope, built-in type, or active status.
   Verify a protected action cannot be allowed by mutating that row or by
   appending any run-authored row claiming human provenance. Confirm the
   authority lookup independently ignores every noncanonical record set.
7. Confirm successful migration remains evidence-neutral and post-migration
   authority/mutable scheduler ledgers are governed by the Phase 01 migration
   anchor/prefix commitments rather than incorrectly frozen to V38 live bytes.
8. Look for any same-shaped stable identity/order field omitted by the generic
   recursive rule, or any non-stable field accidentally included.
9. Check the generic/BGS profile separation and no-Phase-3 boundary are still
   consistent with the subplan. Do not treat a narrow compatibility pass as
   arbitrary-paper capability.
10. Separate material correctness blockers from optional hardening. Do not
   return `AGREE` if a material silent default, authority bypass, false exact
   compatibility claim, or untested mutation path remains.

## Required Output

Return concise findings ordered by severity with exact file/line or function
references. State explicitly whether the R3 binding above was reviewed. End
with exactly one final line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
