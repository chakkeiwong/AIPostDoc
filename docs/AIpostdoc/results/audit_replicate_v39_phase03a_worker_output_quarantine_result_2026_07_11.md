# Audit-Replicate V39 Phase 03A Worker-Output Quarantine Result

Date: 2026-07-12

Status: `PASSED_WITH_LIMITS_PHASE03B_NOT_AUTHORIZED`

## Objective And Scope

Phase 03A implemented a sibling worker-output quarantine for accepted V39
Audit-Replicate runs. It preserves bounded local payloads as finalized,
content-addressed receipt/proposal history while attempting zero run-tree
writes and giving the quarantine no definition, transition, scheduler, stop,
profile, protected-action, or authorization authority.

The work was authorized for local implementation and synthetic execution under
accepted plan SHA-256:

```text
05a99cf7f2661d87127250891f1c4714f34bc8c999e2e318585b72a90e7c995f
```

No worker/model/API call, external retrieval, scientific/model runtime,
model/data/YAML edit, Phase 03B execution, publication, commit/push, or
destructive action occurred.

The accepted Phase 03A plan still says
`DESIGN_ONLY_EXECUTION_NOT_AUTHORIZED`. That text is immutable
pre-authorization evidence bound by `05a99...`; authorization was recorded
later in lane mission control and the bound-writer inventory. Rewriting the
accepted plan after authorization would invalidate the reviewed design hash.

## Current Decision

The frozen implementation candidate passes the focused Phase 03A evidence
ladder and the full Audit-Replicate lane. Exact-binding implementation review
R2 returned `AGREE` on the frozen aggregate, and Phase 03B design review R3
returned `AGREE` on its exact design-only plan hash. Phase 03A therefore closes
as `PASSED_WITH_LIMITS_PHASE03B_NOT_AUTHORIZED`.

Passing local tests establishes a local synthetic quarantine mechanism only.
It does not establish worker safety, real-worker provenance, scientific
validity, rollback resistance against coherent local-history replacement, or
Phase 03B readiness.

## Implemented Surface

| Surface | Implemented behavior | Authority boundary |
| --- | --- | --- |
| `audit-replicate worker-output-quarantine RUN_DIR INPUT_FILE` | screens one existing bounded local file, then records a finalized sibling operation when safe enough to archive | does not launch or supervise a worker |
| `audit-replicate quarantine-status RUN_DIR` | validates the whole retained store and projects only finalized correlated receipts/proposals | read-only projection; zero run authority |
| sibling quarantine module | descriptor-relative, no-follow, write-once capability; exact bootstrap, append, recovery, finalization, and whole-store validation | targets are confined to the sibling quarantine |
| shared frontier lock | all 12 bound run-authority files require the exact held per-run lock; ingestion locks frontier then quarantine | no nested/re-entrant lock authority |
| synthetic fixtures | generic structured, explicit-BGS structured, and untyped local payloads | fixture content is not worker or scientific evidence |

No worker launcher, proposal-promotion, definition-evolution,
scheduler-adoption, stop-adoption, authorization-adoption, or final-packet
command exists.

## Exact Quarantine And Envelope Schemas

Schema versions:

```text
audit_replicate_quarantine_manifest.v1
audit_replicate_quarantine_operation.v1
audit_replicate_quarantine_finalization.v1
audit_replicate_worker_output_envelope.v1
audit_replicate_worker_output_receipt.v1
audit_replicate_frontier_node_proposal.v1
audit_replicate_quarantine_ingest_result.v1
audit_replicate_quarantine_projection.v1
```

The sibling layout is:

```text
RUN_DIR.parent/.<RUN_DIR.name>.audit_replicate_quarantine_v1/
  quarantine_manifest.json
  worker_output_receipts.jsonl
  frontier_node_proposals.jsonl
  payloads/<payload_sha256>.payload
  operations/<operation_id>.json
  finalizations/<operation_id>.json
```

The accepted envelope has exactly:

```text
schema_version
worker_output_id
producer_claim = {producer_id, invocation_id}
run_binding = {
  run_id,
  paper_id,
  profile_schema_version,
  profile_id,
  run_manifest_sha256,
  frontier_definition_anchor_sha256,
  authority_snapshot_sha256
}
payload_class = structured_proposals
proposals
nonclaims
```

The manifest has exactly the schema/version, controller-derived manifest ID,
run basename, run binding, ordered authority snapshot and digest, recursive
run-tree manifest and digest, fixed limits, ordered proposal classes, and
controller nonclaims.

