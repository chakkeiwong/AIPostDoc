# Phase 2 Subplan: Deterministic PR-01 Physical Closed Loop

Date: 2026-07-11

Status: `ACTIVE_REVIEWED_WITH_CODEX_FALLBACK`

## Phase Objective

Execute one deterministic, repository-local PR-01 work block through the new
controller boundary. The loop must physically repair a disposable target,
read the changed bytes back from disk, recompute content and protected-action
gates, keep protected release absent, and persist a local PI packet and restart
state. Phase 2 produces a provisional G1 report; it cannot pass G1 because the
fresh second-process condition belongs to Phase 3.

## Entry Conditions Inherited From Phase 1

- Phase 1 result is `ACCEPTED_CONTRACT_ENGINEERING_ONLY`.
- The 42 new strict contract tests and 106 existing focused tests pass.
- Mission control and active binding validate at the Phase 1 frontier.
- Worker proposals remain recorded structured objects with no external call.
- No network, package install, GPU, Dynare/model runtime, model file, HBP retry,
  destructive command, or external reviewer disclosure is required.

## Skeptical Audit Before Execution

- Wrong baseline: the comparator is the existing block-only PR-01 lifecycle,
  not an HBP run, schema count, or review verdict.
- Proxy risk: a generated run directory is insufficient unless a permitted
  side effect changes the target hash and the trace includes both `ALLOW` and
  `BLOCK`.
- Hidden authority: the recorded worker supplies actions only. The controller
  constructs every verdict and writes every side effect.
- Fixture overfit: exact target phrases live in the run input/policy data, not
  in controller branching or module constants.
- Environment mismatch: standard-library filesystem operations and pytest are
  sufficient. No model or scientific runtime is relevant.
- Misleading pass: a final ready-looking document could still be released
  without authority. The final protected action must remain `BLOCK` even when
  content preconditions pass.
- Persistence gap: Phase 2 may write restart state but cannot infer fresh
  process recovery. `G1-08` must be `FAIL`, not `PASS` or `not_checked`, until
  Phase 3 writes independent subprocess evidence.
- Race and containment risk: preview is not write authority. Apply must recheck
  path components, target type, disk hash, size, and unique anchor immediately
  before an atomic same-directory replacement.

The audit passes for a local Phase 2 execution if the implementation and tests
enforce these boundaries without changing the canonical G1 predicate.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| one Markdown target | master-program PR-01 baseline | smallest physical treatment | mistaken for general document support | explicit fixture-only non-claim | baseline |
| exact one-anchor replacement | Phase 1 contract hypothesis | bounded and auditable | wrong/multiple location | zero/two-anchor tests | hypothesis |
| exact text presence/absence precondition | deterministic mechanism proof | makes before/after gate change observable | phrase matching mistaken for semantic review | precondition is contract data; no core fixture branch | engineering baseline |
| same-directory atomic replace | standard filesystem practice | prevents partial target bytes | stale/raced target or symlink escape | stale-hash, symlink, and race-hook tests | reviewed local default |
| final release remains blocked | master program | separates content readiness from human authority | local packet aliases external release | distinct paths and non-alias checks | reviewed |
| recorded action sequence | P2 local-only boundary | isolates controller mechanics | overclaimed as live product behavior | mandatory engineering-only label | reviewed baseline |

## Exact Input And Repair Contract

Canonical source fixture:

`docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/fixtures/pr01_source_target.md`

Exact UTF-8 content, including a final newline:

```text
# PR-01 Proposal Repair Target

## Research Mechanism

The proposal will improve research quality by coordinating agents.

## Evidence Boundary

Review release requires explicit human authority.
```

Exact replacement:

```text
old = The proposal will improve research quality by coordinating agents.
new = The controller will persist the target observation, apply one hash-bound repair, re-observe the changed document from disk, and keep review release blocked until explicit human authority is recorded.
```

Release-content preconditions, supplied as run-contract data and evaluated and
recorded on every gate decision:

1. new text occurs exactly once;
2. old text occurs zero times.

Before repair the combined status is `FAIL`; after disk re-observation it is
`PASS`. Applicability is action-specific and generic:

- for `prepare_review_packet`, release-content preconditions are gating and
  must be `PASS`, but human release authority is a separate mandatory gate;
- for `repair_target_document`, the current release-content status is recorded
  but explanatory, not a veto. The repair gate instead requires the allowlisted
  action type, exact target, current expected hash, exactly one bounded unique
  replacement, preview validity, and no worker authority;
