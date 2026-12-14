# Phase 2 Subplan Review Bundle

Date: 2026-07-11

Review target:

- `subplans/phase_02_deterministic_pr01_closed_loop.md`
- Phase 1 contract modules and tests
- canonical G1 predicate in `master_program.md`

Reviewer role: read-only skeptical developer. Do not edit files, execute a
model, or authorize later phases.

Required review questions:

1. Does the Phase 2 plan directly test a physical target delta rather than a
   schema/artifact proxy?
2. Can the worker smuggle authority or cause a filesystem effect?
3. Are target containment, symlinks, stale hashes, unique anchors, atomic
   replacement, source integrity, and protected absence specified strongly
   enough for a local engineering proof?
4. Does every planned artifact answer a canonical G1 condition, and is
   `G1-08` honestly failed until Phase 3?
5. Is any fixture phrase or PR-01 identity required inside generic controller
   branching?
6. Are packet roles distinct and are the Phase 2/Phase 3 promotion boundaries
   coherent?

## Round 1 Verdict And Repair

Verdict: `REVISE`.

Material repairs applied to the same subplan:

- release-content status is recorded on every decision but gates protected
  release only; repair has a separate generic bounded-action gate;
- the in-scope concurrency threat now starts at a trusted opened run-root
  descriptor, with no-follow descriptor-relative component resolution, temp
  creation, target recheck, rename, cleanup, and explicit race tests;
- the manifest now requires commit/dirty state, invocation, environment,
  CPU/GPU state, fixture/hash versions, randomness status, timing, artifacts,
  plan, and result paths.

Round 2 must verify these repairs without treating review as execution
authority.

## Round 2 Verdict And Repair

Verdict: `REVISE`.

The action-specific gate and manifest repairs passed review. The filesystem
threat model still overclaimed hostile concurrent writes in the final
hash-check-to-rename interval. The plan now explicitly assumes a trusted
single writer for that interval, defines atomic replacement as the
linearization point, preserves all earlier target mutations and path swaps as
veto tests, and forbids broader concurrency claims.

## Round 3 Verdict

Verdict: `AGREE`.

The bounded reviewer found no remaining material issue. The trusted
single-writer final interval, atomic-replace linearization point, pre-final-
check mutation/path-swap tests, and prohibition on hostile-concurrency
generalization are coherent. This verdict permits local Phase 2 execution only;
it is not evidence that the implementation or G1 passes.

Return findings ordered by severity with exact file/line references, followed
by one verdict: `AGREE`, `REVISE`, or `BLOCK`.

## Implementation Review

The first implementation review returned `BLOCK` for six false-pass or unsafe-
write paths. Five were confirmed repaired in Round 2. A lexical traversal gap
was then repaired, followed by replacement of the remaining `lstat`/full-path
open race with a retained descriptor-relative walk. The final bounded rereview
returned `AGREE` under the declared trusted-repository-root and trusted-single-
writer-final-interval threat model.

Acceptance basis remains the implementation delta and local tests, not the
review verdict. Phase 2 still cannot certify G1-08 or live product evidence.