The prepared operation has exactly the schema/version, content-derived
operation ID, manifest/prior-finalization bindings, live binding, payload
bytes/base64/hash/relative path, disposition/rejection codes, exact receipt and
proposal rows, exact pre/post ledger commitments, verified run comparator and
authority-output hashes, one fixed recovery policy, and controller nonclaims.

Receipt rows bind the operation/manifest/history predecessor, live binding,
untrusted producer claim, payload, disposition, rejection codes, ordered
proposal IDs, and nonclaims. Proposal rows bind their receipt, ordered indices,
history predecessor, source JSON pointer, exact typed payload and hash, and
nonclaims. Finalizations bind the exact prepared operation, prior finalization,
payload, post-ledger commitments, verified run/authority outputs,
disposition, and nonclaims.

## Fixed Parameter And Disposition Conformance

Implemented reviewed limits:

```text
maximum_input_bytes=1048576
encoding=UTF-8_strict_no_BOM
maximum_json_nesting_depth=16
maximum_total_json_nodes=4096
maximum_object_members=256_per_object
maximum_array_elements=64_per_array
maximum_proposals=32
maximum_string_utf8_bytes=4096
maximum_title_utf8_bytes=256
maximum_reference_count=16
maximum_reference_utf8_bytes=512
maximum_rejection_reasons=32
maximum_finalized_operations=1024
maximum_quarantine_bytes=1073741824
lock_wait_seconds=30
recovery_attempts_per_invocation=1
identifier_regex=^[a-z][a-z0-9_.-]{0,127}$
file_mode=0600
directory_mode=0700
```

These are reviewed Phase 03A synthetic/local limits, not production defaults.

| Input/operation class | Quarantine history | Proposals | Disposition |
| --- | --- | --- | --- |
| filesystem/encoding/size/JSON resource hazard | none | none | `unsafe_input_rejected_no_write` |
| safe bounded non-JSON or non-object JSON | rejected receipt plus payload | none | `blocked_untyped_worker_output` |
| invalid structured object or binding | rejected receipt plus payload | none | `blocked_invalid_structured_envelope` |
| exact valid envelope | accepted receipt plus payload | exact ordered typed rows | `accepted_quarantined_structured_output` |
| identical finalized retry | no new bytes | no new rows | existing disposition with `idempotent_retry=true` |
| conflicting worker-output ID | none | none | `conflicting_worker_output_id_rejected_no_write` |
| operation/byte capacity exceeded | none | none | `quarantine_capacity_rejected_no_write` |
| two-lock deadline expires | none except permitted lock sidecar semantics | none | `quarantine_lock_timeout_no_write` |
| incomplete or I/O-failed operation | unprojected retained/prepared state only | zero projected | `quarantine_recovery_required` |

Only the three recorded dispositions appear inside operations, receipts, and
finalizations. No-write and recovery-required outcomes do not become accepted
history.

## Run, Profile, Frontier, And Authority Binding

The controller recomputes, rather than trusts, these live commitments under
the shared lock:

```text
run_id
paper_id
profile_schema_version
profile_id
sha256(run_manifest.json)
sha256(frontier_definition_anchor.json)
ordered 12-file authority snapshot and sha256
complete recursive run-tree manifest and sha256
canonical authority-consumer output array and sha256
```

The 12-file authority snapshot is:

```text
run_manifest.json
controller_state.json
frontier_node_ledger.jsonl
frontier_definition_anchor.json
frontier_transition_ledger.jsonl
frontier_migration_ledger.jsonl
controller_state_machine.json
scheduler_progress_ledger.jsonl
scheduler_heartbeat.jsonl
stop_checks.jsonl
protected_actions.json
authorization_records.jsonl
```

The fixed read-only authority probes are run validation, status, frontier
status, scheduler-next inspection, and action checks for every registered
action. Successful generic and explicit-BGS fixtures prove exact pre/post probe
equality. Any later run-tree or authority change invalidates projection; it
does not cause the run to adopt quarantine state.

## Bound-Writer And Lock-Order Proof

The reviewed inventory covers six writer classes: initialization, four legacy
BGS authority refreshers, frontier close, frontier migration, scheduler
operation, and stop append. Public initialization and legacy refreshers now
acquire the same sibling frontier lock once and delegate to private locked
bodies. Existing close/migration/scheduler/stop writers retain one acquisition.

Runtime enforcement allows a bound authority write only when exactly one
matching run lock is held and the lexical relative path is one of the 12 root
authority files or an explicitly inventoried transaction path. Dangling output
symlinks, parent-lock/child-run paths, final-component authority symlinks, and
parent aliases fail before mutation.