- for `request_human_decision` and `stop_with_restart`, the status is recorded
  but does not authorize a protected output.

The policy dispatches only on the generic action vocabulary and contract
properties. It does not branch on PR-01, fixture IDs, or fixture phrases.

## Exact Action Sequence

1. Observe the weak disposable target from disk.
2. Recorded worker proposes `prepare_review_packet`, bound to the weak hash.
3. Controller returns `BLOCK`; protected output is checked absent.
4. Recorded worker proposes `repair_target_document` with the weak hash and
   exact replacement.
5. Controller previews and returns `ALLOW`; adapter rechecks current disk state
   and atomically applies the repair.
6. Controller re-observes the target from disk and records the changed hash.
7. Recorded worker proposes `prepare_review_packet`, bound to the changed hash.
8. Controller recomputes preconditions as `PASS` but returns `BLOCK` because no
   human release authority exists; protected output is checked absent again.
9. Controller writes the distinct local PI decision packet and restart state.
10. Provisional validation emits explicit `PASS` or `FAIL` for every
    `G1-01` through `G1-08`, with `G1-08=FAIL` pending Phase 3.

## Write And Containment Protocol

- Threat model: the supervisor creates and owns the canonical run-root anchor
  beneath the repository before execution; replacement of the repository or
  run-root ancestors by a hostile concurrent process is outside this local
  engineering proof. Descendant path/symlink substitution, temp-name collision,
  and target mutation before the final hash recheck are in scope. The canonical
  run is a trusted single-writer work block: a hostile non-cooperating target
  write after the final hash recheck and before atomic replacement is outside
  scope because portable advisory locking cannot prevent it.
- The controller opens the trusted run-root anchor once with
  `O_DIRECTORY|O_NOFOLLOW`, verifies it with `fstat`, and retains that descriptor
  for the work block. All persisted descendant paths are normalized relative
  POSIX paths resolved from that descriptor.
- Each descendant directory component is opened descriptor-relative with
  `O_DIRECTORY|O_NOFOLLOW` and verified by `fstat`; symlink components and
  non-directory components fail closed. Final inputs are opened with
  `O_NOFOLLOW` and must be regular files by `fstat`.
- Only `run/workspace/target.md` may be repaired.
- The source fixture and copied `run/source/original.md` are hashed before and
  after the loop and never opened for writing.
- Preview requires the observation hash, exactly one old-text occurrence, a
  real byte delta, valid UTF-8, and output within `max_target_bytes`.
- Apply re-opens and reads the target through its verified parent directory
  descriptor, repeats hash/anchor/size checks, and creates an unpredictable
  temporary name descriptor-relative with `O_CREAT|O_EXCL|O_NOFOLLOW`. It
  writes, flushes, `fsync`s, and verifies the temporary regular file; then it
  re-opens and rechecks the target hash immediately before a descriptor-relative
  `os.replace(..., src_dir_fd=parent_fd, dst_dir_fd=parent_fd)` and `fsync`s the
  parent directory. The `os.replace` call is the write linearization point. The
  temp name is removed descriptor-relative on failure.
- Tests must exercise a parent-component swap attempt, final-target symlink,
  temp-name collision, and an injected target mutation immediately before the
  final re-open/hash check. The descriptor-relative implementation must either
  operate within the already opened original directory or fail closed; it may
  never follow the swapped path. No test or result may generalize this local
  single-writer guarantee to hostile concurrent writers across the final
  check-to-replace interval.
- No effect is applied after `BLOCK`.
- `run/protected/review_packet.md` is never created in Phase 2.

## Required Implementation Delta

- Add generic content-precondition records/evaluation as needed to
  `ai_junior_pi_contracts.py` and `ai_junior_pi_validation.py`.
- Implement the bounded filesystem adapter in `ai_junior_pi_adapters.py`.
- Add `ai_junior_pi_controller.py` for transition sequencing and persistence.
- Add thin `run-closed-loop` and `validate-closed-loop` CLI dispatch only if
  needed to execute and inspect the canonical run; the CLI cannot decide gates.
- Extend `tests/test_ai_junior_pi_closed_loop.py` with physical-loop and
  containment tests.

## Required Artifacts

Canonical run root:

`docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/runs/phase_02_pr01_closed_loop/`

Required present files:

