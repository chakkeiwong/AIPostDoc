# Audit-Replicate V39 Phase 03A Lock-Unification Review R4 Bundle

Date: 2026-07-12

Review name: `audit-replicate-v39-phase03a-lock-unification-r4`

Supervisor/executor: Codex

Reviewer role: bounded read-only material reviewer

## Scope And Authority Boundary

Review only the exact Tranche 1 files and spans named below. Do not edit files,
run mutating commands, launch workers, inspect the concurrent AI Junior PI
lane, or treat this review as execution authority.

This review may accept or revise only V39 Phase 03A bound-writer lock
unification. It cannot authorize worker-output quarantine implementation,
Phase 3B, worker/model/API calls, retrieval, scientific runtime,
model/data/YAML edits, publication, commit/push, product claims, or scientific
claims.

## Exact Review Binding

Aggregate SHA-256 over sorted path-bearing `sha256sum` rows for the five named
files:

```text
76ebf64ae1dc32c94d1cfa476eb9e724f414d8fbf92a49dd45b6e7cbe63d739e
```

Named hashes:

```text
c8600ca1678a21d6af36ed72e4088be24e3728ad65fddd898c35f18ad37e09fb  src/dynaremcp/audit_replicate.py
29670af19692f66d1d50b6f0c6adfa902f8b15aaf6b9a7d1588b519fc8a603c2  tests/test_audit_replicate_cli.py
152b429291515385df278dd4e49bac3ce3233f4151dec1110e209b50c5a1c144  tests/test_audit_replicate_mission_control.py
05a99cf7f2661d87127250891f1c4714f34bc8c999e2e318585b72a90e7c995f  docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md
31b3bc27e5972b6d8d7679e956c04aee90fe78eee8c0549a6bc419b332e90083  docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md
```

Recompute with:

```bash
paths='src/dynaremcp/audit_replicate.py tests/test_audit_replicate_cli.py tests/test_audit_replicate_mission_control.py docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md'
{ sha256sum $paths; } | LC_ALL=C sort | sha256sum
```

If the aggregate or a named hash differs, return `REVISE`; do not review
changed bytes as this candidate.

## Prior Findings And Repair Binding

R1 independently recomputed the superseded aggregate
`e946a5dcc5763a60f507accc1c261825e5c4c4a904c6fd437fcb38d05d9c4447`
and returned `REVISE` for two material findings. R2 independently recomputed
the superseded aggregate
`5d9054b8803c6b766cfb06480a291cb60e793dc6a15aca497ef1317850eb1620`
and returned `REVISE` for two additional material findings. R3 independently
recomputed the superseded aggregate
`f86ea0171b9d301952a7807b98669f4061de85d53875c3abd971f1461ce384bf`
and returned `REVISE` for one additional material finding. The consolidated
R1/R2/R3 history record is:

```text
be911e3416c7a40810fdf22b98e8fac2d55a399d8188a1bb0ea77efac870efa4  docs/reviews/audit_replicate_v39_phase03a_lock_unification_codex_fallback_review_2026_07_12.md
```

R4 must confirm all five repairs, not merely review the original wrapper split:

1. A dangling output symlink previously caused missing target-parent creation
   before lock rejection. The successor rejects the symlink before resolution
   or parent creation and tests zero target-parent/lock creation.
2. The original AST inventory could miss attribute/aliased/variable-bound
   writes. The successor adds a runtime exact-run-lock guard for every write to
   one of the 12 authority filenames, nested-lock rejection, no-lock and
   wrong-run-lock negative tests, complete public-mutator classification, and
   a closed direct filesystem mutation/alias inventory.
3. The R2 runtime guard let a parent-run lock authorize a nested child-run
   authority write. The successor permits only the 12 exact root authority
   paths and explicitly enumerated transition/migration staging paths, and a
   regression proves parent-lock/child-run rejection plus child-lock success.
4. The R2 static gate still missed plausible indirect mutation mechanisms.
   The successor closes sensitive call forms, imports, aliases, callable
   parameters, and the full semantic AST against exact inventories while
   retaining the runtime exact-relative-path guard as enforcement.