The quarantine lock order is fixed:

```text
frontier_mutation_lock
-> quarantine_lock
```

The R1-R4 lock-unification repair sequence closed dangling-symlink mutation,
static inventory blind spots, parent-lock/child-run authorization, indirect
mutation inventory gaps, and final-component symlink aliasing. R4 returned
`AGREE` on aggregate:

```text
76ebf64ae1dc32c94d1cfa476eb9e724f414d8fbf92a49dd45b6e7cbe63d739e
```

## Guarded-Write And Retained-History Evidence

All Phase 03A mutation passes through one `_QuarantineCapability`. It holds
validated directory descriptors, uses fixed single-component names and
`dir_fd`/no-follow operations, forces and verifies exact modes, rejects link
count other than one, and rechecks directory inode identity.

The static audit rejects unrestricted write helpers outside that capability.
The dynamic trace reports only attempted sibling targets; no target is in or
equal to the run tree. Recursive run-tree manifests independently prove
unchanged final bytes, so the result does not infer zero attempted mutation
from equal final bytes alone.

Whole-store projection validates exact manifest, directory/file type and mode,
logical byte count, content-addressed payloads, canonical ledger rows, receipt
and proposal chains, prepared operations, one contiguous finalization chain,
and exact cross-correlations. Every retained payload is reparsed with the same
strict parser used at ingestion and reclassified against the frozen run. Its
derived disposition, rejection reasons, worker-output ID, producer claim, and
exact ordered typed proposal payloads must match the stored operation,
receipt, and proposal rows. Mutation, interior deletion, duplication,
reordering, orphan entries, hard links, unexpected modes, hostile numeric
ledger bytes, and a self-consistent forged interpretation of unchanged payload
bytes produce a blocked projection with zero projected receipts or proposals.

The retained local head is tamper-evident, not rollback-resistant. A coherent
replacement of the complete local manifest/history/payload set, including a
complete consistent suffix deletion, can form a separately valid local
history. Without a trusted external or monotonic head, the controller cannot
choose which coherent history is canonical.

## Synthetic Fixture Manifest

| Fixture | SHA-256 | Expected result | Scientific status |
| --- | --- | --- | --- |
| `tests/fixtures/audit_replicate_phase03a/generic_valid_envelope.json` | `cb7dd8f29f337a756679bf0bb1131b0676069c1a0ed89c99b155ed7dfea6f7e1` | one receipt, ordered `safe_task` and `evidence_gap` proposals after live binding injection | synthetic local fixture only |
| `tests/fixtures/audit_replicate_phase03a/bgs_valid_envelope.json` | `961050cf3b129ea57d143d41bbc6b4c1990cbd64e1dcc863b6f822be2156ff9c` | one receipt and one `candidate_branch` after live binding injection | no BGS claim imported into authority |
| `tests/fixtures/audit_replicate_phase03a/untyped_worker_output.txt` | `f4993ac5b0967b5c5365f0e7e07ea17a48b46b08e141baa5db901b86b0690291` | one rejected receipt, zero proposals | explicitly not worker evidence |

The checked-in structured fixtures deliberately contain an empty
`run_binding`; tests inject the controller-recomputed live binding into a
temporary copy. Checked-in fixture text cannot self-authorize a run.

## Crash, Recovery, Tamper, And Concurrency Matrix

| Case | Observed contract |
| --- | --- |
| bootstrap interrupted at root/directories/ledgers/temp/before-commit/commit | subsequent invocation either cleans only the exact safe partial shape or resumes from one valid manifest; raced destination is never replaced |
| operation interrupted after operation, payload, receipt, proposal, post-run verification, or finalization fsync | operation remains unprojected until exact stored recovery; caller retry fields are ignored |
| per-proposal-row interruption | only the missing exact stored suffix is appended |
| recovery interrupted again | at most one recovery attempt occurs in that invocation; no competing head is created |
| identical concurrent requests | one finalized history; the other returns idempotent reuse |
| distinct concurrent requests | two serialized finalized operations in lock-acquisition order; no fairness claim |
| every bound writer raced with ingest/projection | shared lock serializes the writer or quarantine surface; mixed authority snapshot is not accepted |
| disk-full/write/fsync error | operation remains recovery-required and unprojected; prior projection and run tree remain unchanged |
| exact below/at/above byte cap and operation cap | reviewed boundary disposition; no over-cap competing history |
| retained-store tamper | projection blocked with zero rows |
| finalized self-consistent proposal forgery with unchanged payload | payload reclassification detects the semantic mismatch; projection returns zero receipts, proposals, and finalizations |
| incomplete self-consistent proposal forgery with unchanged payload | recovery refuses the forged stored operation and creates no finalization; projection remains zero-row blocked |
| coherent complete local-history substitution | both coherent histories may validate; canonical choice is explicitly not claimed |

