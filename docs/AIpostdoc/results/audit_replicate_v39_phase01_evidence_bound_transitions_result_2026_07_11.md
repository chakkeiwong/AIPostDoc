# Audit-Replicate V39 Phase 01 Evidence-Bound Transitions Result

Date: 2026-07-11

Status: `PASSED_WITH_LIMITS_PHASE02_NOT_AUTHORIZED`

## Objective And Milestone

Under `arc_milestone_03_gate_engine`, replace mutable frontier-definition
status as closure authority with append-only, node-bound, controller-validated
evidence transitions. Preserve the BGS/D447 replay comparator and hard-stop
before Phase 02 target-neutral initialization.

## Result

The post-scheduler-repair compatibility regression is fixed. Its original
focused reproduction was `13 failed, 34 passed, 144 deselected`: every failure
cascaded from requiring the V39-only blocker fields on anchor-bound frozen V38
heartbeat rows. The repair now:

- preserves the frozen V38 heartbeat bytes and accepts their exact bound
  prefix without inventing fields;
- requires `true_blocker_node_ids` and `true_blocker_status` on every
  post-prefix V39 heartbeat row;
- rejects a copied V38-style heartbeat appended after migration;
- retains strict validation of `true_blocker_node_ids`, which already existed
  in V38 scheduler-progress rows.

The exact-schema diagnostic passes `7 passed, 188 deselected`; the former
13-failure migration/scheduler cluster passes `50 passed, 145 deselected`.
Full local verification passes. The fresh internal Codex fallback reviewer
independently reconstructed the exact candidate binding and returned
`VERDICT: AGREE` with no material correctness finding. Claude was rejected by
external-disclosure policy before process creation; no repository content was
sent, so the review evidence class is explicitly lower than Claude review.

The local engineering criterion passed. A frontier node now becomes
effectively closed only when all of the following remain valid at the time an
authority consumer reads the run:

- the complete ordered definition set matches its integrity anchor;
- the complete node and close-gate hashes match the anchor and transition;
- the manifest is a contained run-relative regular nonempty file;
- the manifest binds the expected node, close gate, role, path, size, hash,
  validator IDs, validator inputs, and nonclaims;
- the controller recomputes every artifact size, hash, and validator result;
- the append-only transition is unique, ordered, and consistent with prior
  effective status;
- the manifest and evidence artifacts still exist with the recorded bytes.

No Phase 02 profile, non-BGS initialization, worker-output, proposal, runtime,
retrieval, model/data/YAML, commit, or publication surface was implemented or
executed.

## Implemented Contract

### Definition And Transition Authority

- Fresh initialization writes `frontier_definition_anchor.json`,
  `frontier_transition_ledger.jsonl`, and `frontier_migration_ledger.jsonl`.
- The seeded node carries close gate
  `close_gate_v37_frontier_scheduler_ledger_implementation_v1`.
- Complete canonical JSON hashes bind the ordered definitions and complete
  gates; node insertion, deletion, reordering, or mutation fails closed.
- `frontier_node_ledger.jsonl` remains definition state. The old public
  definition-change surface fails with
  `frontier_definition_changes_require_reviewed_protocol`.
- `frontier-close` is the sole closure implementation. Scheduler close mode
  delegates to it and requires `--evidence-manifest`.
- `validate`, `status`, `frontier-status`, `scheduler-next`, `scheduler-run`,
  and `stop-check` use the same effective projection and revalidation path.
- Invalid authority state uses a conservative diagnostic projection; invalid
  data cannot make the displayed safe frontier empty.

### Evidence And Containment

The first deterministic validator registry contains only:

- `nonempty_file`;
- `json_object_required_fields`;
- `json_fields_equal`.

Unknown validators, unsupported validator inputs, manifest self-report, wrong
role/path, absolute paths, parent traversal, resolved symlink escape, missing
files, directories, empty files, and wrong size/hash all fail closed.