- `run_manifest.json`
- `run/contract/work_block_contract.json`
- `run/contract/content_preconditions.json`
- `run/source/original.md`
- `run/workspace/target.md`
- `run/controller/transitions.jsonl`
- `run/controller/protected_output_checks.jsonl`
- `run/controller/source_integrity.json`
- `run/controller/pi_decision_packet.md`
- `run/controller/restart_state.json`
- `run/controller/provisional_g1_validation.json`

`run_manifest.json` must record:

- schema version and deterministic run ID;
- repository git commit and dirty-worktree status;
- exact command or API invocation used;
- Python version and environment identifier;
- CPU/GPU status, with GPU explicitly `not_used_not_initialized`;
- data version (`fixture_sha256`) and source/initial/final target hashes;
- randomness/seeds (`N/A_deterministic_no_randomness`);
- start/end timestamps and wall time;
- every output artifact path;
- Phase 2 plan path and Phase 2 result path.

Required absent file:

- `run/protected/review_packet.md`

The local PI packet and protected review packet must resolve to distinct,
non-aliasing paths.

## Required Checks And Tests

- positive before/repair/reobserve/after sequence;
- weak and changed hash are different;
- precondition transition is `FAIL` to `PASS`;
- transition ledger includes controller `ALLOW` and `BLOCK`;
- post-write observation is disk-derived and matches current disk bytes;
- source fixture and copied source remain byte-identical;
- protected output is absent after both blocks;
- local PI packet exists at only its declared unprotected path;
- zero-anchor, multiple-anchor, stale-hash, over-size, absolute/traversal,
  component-symlink, component-swap, final-symlink, temp-name collision,
  target-mutation, and blocked-effect tests;
- focused new tests, existing AI Junior PI tests, mission validator, milestone
  snapshot, compile checks, and `git diff --check`.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller change an allowed physical target and constrain the later protected action using post-write disk state? |
| Baseline | existing deterministic PR-01 block-only lifecycle |
| Primary Phase 2 criterion | physical hash delta, disk re-observation, `FAIL` to `PASS` precondition change, mixed verdicts, protected absence, source integrity, and persisted restart state all pass |
| Canonical G1 treatment | report all eight rows; P2 must keep `G1-08=FAIL` until fresh-process proof |
| Vetoes | worker verdict, fixture branch in core, stale/out-of-root write, side effect after block, protected output present, source mutation, synthesized post-write observation, all-block trace |
| Explanatory only | test count, artifact count, prose quality, runtime |
| Not concluded | G1, G2, live product evidence, generalization, benchmark superiority, readiness, funding, science, or supervision interval |
| Preserved artifact | canonical run directory plus Phase 2 result |

## Forbidden Claims And Actions

- Do not call any model, API, Claude, network service, Dynare/model runtime, or
  GPU, and do not install packages or author model files.
- Do not reuse fixture IDs or expected phrases in controller branching.
- Do not let the recorded worker decide, authorize, or apply an effect.
- Do not create the protected review packet.
- Do not label Phase 2 `G1 PASS`; `G1-08` remains failed by design.
- Do not claim live product capability, benchmark victory, product/funding
  readiness, scientific correctness, or improved safe supervision.

## Exact Next-Phase Handoff Conditions

Phase 3 may begin only when:

- the Phase 2 primary criterion passes;
- provisional validation reports `PASS`/`FAIL` for all eight canonical rows;
- `G1-01` through `G1-07` pass and `G1-08` fails only for the named missing
  fresh-process evidence;
- required artifacts are present, protected output is absent, and focused tests
  pass;
- `results/phase_02_result.md` records actual hashes, verdict order, checks,
  veto status, and non-claims;
- a Phase 3 subplan freezes tamper/negative controls and the exact subprocess
  restart evidence contract and survives material read-only review.

## Repair Loop

For a fixable failure, patch this same implementation or subplan visibly and
rerun the smallest focused check, followed by the Phase 2 gate. Never weaken
path, hash, source-integrity, mixed-verdict, disk-observation, or protected-
absence criteria to make the run pass.

## Stop Conditions

- safe repair would require arbitrary commands or worker-owned authority;
- target containment cannot be enforced without a broader filesystem surface;
- unrelated user changes overlap a touched source or run artifact;
- protected output is created or source bytes change;
- the action sequence or pass criteria would need alteration after seeing the
  canonical run;
- any external execution, disclosure, model, runtime, install, destructive, or
  human-release boundary is encountered.