## Proposal-Class Decision Table

| Class | Phase 03A meaning | Forbidden authority effect |
| --- | --- | --- |
| `safe_task` | non-authoritative local task proposal | not a scheduler node |
| `evidence_gap` | missing-evidence hypothesis | not failed evidence or a close veto |
| `protected_action_request` | request requiring independent authority | not authorization |
| `review_pending` | request for later review | not review acceptance |
| `blocker_candidate` | hypothesis requiring independent validation | not `true_blocker` or stop state |
| `candidate_branch` | branch hypothesis with evidence and falsifier | not a frontier definition or scientific truth |

Reserved fields reject the whole structured envelope. Worker IDs, hashes,
producer claims, titles, references, and prose remain untrusted claims.

## Evidence Contract Assessment

| Contract item | Status | Evidence |
| --- | --- | --- |
| finalized sibling receipt and typed proposals | passed locally | generic and explicit-BGS synthetic fixtures |
| zero attempted run-tree mutation | passed locally | capability confinement plus dynamic attempted-target trace |
| byte-identical run tree | passed locally | pre/post recursive manifests across success, rejection, recovery, retry, tamper, and concurrency cases |
| authority-consumer equality | passed locally | both accepted profiles, complete fixed probe array |
| fail-closed hostile input and replay | passed locally | exact boundary, symlink/FIFO/UTF-8/JSON/binding tests |
| retained-head tamper evidence and crash recovery | passed locally after R1 repair | whole-store attacks, exact payload reclassification, and interruption matrix |
| coherent local-history rollback resistance | not established by design | explicit negative-control test and nonclaim |
| worker/scientific validity | not evaluated | no worker or scientific run occurred |
| material implementation review | agreed with local limits | R2 matched exact nine-file aggregate `b5b1f750...` |
| Phase 03B design | agreed design-only | R3 matched exact plan `dfd2c8cc...`; no execution authority |

Primary criterion: `PASSED_WITH_LIMITS_PHASE03B_NOT_AUTHORIZED`.

Veto diagnostics currently pass. Receipt/proposal counts and CLI success were
treated as explanatory only.

## Verification

All Python tests intentionally hid GPU devices with
`CUDA_VISIBLE_DEVICES=-1` before import.

Completed on the frozen implementation candidate:

```text
Phase 03A quarantine suite: 90 passed
Phase 03A lock-unification proof: 20 passed, 284 deselected
full Audit-Replicate lane: 444 passed
restricted CPU-only full repository diagnostic: 1297 passed, 1 skipped,
  4 unrelated AI Junior PI Unix-socket tests failed with sandbox EPERM,
  78 subtests passed
trusted rerun of the exact four sandbox-denied socket tests: 4 passed
trusted CPU-only post-transition full repository suite: 1310 passed,
  78 subtests passed
lane mission-control validator: accepted, zero errors/warnings
broader mission-control validator: accepted, zero errors
Python compileall: passed
JSON parsing: passed
git diff --check: passed
```

Final review disposition:

```text
Phase 03A exact-binding material review: AGREE on b5b1f750...
Phase 03B design-only material review: AGREE on dfd2c8cc...
final mission-control transition validation: passed
final candidate, plan, bundle, and review hash checks: passed
```

## Candidate Binding

Aggregate SHA-256 over lexicographically sorted path-bearing `sha256sum` rows
for the three source files, three test files, and three synthetic fixtures:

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

If any named byte changes, this aggregate and the implementation review no
longer apply.

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `f42a7efd313ef87cdad844c0b7b217cee39828f7` |
| Candidate binding | `b5b1f750609013bc60a60858cb87e2c08328ebf34327ea08671ddb529975d444` |
| Accepted plan | `docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md`, SHA-256 `05a99cf7...` |
| Environment | `/home/chakwong/miniconda3/envs/tfgpu/bin/python3`, `PYTHONPATH=src` |
| CPU/GPU | deliberate CPU-only tests; GPU devices hidden |
| Data version | three synthetic Phase 03A fixtures; accepted V38 fixture remains an inherited regression input |
| Random seeds | N/A, deterministic controller tests |
| Wall time | focused attack cluster `4.09s`; quarantine `29.33s`; final full lane `86.60s`; restricted full repository pre-close diagnostic `166.53s`; trusted four-test attribution `0.03s` |
| Scientific runtime | not run |
| Result | this file |
| Review | Phase 03A R2 `AGREE` on exact aggregate; Phase 03B R3 design-only `AGREE` |