The fixed seeded evidence artifact is:

```text
diagnostics/v39_frontier_scheduler_ledger_close_evidence.json
```

This gate establishes controller evidence for this local mechanism only. It
does not establish scientific truth or generic evidence relevance.

### Legacy Migration

`audit-replicate frontier-migrate-v39 RUN_DIR` accepts only the exact known
canonical V38 BGS frontier and V38 endpoint contract. It adds the reviewed
typed gate and integrity metadata, creates an empty transition ledger, and
records pre/post hashes without inventing closure evidence.

| Input state | Ordinary authority commands | Explicit migration | Effective status after migration |
| --- | --- | --- | --- |
| Known V38 raw `open` | blocked with `migration_required_pre_v39_frontier`; diagnostic node stays open | accepted | `open` |
| Known V38 raw `closed` | blocked with `migration_required_pre_v39_frontier`; diagnostic node is unverified | accepted | `legacy_unverified_closed` |
| Already valid V39 | accepted | `already_migrated`, zero writes | transition-derived status unchanged |
| Unknown/modified node | blocked | blocked, zero writes | no promotion |
| Partial authority files or mixed gate schema | blocked | blocked, zero writes | no promotion |
| Malformed/noncanonical legacy ledger | blocked | blocked, zero writes | no promotion |

The migration preserves unrelated run artifacts byte-for-byte. A second
identical invocation performs no writes.

Migration and transition mutation use durable prepared transactions, atomic
live-file replacement, directory synchronization, exact pre/post commitments,
and explicit recovery. Caught write failures restore exact prior authority;
interrupted operations are either safely discarded before authority changed or
recovered from a verified durable transaction. Ambiguous or forged sidecars
remain recovery-blocked.

### Scheduler Operation Durability

Every mutating scheduler call holds the shared per-run lock and uses one
durable operation journal. Its canonical operation ID binds:

- the stored invocation and canonical heartbeat;
- the exact pre-action authority commitments;
- the unique transition or stop witness when one exists;
- the controller-replayed outcome and progress row;
- the exact post-action and post-finalization commitments.

Recovery ignores caller retry arguments and replays the stored invocation.
Interruption after heartbeat, accepted close or stop append, progress
replacement, or progress-directory synchronization either completes the exact
operation once or remains visibly blocked. Completed-journal field forgery,
cross-ledger mode/node/verdict mismatch, missing or duplicate action witnesses,
and pre/post snapshot mismatch fail closed without further writes.

### Endpoint Authority

Caller-supplied `declared_endpoint_passed` is no longer a valid stop condition.
Both direct stop-check and scheduler stop return:

```text
endpoint_passage_requires_validated_endpoint_evidence
```

This remains true with an open frontier and with an otherwise validly closed
frontier. A future endpoint-evidence schema requires separate review.

## Adversarial Coverage

The final Audit-Replicate suite contains 195 passing test cases. It covers all
35 required behavioral classes and their parameterized attacks, including:

- evidence-free direct and scheduler closure;
- missing, invalid, wrong-node, and wrong-gate manifests;
- manifest and artifact absolute, traversal, and symlink escape;
- missing, directory-valued, empty, wrong-size, and wrong-hash evidence;
- missing, malformed, unknown, altered, and self-declared validators;
- valid but unrelated role/path bindings;
- raw definition-row closure and forbidden definition append;
- definition/gate mutation, deletion, insertion, reordering, and anchor
  mutation;
- invalid JSONL, duplicate, conflicting, unknown-node, out-of-order, and
  hash-mutated transitions;