5. The R3 guard resolved a final-component authority symlink before deriving
   its relative path, allowing a nested child symlink to alias an allowed
   parent-root authority file. The successor rejects final-component symlinks,
   authorizes the normalized lexical path, rejects parent aliases, and tests
   that the symlink and parent authority bytes remain unchanged.

## Objective

Determine whether every reachable writer of the 12 authority-snapshot files
is serialized by the existing sibling frontier lock with single-level public
lock ownership, while accepted-run reinitialization blocks before every
run-tree mutation API and no quarantine surface exists.

The exact question is:

```text
Can initialization, a legacy BGS authority refresher, close, migration,
scheduler, or stop append write a bound authority file without holding exactly
one frontier mutation lock, or can a new public mutator evade the closed
inventory test?
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Do all six inventoried writer classes serialize every bound authority mutation through the same sibling lock without nested acquisition? |
| Exact comparator | Accepted Phase 2 candidate `f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca` plus accepted Phase 3A plan hash `05a99cf7f2661d87127250891f1c4714f34bc8c999e2e318585b72a90e7c995f`. |
| Primary criterion | All public initializer and legacy-refresh paths acquire exactly one sibling lock, delegate to private locked bodies, and all traced authority writes occur at lock depth one; existing locked writer classes retain that contract. |
| Vetoes | Pre-lock destination check; nested/re-entrant initializer lock; accepted-run reinitialization attempts any run-tree mutation API; reachable authority writer outside the shared lock; static inventory can miss a new public mutator; lock failure raises or writes rather than returning blocked; quarantine/CLI/fixture surface exists. |
| Explanatory only | Test count, line count, wrapper count, or unchanged final bytes without attempted-write tracing. |
| Not concluded | Quarantine safety, worker correctness, scientific validity, protected authorization, Phase 3B readiness, product readiness, or arbitrary-paper support. |

## Bounded Source Spans

Read only these relevant regions; do not read the source file in full.

### Existing Lock, Runtime Guard, And Initialization

```bash
sed -n '405,930p' src/dynaremcp/audit_replicate.py
```

Check:

- lock path is the sibling `RUN_DIR.parent/.<RUN_DIR.name>...lock`;
- the thread-local lock stack rejects nested or re-entrant acquisition;
- `_require_frontier_lock_for_authority_write` permits a bound filename only
  at an exact allowed relative path beneath the exact single held run;
- a parent-run lock cannot authorize a nested child-run authority path;
- final-component authority symlinks and symlinked parent aliases fail before
  authorization;
- missing-parent preparation occurs only when necessary;
- dangling output symlinks are rejected before path resolution or parent
  creation;
- every public initializer acquires one lock before destination validation;
- aggregate initialization calls private locked bodies, not public wrappers;
- direct BGS and generic initializers each acquire their own one lock;
- `output_directory_must_be_empty` is evaluated under the lock before run-tree
  `mkdir` or writes;
- `OSError` returns one fail-closed initialization payload.

### Legacy BGS Authority Refreshers

```bash
sed -n '1960,2345p' src/dynaremcp/audit_replicate.py
```

Check that replay adapter, phase templates, protected actions, and state
machine use public lock wrappers plus private locked bodies, and that every
write to `controller_state.json`, `controller_state_machine.json`,
`protected_actions.json`, or `authorization_records.jsonl` occurs in the
private body.

### Already-Locked Writer Wrappers

```bash
sed -n '2940,3015p' src/dynaremcp/audit_replicate.py
sed -n '3160,3225p' src/dynaremcp/audit_replicate.py
sed -n '3820,3905p' src/dynaremcp/audit_replicate.py
sed -n '4800,4895p' src/dynaremcp/audit_replicate.py
```

Confirm stop, close, migration, and scheduler still acquire exactly one
frontier lock and delegate to their existing private locked implementations.

## Bounded Test Spans

```bash
sed -n '40,130p' tests/test_audit_replicate_cli.py
sed -n '285,355p' tests/test_audit_replicate_cli.py
sed -n '1445,2240p' tests/test_audit_replicate_cli.py
sed -n '2815,2910p' tests/test_audit_replicate_cli.py
```

Skeptically check whether the tests prove, rather than assume:

- aggregate BGS/generic and direct BGS/generic initialization each acquire
  exactly once with no re-entry;
- accepted generic and explicit-BGS reinitialization attempt zero run-tree
  mutation APIs;
- dangling output symlink rejection creates neither target parent nor lock;
- no-lock and wrong-run-lock writes to a bound filename fail before file
  creation, while the exact run lock permits the write;
- a parent-run lock rejects a nested child-run bound path while the exact child
  lock permits it;
- a parent-run lock cannot replace a nested child authority symlink that
  aliases the parent authority file;
- every legacy refresher's bound writes occur at depth one;
- close/migration/scheduler/stop retain one acquisition;
- the AST gate classifies every public controller mutator, partitions the 11
  authority entry points from the 15 audited non-authority writers, and fails
  for a new unclassified public mutator;
- literal authority-target roots are reachable only under an inventoried
  locked root; every sensitive filesystem call, import, mutation alias,
  callable-parameter invocation, and semantic-AST shape is closed against an
  exact inventory;
- forbidden quarantine module, CLI import/command, fixture root, and artifact
  names remain absent.

Return `REVISE` if variable-bound paths, indirect transaction helpers,
`Path.write_*`, replacement primitives, or another public mutation route make
the static inventory materially incomplete. Do not accept the AST test merely
because it passes.

## Plan And Inventory Gate Spans

```bash
sed -n '568,611p' docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md
sed -n '24,220p' docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md
sed -n '259,271p' docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md
```

Confirm the implementation and tests satisfy the accepted gate and that
quarantine remains locked until this review returns `AGREE`.

## Local Evidence On This Binding

All Python tests were deliberately run with `CUDA_VISIBLE_DEVICES=-1`.

```text
Phase 3A proof tests: 20 passed, 284 deselected
full focused Audit-Replicate CLI + mission-control suite: 343 passed
broader mission-control validator: accepted, zero errors
Audit-Replicate lane validator: accepted, zero errors
Python compileall: passed
git diff --check: passed
forbidden quarantine module/CLI/test/fixture surfaces: absent
```

No worker/API call, retrieval, GPU, scientific/model runtime, model/data/YAML
edit, publication, commit, push, or destructive action occurred.

## Required Skeptical Checks

1. Recompute and state the exact five-file aggregate.
2. Trace aggregate and direct initializer control flow from argument validation
   through parent preparation, lock acquisition, destination check, writes,
   validation, and return.
3. Reproduce or reason through the R1 dangling-symlink case and confirm the
   repair performs zero target-parent or lock creation.
4. Confirm aggregate initialization cannot call a public wrapper and deadlock
   or acquire twice.
5. Confirm every legacy refresher holds the lock across both validation and
   every authority write, and lock errors fail closed.
6. Trace transactional close/migration/scheduler/stop writes to ensure their
   public wrappers remain the only externally reachable mutation routes.
7. Reproduce or reason through the R2 parent-lock/child-run bypass and confirm
   only exact root or enumerated transaction-relative paths are authorized.
8. Reproduce or reason through the R3 final-component-symlink bypass and
   confirm lexical-path authorization plus parent/final-symlink rejection
   leaves both symlink and parent authority bytes unchanged.
9. Red-team both layers: whether any current or plausible new public authority
   writer can evade the AST partition/sensitive-call/import/alias/callback/
   semantic inventory, and whether a variable-bound retarget can evade the
   runtime exact-relative-path guard.
10. Confirm no quarantine source, CLI, test, fixture, receipt, proposal,
   operation, or finalization artifact was created.
11. Separate material correctness blockers from optional hardening. Do not
   return `AGREE` if a reachable writer or meaningful static-inventory blind
   spot remains.

## Required Output

Return findings first, ordered by severity, with exact file/line or function
references. State whether the exact aggregate was recomputed and matched. End
with exactly one line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