## Changed-File Manifest

Implementation candidate:

- `src/dynaremcp/audit_replicate.py`
- `src/dynaremcp/audit_replicate_quarantine.py`
- `src/dynaremcp/cli.py`
- `tests/test_audit_replicate_cli.py`
- `tests/test_audit_replicate_quarantine.py`
- `tests/test_audit_replicate_mission_control.py`
- `tests/fixtures/audit_replicate_phase03a/generic_valid_envelope.json`
- `tests/fixtures/audit_replicate_phase03a/bgs_valid_envelope.json`
- `tests/fixtures/audit_replicate_phase03a/untyped_worker_output.txt`

Control evidence includes the accepted plan, bound-writer inventory,
lock-unification review, this result, reset memo, implementation review
bundle/record, Phase 03B design-only subplan/review, lane mission control,
validator, execution ledger, and stop handoff. Concurrent AI Junior PI files
are outside this lane and were not edited for this result.

## Three Ledgers

Engineering correctness: local focused and lane regressions pass on the frozen
candidate, and exact-binding material review agrees. The restricted
repository-wide diagnostic had only four sandbox `EPERM` socket failures in
the concurrent AI Junior PI lane; their exact trusted rerun passed, followed by
a trusted post-transition repository suite with `1310 passed` and `78 subtests
passed`. Final post-close regression remains a control-plane verification, not
a new review gate over the frozen implementation bytes.

Numerical or sampler validity: not applicable. No numerical, sampler, GPU, or
scientific run occurred.

Scientific interpretation: no scientific evidence was generated. Synthetic
payload quarantine cannot establish proposal truth, worker quality, or paper
replication capability.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept repaired Phase 03A candidate with limits | focused/lane checks pass; review agrees; broad diagnostic attributed | original semantic-correlation veto repaired and both forgery attacks block | no real-worker or external-head evidence | freeze candidate and stop at Phase 3B authorization decision | worker safety, product readiness |
| Preserve coherent-history nonclaim | not established and not claimed | local chain attacks detected; complete coherent replacement remains possible | no trusted external head | retain explicit limitation; do not add a head implicitly | rollback resistance |
| Keep Phase 03B design-only | plan review agrees | no promotion surface exists | synthetic mechanism is not installed authority | stop for a new exact-hash human decision | Phase 03B execution readiness |

## Post-Run Red Team

Strongest alternative explanation: the capability and adversarial tests prove
the current local Linux implementation against synthetic paths, but an
unmodeled filesystem or kernel behavior, or a future newly spelled mutation
primitive outside the exact AST inventory, could weaken the write-confinement
argument. The runtime descriptor checks and exact authority-write guard reduce
that risk but do not prove portability or product hardening.

What would overturn the engineering conclusion: a reproducible path that
writes inside the run tree, projects an unfinalized/tampered operation, changes
the stored interpretation while retaining different payload semantics,
changes an authority-consumer result while the run bytes remain accepted,
bypasses the two-lock order, overwrites a raced target, or lets a proposal
affect authorization/scheduler/stop state.

Weakest evidence: all ingestion payloads are synthetic or already-existing
local files; no real producer integration, hostile multi-process filesystem
campaign, non-Linux portability check, or trusted rollback head was evaluated.

## Phase 03B Handoff

Design-only subplan:

```text
docs/plans/audit_replicate_v39_phase03b_definition_evolution_and_proposal_promotion_subplan_2026_07_12.md
```

Phase 03B execution is not authorized. Its reviewed final design hash is:

```text
dfd2c8ccd511965f0cb4ba6571ebddef342f3ad99ac85f554fa2f28b1ca25df8
```

That exact hash must be named in a new human Phase 3B implementation/local-
synthetic-execution authorization. Real-run promotion remains an additional
operation-specific authorization boundary.

## Nonclaims

This result does not establish worker execution or safety, trusted producer
provenance, proposal truth, scientific validity, `true_blocker` status,
protected authorization, review acceptance, scheduler relevance, definition
promotion, coherent local-history rollback resistance, real-run promotion
readiness, arbitrary-paper support, product readiness, publication readiness,
or unsupervised autonomy.