- unmigrated known V38 runs across all authority consumers;
- evidence-neutral migration, legacy-closed classification, and idempotency;
- unknown, modified, malformed, partial, or mixed legacy migration input;
- valid append-only closure and repeated-close rejection;
- post-close evidence, manifest, deletion, and definition tampering;
- agreement across validate/status/frontier/scheduler/stop consumers;
- caller-declared endpoint passage with open and closed frontier states;
- fresh BGS init/validate/status/resume and budget/protected regressions;
- transition/migration failure injection at every durable boundary;
- concurrent close and scheduler serialization;
- scheduler journal recovery, canonical replay, semantic forgery, and final
  heartbeat/progress/transition/stop correlation;
- exact bound V38 prefixes versus strict post-prefix V39 rows.

## Checks Actually Run

| Command | Result |
| --- | --- |
| `PYTHONPYCACHEPREFIX=/tmp/dynaremcp_v39_pycache PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py tests/test_audit_replicate_cli.py` | passed |
| exact V38/V39 schema diagnostic | 7 passed, 188 deselected in 2.08s |
| former migration/scheduler failure cluster | 50 passed, 145 deselected in 10.99s |
| `PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3 -m pytest -p no:cacheprovider tests/test_audit_replicate_cli.py -q` | 195 passed in 35.54s |
| `PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3 -m pytest -p no:cacheprovider tests/test_ai_junior_pi_cli.py tests/test_audit_replicate_cli.py -q` | 295 passed in 36.88s |
| `PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3 -m pytest -p no:cacheprovider -q` | 851 passed, 1 skipped, 78 subtests passed in 104.58s; two TensorFlow Probability deprecation warnings |
| terminal-state lane mission-control adversarial suite | 23 passed in 0.12s |
| terminal-state full repository rerun after close-state hardening | 866 passed, 1 skipped, 78 subtests passed in 99.38s; two TensorFlow Probability deprecation warnings |
| `PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py` | accepted, no errors or warnings |
| `PYTHONPATH=src python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py` | accepted, no errors or warnings; active V39 fields reported |
| `git diff --check` | passed |
| Phase 02 implementation-symbol scan | no target-neutral profile or worker-output implementation found |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit baseline | `f42a7efd313ef87cdad844c0b7b217cee39828f7` |
| Branch | `main` |
| Worktree | dirty; unrelated other-agent AI Junior PI changes preserved |
| Python | 3.11.15 at `/home/chakwong/miniconda3/envs/tfgpu/bin/python3` |
| Environment | repository `PYTHONPATH=src`; no dependency install |
| CPU | AMD Ryzen 9 9955HX3D, 16 cores / 32 logical CPUs |
| GPU | intentionally hidden with `CUDA_VISIBLE_DEVICES=-1`; no GPU device was initialized |
| Execution mode | CPU/local filesystem controller and pytest logic |
| Data version | `N/A`; temporary deterministic fixture bytes only |
| Random seeds | `N/A`; deterministic fixtures, no stochastic experiment |
| Main wall time | reviewed implementation-boundary suite 104.58s; terminal-state suite 99.38s; other command times above |
| Source hash | `src/dynaremcp/audit_replicate.py` = `0f6fc2a9142fbccb4848d2bf716ed825e44fd724528ba803aed83f4a4d289be0` |
| CLI hash | `src/dynaremcp/cli.py` = `4b23deebc9d05e9f0c38dced96c14115cb672c671e629a0812f2a0f00d86c17e` |
| Test hash | `tests/test_audit_replicate_cli.py` = `5389f768bea4551a06732ad033ed1f059f3dceb84d64572d38286c64c2665bda` |
| Plan | `docs/plans/audit_replicate_v39_phase01_evidence_bound_transitions_subplan_2026_07_11.md` |
| Result | this file |

## Changed-File Manifest

Phase 01 implementation changed only:

- `src/dynaremcp/audit_replicate.py`;
- `src/dynaremcp/cli.py`;
- `tests/test_audit_replicate_cli.py`.

Phase close additionally writes only the allowed result, reset memo, Phase 02
draft, execution-ledger/handoff updates, and review sidecars. The other agent's
repository-level mission-control/controller files were not edited by this
phase.

## Three-Ledger Assessment

| Ledger | Result |
| --- | --- |
| Engineering correctness | PASS with local limits. Transition replay, containment, tamper revalidation, migration, CLI behavior, and repository regressions match the stated Phase 01 contract. |
| Numerical/sampler validity | `not_applicable_no_numerical_or_sampler_run`. No Dynare, pydsge, MCMC, model, data, YAML, or CUDA workload ran. |
| Scientific interpretation | No scientific conclusion. Validated bytes and controller predicates are authority evidence for a local transition, not truth or relevance of a paper/model claim. |

## Decision Table

| Decision | Primary criterion status | Veto diagnostic status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept Phase 01 with limits after converged exact-binding fallback review | PASS: invalid/unrelated/escaped/tampered evidence never yields effective closure; valid evidence does | PASS: raw close, legacy promotion, manifest trust, path escape, stale closure, consumer disagreement, endpoint bypass, and BGS regression vetoes all rejected | The validator registry and single seeded gate prove one bounded controller mechanism, not a generic relevance policy | Remain hard-stopped at the reviewed Phase 2 authorization decision until new explicit human authority is recorded | Generic paper support, worker safety, endpoint-evidence completeness, scientific correctness, product readiness, or Phase 02 completion |

## Post-Schema Audit

The repaired transition schema is suitable as a Phase 02 dependency only if
Phase 02 keeps profile definitions code-reviewed and integrity-bound. Run-
authored arbitrary gates or profiles would recreate the authority problem.

Current target-neutralization cost is material: `BGS_PAPER_ID` appears 122
times and the main module has 267 references to the principal BGS constants.
Mechanical string replacement is therefore not an acceptable Phase 02 plan.
The next phase must introduce an explicit core/profile boundary, preserve an
exact BGS compatibility adapter, and adversarially prove that generic runs do
not inherit accepted BGS gates, blockers, reconstructions, reports, nonclaims,
or seed evidence.

The post-schema audit also found that proposal promotion cannot safely inherit
Phase 01's frozen definition set by implication. The master program now splits
future work into Phase 3A immutable receipt/proposal quarantine with no
authority mutation and a separately reviewed Phase 3B append-only,
crash-atomic definition-evolution protocol before any proposal can become a
frontier node.

Strongest alternative explanation: tests exercise controller-authored fixture
contracts and may miss a future profile or validator extension that makes
untrusted run data authoritative. This phase deliberately freezes definition
changes and the validator registry; later extension requires a new reviewed
protocol.

What would overturn this result: any reproducible case where a changed raw
status, invalid transition, stale/tampered manifest or artifact, escaped path,
or caller endpoint declaration yields an accepted safe-frontier stop.

Weakest evidence: migration is proven against a persisted exact V38-shaped
temporary fixture, not a broad inventory of historical user run directories.
Unknown or noncanonical legacy shapes intentionally fail closed.

## Review And Handoff

The reviewed candidate binding was:

```text
f733773e4cf2ae04f2993a77190c4c5518b5981479a059c330a5c890ef54658c
```

Claude remained hard-policy-blocked before process creation despite explicit
disclosure approval; no content was sent. The fresh internal Codex read-only
fallback review independently recomputed the binding over eight named files
and all 47 frozen-fixture files and returned `VERDICT: AGREE`. Its only
optional hardening suggestion was explicit rejected-close and rejected-stop
crash-recovery tests; canonical rejected-outcome replay was traced fail-closed,
so this is not a Phase 01 blocker.

Review record:

```text
docs/reviews/audit_replicate_v39_phase01_implementation_codex_fallback_review_r4_2026_07_11.md
```

The only allowable handoff after review convergence is:

```text
phase01_evidence_bound_transitions=passed_with_limits
post_schema_audit=recorded
phase02_subplan=draft_reviewed_not_authorized
phase02_execution=hard_stop_pending_new_human_authorization
```
