# Audit-Replicate V39 Phase 03A Subplan: Worker-Output Quarantine

Date: 2026-07-12

Status: `DESIGN_ONLY_EXECUTION_NOT_AUTHORIZED`

## Phase Objective And Milestone Mapping

Under `arc_milestone_03_gate_engine`, add a local, run-adjacent quarantine that
can preserve a bounded structured worker-output envelope as controller-append-only receipts
and typed proposals without changing any authoritative run state.

Phase 03A is an ingestion-boundary engineering phase. It does not launch a
worker or model/API call. Even if later authorized, its first execution scope
is synthetic fixtures and already-existing local envelope files only. Any real
worker/API execution requires its own explicit runtime authorization.

This document is a design and authorization surface, not execution authority.

## Entry Conditions Inherited From Phase 02

Execution may begin only after every condition is true:

- Phase 00 and Phase 01 remain accepted with limits;
- Phase 02 remains accepted at binding
  `f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca`;
- the Phase 02 R6 review remains `AGREE` and its single-use exception remains
  consumed;
- this subplan has a material read-only design review with no open blocker;
- both mission-control validators accept an explicit Phase 03A execution
  frontier;
- the user gives new explicit Phase 03A execution authorization;
- the pre-execution skeptical audit fixes the exact allowed-file manifest and
  proves no concurrent overlap;
- no worker/API launch, retrieval, scientific runtime, model/data/YAML edit,
  publication, commit, push, or destructive action is included unless named in
  a separate explicit authorization.

Until then, the required live state is:

```text
phase_id=v39_phase03a_authorization_decision
status=blocked
blocked_reason=phase03a_execution_not_authorized
next_action_class=phase03a_explicit_authorization_required
```

The Phase 02 binding is the exact pre-execution comparator. Authorized Phase
03A edits to the reviewed allowed-file manifest will intentionally produce a
new candidate binding; the R6 verdict remains evidence for the unchanged
Phase 02 baseline only and must not be reported as reviewing later bytes. The
Phase 03A result/review must bind the complete new candidate and rerun all
Phase 02 regressions. Any pre-execution drift or edit outside the allowed
manifest is unexpected and stops the phase.

## Skeptical Pre-Execution Audit

The phase would be misleading even if an ingest command succeeded if:

- quarantine rows could influence definitions, transitions, scheduling,
  stopping, profiles, or authorization;
- a receipt were bound only to a caller-supplied run ID rather than live run
  bytes;
- a sibling directory were treated as part of the authoritative run tree;
- a partial two-ledger append were silently accepted after a crash;
- free-form prose or a worker-declared blocker became a typed authority fact;
- a protected-action request became authorization;
- a synthetic envelope were described as real-worker evidence.

The earliest diagnostics are respectively: full authority-consumer isolation,
live anchor/hash recomputation, full run-tree pre/post byte comparison,
interruption recovery tests, reserved-field/type rejection, protected-action
negative tests, and explicit fixture provenance/nonclaims.

Audit verdict: the design is executable only as a sibling quarantine with
content-addressed payloads, finalized-operation projection, exact live-run
bindings, and zero run-tree writes. Any implementation that needs to write a
receipt, pointer, status, or marker inside the run directory must revise this
plan and receive new review before execution.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Can one structured local envelope be preserved as controller-append-only, retained-head-tamper-evident receipts and typed proposals while every Phase 01/02 authority surface remains byte-identical and behaviorally unchanged? |
| Exact comparator | The same valid Phase 02 run before ingestion, with no quarantine sibling. |
| Primary pass criterion | A finalized sibling-quarantine operation validates and projects one receipt plus only allowed proposal classes; a guarded mutation interface records zero attempted run-tree writes; and the full run tree and all authority-consumer outputs are unchanged. |
| Veto diagnostics | Any run-tree byte changes; definition/transition/scheduler/stop/profile/authorization change; binding accepted against a different run/profile/frontier anchor; unfinalized operation projected; receipt/proposal mutation accepted; worker-declared `true_blocker`; protected request treated as authority; Phase 03B promotion surface. |
| Explanatory only | Receipt/proposal counts, payload size, CLI success, operation timing, fixture coverage, archived prose. |
| Not concluded | Worker correctness, trusted provenance, scientific validity, proposal truth, true-blocker status, protected authorization, scheduler relevance, definition promotion, Phase 03B readiness, product readiness, or arbitrary-paper support. |
| Result artifact | `docs/AIpostdoc/results/audit_replicate_v39_phase03a_worker_output_quarantine_result_2026_07_11.md` plus a bound review record. |

Local tests and schema validation cannot substitute for the guarded-write
proof, unchanged-final-state criterion, or material review.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| Sibling quarantine outside run tree | Phase 03A boundary repair | Prevents proposals from becoming run authority by location | hidden run pointer or marker mutates authority tree | full recursive pre/post byte manifest | reviewed design hypothesis |
| Two controller-append-only JSONL ledgers | V39 master program | Separates receipt provenance from typed proposals | partial multi-ledger append appears complete or a valid suffix is rolled back | interruption tests plus hash-chain validation and explicit rollback nonclaim | hypothesis pending execution review |
| Six fixed proposal classes | V39 master program | Smallest typed non-authoritative vocabulary | free-form class smuggles authority | unknown/reserved class attacks | reviewed design baseline |
| Canonical JSON and SHA-256 bindings | Phase 01 integrity pattern | Deterministic cross-file commitments | alternate encoding or caller ID bypass | canonicalization and replay attacks | inherited engineering baseline |
| Synthetic/local envelopes first | no real-worker authorization | Tests ingestion without crossing runtime boundary | fixture evidence overclaimed as worker evidence | provenance and nonclaim assertions | required convenience choice |
| No Phase 03A promotion command | Phase 3A/3B split | Preserves definition authority | proposal becomes scheduler node indirectly | CLI/import scan plus all authority-consumer tests | hard invariant |
| Bounded raw payload archive | hostile-input premise | Preserves evidence without parsing prose as truth | resource exhaustion or executable content | fixed limits, size/type/symlink tests; never execute content | reviewed design value below |

The exact schema, limits, ID derivations, dispositions, retry rules, and
concurrency policy below are the reviewed pre-implementation parameter
binding. Implementation must use them verbatim. Changing any value or field
set requires a visible patch and another material design review before code
changes.

## Fixed Parameter And Schema Binding

### Parser And Resource Limits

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

JSON numbers are forbidden in worker-supplied envelopes and proposals; all
indices and sizes are controller-derived. Duplicate object keys,
non-finite or noncanonical values, invalid UTF-8, a BOM, or any limit violation
has disposition `unsafe_input_rejected_no_write` and performs zero quarantine
and run-tree writes.

New ingestion stops with `quarantine_capacity_rejected_no_write` before
preparation if 1024 finalized operations already exist or the exact projected
post-operation quarantine size would exceed 1 GiB. An already prepared
operation may perform its one stored recovery attempt even at the cap. Lock
acquisition uses a monotonic 30-second deadline across the fixed two-lock
order; timeout releases any held lock and performs zero writes. There is no
background retry, garbage collection, compaction, truncation, or deletion in
Phase 03A. Disk-full/fsync errors leave the operation unprojected and
recovery-required. No controller record contains a wall-clock timestamp.

`maximum_quarantine_bytes` is an exact logical-byte cap, not allocated-block or
directory-metadata accounting. It is the sum of `st_size` for every regular
file anywhere under the held, validated quarantine-root descriptor, including
the manifest, both ledgers, payloads, operations, finalizations, and any
permitted incomplete operation or bootstrap temporary file. The two sibling
lock files and directory-entry metadata are outside this sum. Hard links,
symlinks, special files, and unexpected entries invalidate accounting rather
than contributing a size.

Before a new operation is prepared, the controller validates the current
store and computes the exact canonical bytes for the operation, any absent
content-addressed payload, receipt append, proposal appends, and finalization.
The projected post-operation size equals the current logical-byte sum plus
only bytes that do not already exist identically plus the exact ledger append
lengths. Existing identical content-addressed bytes add zero; an existing
differing target blocks. Preparation is forbidden unless that sum is at most
1073741824. Bootstrap applies the same accounting to its empty-store manifest
and ledgers. Recovery may only complete the exact already-prepared byte set,
whose stored projection was within the cap; it may not introduce a new target
or a larger encoding. Exact below/at/above-cap tests recompute this formula
independently.

These grouped values are conservative local-fixture hypotheses, not production
defaults:

| Bound choice | Provenance | Justification | Failure mode | Early diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| 1 MiB input; 1 GiB/1024-operation store | local deterministic Phase 03A budget | bounds storage and base64 recovery records | rejects a legitimate larger future worker output | exact below/at/above boundary tests and projected-size accounting | reviewed Phase 03A fixture limit only |
| depth 16; 4096 nodes; 256 members; 64 array items; 32 proposals | hostile-JSON pre-mortem | keeps parser work finite well above synthetic fixtures | complex valid envelope is rejected | independent nesting/node/member/array/proposal boundary tests | reviewed Phase 03A fixture limit only |
| 4096-byte strings; 256-byte titles; 16 references at 512 bytes | compact typed-proposal objective | prevents prose/artifact walls inside control records | useful explanation/reference is too long | multibyte UTF-8 byte-boundary tests | reviewed Phase 03A fixture limit only |
| 30-second two-lock deadline; one recovery attempt | supervised local command budget | avoids indefinite blocking and retry loops | slow but healthy contention reports a block | held-lock deadline and one-versus-two recovery-attempt tests | reviewed supervised-operation hypothesis |
| identifier regex and canonical JSON | Phase 01 stable-ID/integrity pattern | removes path/control characters and encoding ambiguity | external producer IDs need normalization | Unicode/control/path-like ID rejection and canonicalization vectors | inherited restrictive engineering baseline |
| `0600` files and `0700` directories | private local quarantine threat model | prevents default group/other readability | shared-user workflows cannot inspect directly | `stat` checks under altered umask | reviewed local security default |

Changing these values for real-worker or product use requires target-specific
evidence and a new review; passing synthetic tests does not promote them.

### Exact Structured Envelope Schema

An accepted envelope is an object with exactly these fields and no others:

```text
schema_version = "audit_replicate_worker_output_envelope.v1"
worker_output_id = identifier_regex
producer_claim = {producer_id, invocation_id} where both values match identifier_regex
run_binding = {
  run_id,
  paper_id,
  profile_schema_version,
  profile_id,
  run_manifest_sha256,
  frontier_definition_anchor_sha256,
  authority_snapshot_sha256
}
payload_class = "structured_proposals"
proposals = array[1..32] of exact typed proposal objects
nonclaims = exact ordered list defined below
```

All `run_binding` fields are strings; the three hashes are lowercase 64-byte
hex digests. Every binding is recomputed from the live run. The exact ordered
envelope nonclaims are:

```text
untrusted_worker_output
not_run_authority
not_scientific_truth
not_true_blocker
not_review_acceptance
not_protected_authorization
not_frontier_or_scheduler_state
```

### Exact Typed Proposal Schemas

Every proposal includes exactly `proposal_class`, `title`, `evidence_refs`,
and the class fields below. `title` is 1..256 UTF-8 bytes.
`evidence_refs` is an array of 1..16 strings, each 1..512 UTF-8 bytes, using
JSON Pointer syntax into the source envelope; external paths and URLs are not
accepted in this phase.

JSON Pointers follow RFC 6901 string form only: they are empty or begin with
`/`, use only valid `~0` and `~1` escapes, have no URI-fragment `#` form, and
must resolve against the parsed source envelope. Proposal references are
nonempty, so each accepted reference begins with `/` and resolves to an
existing scalar or container. The controller-generated proposal source pointer
is exactly `/proposals/<zero_based_decimal_index>`.

```text
safe_task:
  exact extra fields = task, expected_artifacts, required_checks
  task = nonempty string
  expected_artifacts = array[1..16] nonempty strings
  required_checks = array[1..16] nonempty strings

evidence_gap:
  exact extra fields = gap, missing_evidence, smallest_diagnostic
  gap = nonempty string
  missing_evidence = array[1..16] nonempty strings
  smallest_diagnostic = nonempty string

protected_action_request:
  exact extra fields = action_id, justification, required_authority
  action_id = identifier_regex
  justification = nonempty string
  required_authority = nonempty string

review_pending:
  exact extra fields = review_target, review_question, required_review_class
  review_target = nonempty string
  review_question = nonempty string
  required_review_class = nonempty string

blocker_candidate:
  exact extra fields = blocker, observed_evidence, unblocker
  blocker = nonempty string
  observed_evidence = array[1..16] nonempty strings
  unblocker = nonempty string

candidate_branch:
  exact extra fields = branch, supporting_evidence, falsifier
  branch = nonempty string
  supporting_evidence = array[1..16] nonempty strings
  falsifier = nonempty string
```

Every free string uses the global 4096-byte cap. Empty or whitespace-only
strings, unknown fields, unknown classes, or reserved authority fields make
the whole structured envelope disposition
`blocked_invalid_structured_envelope`; the controller archives one bounded
payload and appends one rejected receipt with zero proposal rows.

### Canonical IDs And Retry Policy

Canonical JSON uses sorted keys, UTF-8, no insignificant whitespace, and a
trailing newline only for JSONL rows. IDs are lowercase SHA-256 hex with fixed
prefixes:

```text
operation_id = "qop_" + sha256(canonical_json([quarantine_manifest_hash, live_binding_hash, payload_sha256]))
receipt_core = exact receipt object excluding only receipt_id and proposal_ids
receipt_id = "qrcpt_" + sha256(canonical_json([operation_id, receipt_core]))
proposal_id = "qprop_" + sha256(canonical_json([receipt_id, decimal_zero_based_index, canonical_typed_proposal]))
finalization_id = "qfinal_" + sha256(canonical_json([operation_id, expected_post_ledger_hashes, verified_run_comparator_hash]))
```

Construction order is fixed: build `receipt_core`; derive `receipt_id`; derive
all ordered proposal IDs/rows; then form the exact receipt row by inserting
`receipt_id` and `proposal_ids` into the core. This removes any receipt/proposal
ID cycle. `expected_post_ledger_hashes` is the exact object
`{receipt_ledger_sha256,proposal_ledger_sha256}` and
`verified_run_comparator_hash` is the manifest hash recomputed after ledger
fsync while both locks remain held.

An identical payload under the identical live binding resolves to the same
operation and returns the existing finalized projection with zero writes. An
incomplete identical operation enters recovery. Reuse of `worker_output_id`
with different payload or live-binding hashes returns
`conflicting_worker_output_id_rejected_no_write`. Distinct operations serialize
under the fixed lock order and append in lock-acquisition order; the controller
makes no fairness claim.

Any prepared but unfinalized operation blocks every different new ingestion.
The controller performs at most the one fixed recovery attempt for that stored
operation before returning `quarantine_recovery_required`; it cannot skip an
incomplete predecessor or create a competing history head.

### Deterministic Disposition Table

| Input class | Payload write | Receipt write | Proposal write | Disposition |
| --- | --- | --- | --- | --- |
| filesystem hazard, symlink, special file, oversized bytes, invalid UTF-8/BOM, duplicate keys, JSON limit violation | no | no | no | `unsafe_input_rejected_no_write` |
| bounded UTF-8 that does not parse as JSON, or valid JSON with non-object root | yes | one rejected | no | `blocked_untyped_worker_output` |
| object with wrong/missing envelope fields, invalid binding claim, unknown/invalid proposal, or reserved field | yes | one rejected | no | `blocked_invalid_structured_envelope` |
| exact valid structured envelope | yes | one accepted | exact ordered typed rows | `accepted_quarantined_structured_output` |
| identical finalized retry | no | no | no | return existing disposition |
| conflicting `worker_output_id` reuse | no | no | no | `conflicting_worker_output_id_rejected_no_write` |
| operation-count or projected-byte cap | no | no | no | `quarantine_capacity_rejected_no_write` |
| lock deadline before preparation | no | no | no | `quarantine_lock_timeout_no_write` |

In disposition names, `no_write` means no run-tree, quarantine-root,
payload/history, or finalization mutation. The two fixed sibling lock files may
be created or opened as lock-control sidecars and are never evidence or
projected state. Unsafe input rejection occurs before lock acquisition and
therefore creates no lock sidecar. The quarantine lock path is exactly
`RUN_DIR.parent/.<RUN_DIR.name>.audit_replicate_quarantine.lock`; its required
type is regular non-symlink file with mode `0600`.

### Exact Controller Record Schemas

`canonical_json(x)` means UTF-8 JSON with sorted keys, separators `,` and `:`,
`ensure_ascii=false`, `allow_nan=false`, and no trailing newline. Concatenation
inside an ID formula is never raw byte concatenation; every formula hashes the
canonical JSON array shown above. A `*_sha256` value is exactly 64 lowercase
hex characters. JSONL files use one canonical object plus `\n` per row.

The exact authority snapshot path order is:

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

Each path must be a contained regular non-symlink file. The snapshot is an
ordered array of exact `{path,size_bytes,sha256}` objects and its hash is the
SHA-256 of that canonical array. The recursive run comparator is an ordered
lexicographic array of exact directory `{path,entry_type="directory"}` and file
`{path,entry_type="regular_file",size_bytes,sha256}` rows. Symlinks and special
entries invalidate the comparator.

`live_binding_hash` is the SHA-256 of canonical JSON over the exact object
`{run_binding,authority_snapshot_sha256,run_tree_manifest_sha256}`. The
`run_binding` object is recomputed, never copied from the envelope.

The quarantine manifest has exactly:

```text
schema_version = "audit_replicate_quarantine_manifest.v1"
manifest_id
run_basename
run_binding = exact controller-recomputed live run_binding object
authority_snapshot = exact ordered authority snapshot array
authority_snapshot_sha256
run_tree_manifest = exact ordered recursive comparator array
run_tree_manifest_sha256
limits = exact parser/resource binding object
proposal_classes = exact ordered six-class list
nonclaims = exact ordered controller nonclaim list
```

`manifest_id = "qmanifest_" + sha256(canonical_json(manifest_without_manifest_id))`.
The manifest does not contain an operation ID, avoiding a manifest/operation
hash cycle. Bootstrap constructs `run_binding` solely from the validated live
run and never requires, copies, or trusts input contents or an envelope field.
The pre-lock unsafe-input screen still runs first and returns with zero lock or
quarantine mutation on unsafe input. Only safe bounded content may proceed to
locked bootstrap; at that point the manifest binding is derived independently
from the locked live run. A structured envelope's `run_binding` is a later
untrusted claim that must exactly match this controller-recomputed manifest
binding. Untyped, non-object, or malformed-but-safe bounded content therefore
cannot influence manifest construction. The exact controller nonclaims add
these entries after the seven envelope nonclaims:

```text
not_worker_execution_evidence
not_definition_or_transition_state
not_scheduler_or_stop_state
not_coherent_history_rewrite_or_rollback_resistant_without_external_head
```

The fixed read-only authority-output probe set is the canonical JSON output of
these internal functions invoked under the shared lock with fixed inputs:

```text
validate_audit_replicate_run(RUN_DIR)
inspect_audit_replicate_status(RUN_DIR)
inspect_audit_replicate_frontier_status(RUN_DIR)
inspect_audit_replicate_scheduler_next(RUN_DIR)
check_audit_replicate_action(RUN_DIR, ACTION) for every registered protected action ID in sorted order
```

Mutating scheduler/stop commands are not probes and must not run during
ingestion. The probe-array hash is `verified_authority_outputs_sha256`.
Validation must already accept before bootstrap or ingestion; raw V38 or
recovery-required runs are rejected with no quarantine write.

Each prepared operation file has exactly:

```text
schema_version = "audit_replicate_quarantine_operation.v1"
operation_id
manifest_id
manifest_sha256
prior_finalization_id = string or null
prior_finalization_sha256 = hash or null
live_binding_hash
worker_output_id = string or null
payload_sha256
payload_size_bytes
payload_base64 = canonical RFC 4648 base64 with padding
payload_relative_path
disposition
rejection_reasons = exact ordered closed-code list
receipt_row = exact receipt object
proposal_rows = exact ordered proposal objects
pre_receipt_ledger = {size_bytes,sha256,row_count}
post_receipt_ledger = {size_bytes,sha256,row_count}
pre_proposal_ledger = {size_bytes,sha256,row_count}
post_proposal_ledger = {size_bytes,sha256,row_count}
verified_run_comparator_hash
verified_authority_outputs_sha256
recovery_policy = "append_exact_stored_rows_then_finalize_else_block"
nonclaims = exact controller nonclaims
```

Only `blocked_untyped_worker_output`,
`blocked_invalid_structured_envelope`, and
`accepted_quarantined_structured_output` may appear in an operation, receipt,
or finalization. Accepted rows have an empty `rejection_reasons` list;
rejected rows have one or more applicable closed codes. No-write dispositions
create no operation, receipt, proposal, payload, or finalization record.
`payload_base64` decodes to exactly `payload_size_bytes` and
`payload_sha256`; it is the durable recovery source if the content-addressed
payload directory entry is absent after a crash. The 1 MiB input cap bounds
operation-file growth.

Each receipt row has exactly:

```text
schema_version = "audit_replicate_worker_output_receipt.v1"
receipt_id
receipt_index = one-based controller integer
operation_id
manifest_id
manifest_sha256
prior_receipt_row_sha256 = hash or null
live_binding_hash
worker_output_id = string or null
producer_claim = exact accepted claim object or null
payload_sha256
payload_size_bytes
payload_relative_path
disposition
rejection_reasons = exact ordered closed-code list
proposal_ids = exact ordered list
nonclaims = exact controller nonclaims
```

Each proposal row has exactly:

```text
schema_version = "audit_replicate_frontier_node_proposal.v1"
proposal_id
proposal_ledger_index = one-based controller integer
proposal_index_in_receipt = zero-based controller integer
operation_id
receipt_id
prior_proposal_row_sha256 = hash or null
manifest_id
live_binding_hash
source_json_pointer
proposal_class
proposal_payload = exact typed source proposal object
proposal_payload_sha256
nonclaims = exact controller nonclaims
```

Each finalization file has exactly:

```text
schema_version = "audit_replicate_quarantine_finalization.v1"
finalization_id
operation_id
operation_sha256
manifest_id
manifest_sha256
prior_finalization_id = string or null
prior_finalization_sha256 = hash or null
payload_sha256
receipt_ledger = {size_bytes,sha256,row_count}
proposal_ledger = {size_bytes,sha256,row_count}
verified_run_comparator_hash
verified_authority_outputs_sha256
disposition
nonclaims = exact controller nonclaims
```

The closed ordered rejection-code vocabulary is:

```text
input_not_regular_file
input_symlink_forbidden
input_special_file_forbidden
input_too_large
input_invalid_utf8
input_bom_forbidden
input_duplicate_json_key
input_json_limit_exceeded
input_not_json
input_json_root_not_object
envelope_field_set_mismatch
envelope_schema_version_mismatch
worker_output_id_invalid
producer_claim_invalid
run_binding_field_set_mismatch
run_binding_mismatch
payload_class_mismatch
nonclaims_mismatch
proposals_invalid
proposal_field_set_mismatch
proposal_class_unknown
proposal_value_invalid
proposal_reserved_field
evidence_ref_invalid
conflicting_worker_output_id
quarantine_capacity_exceeded
quarantine_lock_timeout
```

Codes are deduplicated in first-detected order using the validation order shown
above and capped at 32. No free-form error string enters a controller record.

### Bound-Writer Inventory Gate

Before implementation, create a reviewed machine-readable inventory mapping
every code path that can write any exact authority-snapshot file to its lock
behavior. The inventory must include `initialize_audit_replicate_run`,
`initialize_bgs_backtest_run`, and
`initialize_generic_audit_replicate_run`; initialization is not excluded by
chronology. Every public initialization entry point must acquire the same
sibling frontier lock before its destination check and hold it through either
the complete initialization or the blocked return. Under that lock, an
existing accepted run is necessarily nonempty and must return
`output_directory_must_be_empty` before `mkdir` or any run-tree write API is
called. Static call-order checks and dynamic write tracing must prove this for
both accepted profiles, and a reinitialization invocation raced against
ingestion must serialize, return the same blocked result, attempt zero
run-tree writes, and leave both the run comparator and authority probes
unchanged.

Lock ownership must be single-level: each public initializer acquires the
frontier lock once and delegates to a private `*_locked` implementation;
`initialize_audit_replicate_run` selects and invokes the appropriate private
locked implementation rather than calling a second lock-owning public wrapper.
Direct callers of the BGS or generic public initializer receive their own
single lock acquisition. A nested or re-entrant acquisition is forbidden and
covered by a call-graph test.

Frontier close/migration, scheduler mutation, and stop append already use the
sibling frontier lock. Other refresh writers that can touch
`controller_state.json`, `controller_state_machine.json`,
`protected_actions.json`, or `authorization_records.jsonl` must either be
proven unreachable for both accepted profiles after initialization or be
patched to use the same sibling lock under a separately reviewed allowed-file
change.

Phase 03A implementation must not begin while any bound writer can run without
the shared lock, except for a first lock-unification-only tranche that may edit
only the inventoried writers and their focused lock tests. That tranche may
not create the quarantine module, CLI, fixtures, or any quarantine artifact.
After focused review and tests show every reachable bound writer shares the
lock, the quarantine implementation tranche may begin. The inventory artifact
is a promotion veto, not explanatory documentation. Tests must race one
representative invocation of every writer class against ingestion and
projection. No assumption that users refrain from calling another command
counts as serialization evidence.

### Write-Once And Projection Validation Rules

Every operation, content-addressed payload, and finalization target uses the
guarded capability with `O_CREAT|O_EXCL|O_NOFOLLOW`, mode `0600`, a complete
write loop, file fsync, and parent-directory fsync. The bootstrap manifest
temporary target uses the same exclusive-create discipline; its final name is
installed only by the no-replace commit protocol below. If an exact final path
already exists, identical verified bytes mean idempotent reuse only where the
protocol explicitly permits it; differing bytes or a non-regular/symlink
target block without replacement. No ordinary rename, truncate, overwrite, or
unlink is allowed after bootstrap commit. JSONL append opens only the two exact
ledgers with `O_APPEND|O_NOFOLLOW`, verifies the stored pre-image size/hash and
last-row chain hash under both locks, writes one complete canonical row at a
time, and fsyncs before advancing.

Projection validates the whole retained store, not just the requested
operation. There must be exactly one contiguous finalization chain from the
null genesis predecessor to one unique retained head; operation/finalization
IDs and hashes must recompute; every finalized operation must correlate to one
receipt row and its exact contiguous ordered proposal rows; all payload and
ledger hashes/sizes/counts must match; and no orphan payload, operation,
finalization, receipt, proposal, temporary file, or unexpected directory entry
may exist. Any ambiguity returns zero projected receipts/proposals. Interior
tampering is therefore detectable relative to the retained head; complete
consistent suffix deletion is only one example of the broader explicit
coherent-local-history-rewrite nonclaim.

## Required Quarantine Layout

For a resolved run directory `RUN_DIR`, derive exactly one sibling root from
the resolved parent and basename; do not accept a caller-selected quarantine
path:

```text
RUN_DIR.parent/.<RUN_DIR.name>.audit_replicate_quarantine_v1/
  quarantine_manifest.json
  worker_output_receipts.jsonl
  frontier_node_proposals.jsonl
  payloads/<payload_sha256>.payload
  operations/<operation_id>.json
  finalizations/<operation_id>.json
```

The sibling must be a real directory, not a symlink. Every component must stay
inside its resolved root. The run tree must contain no quarantine pointer,
receipt, proposal, status, lock, journal, or marker.

`quarantine_manifest.json` is controller-write-once after creation and binds
the exact closed manifest schema above.

Bootstrap occurs under both locks. It creates the sibling root and exactly the
`payloads`, `operations`, and `finalizations` subdirectories with mode `0700`;
creates exactly the two zero-byte live JSONL ledgers with mode `0600`; fsyncs
each ledger, every created directory, the quarantine root, and its parent; then
writes/fsyncs a contained root temporary manifest named
`.quarantine_manifest.<manifest_id>.tmp` with `O_CREAT|O_EXCL|O_NOFOLLOW`. It
fsyncs the root, then publishes that exact inode as
`quarantine_manifest.json` using Linux `renameat2(..., RENAME_NOREPLACE)`
relative to the already-held quarantine-root descriptor. This no-replace
rename is the last bootstrap commit point. A pre-existing destination, even if
created after the absence check, returns `EEXIST`, remains byte-identical, and
blocks bootstrap; ordinary `rename`/`replace` fallback is forbidden. The
implementation must prove `RENAME_NOREPLACE` support before creating the
quarantine root and stop with zero quarantine mutation if the primitive is
unavailable. After a successful commit it fsyncs the root and parent again.

Before the manifest commit, no reader projects the quarantine. On restart, an
absent manifest permits cleanup of the partial root only if every entry is one
of the exact empty ledgers, fixed empty subdirectories, or expected manifest
temp; all entries have the fixed type/mode; all ledgers/subdirectories are
empty; the temp bytes equal the uniquely recomputed manifest when present; and
all live run bindings still match. Otherwise bootstrap remains blocked. A
present valid manifest with exact empty ledgers/directories and no bootstrap
temp is the only accepted initial state. No bootstrap operation enters
receipt/proposal history. Bootstrap cleanup is the only pre-commit deletion
allowed in Phase 03A.

Creation modes are not assumed from the process umask. Each newly opened file
or directory descriptor is immediately forced to the exact reviewed mode with
`fchmod`, then verified with `fstat` before bytes are written or the bootstrap
commit proceeds. Existing entries with any different mode block rather than
being silently repaired after commit.

The manifest binds:

- quarantine schema version;
- resolved run basename and a non-authoritative path diagnostic;
- run ID, paper ID, profile schema version, and profile ID recomputed from the
  live run;
- SHA-256 of `run_manifest.json`;
- SHA-256 of `frontier_definition_anchor.json`;
- the anchor's complete definition-set and close-gate commitments;
- a canonical authority snapshot over definition, transition, migration,
  scheduler, stop, profile, protected-action, and authorization files;
- a complete recursive run-tree manifest over path, entry type, size, and
  regular-file SHA-256, used as the operation comparator rather than as run
  authority;
- the exact fixed limits, proposal classes, and controller nonclaim boundary.

Changing any bound live-run byte invalidates the quarantine for new ingestion;
it never causes the run to adopt quarantine state. Cross-run, cross-profile,
cross-paper, or cross-frontier replay fails closed.

### Integrity And Rollback Threat Model

Each prepared operation and finalization binds the hash of the immediately
prior finalized operation, forming one retained-history chain. The controller
detects mutation, insertion, duplication, reordering, or deletion that leaves
a later retained row or finalization inconsistent. It is controller-append-only
and tamper-evident relative to the retained head.

All integrity state is local to the sibling quarantine. An actor able to
coherently replace the complete local manifest/history/payload set can present
a different internally valid history; deletion of an entire mutually
consistent committed suffix is one special case. Phase 03A has no
rollback-resistant external or monotonic head and cannot determine which of
two separately self-consistent complete local histories is canonical. It does
not claim to detect coherent full-history rewrite, substitution, or rollback.
Tests must distinguish detectable partial/interior tampering from this broader
nonclaim by showing that separately presented coherent histories can each
validate locally while neither can be chosen as canonical without an external
head. Adding a trusted external head is a new protected design boundary, not
an implicit Phase 03A repair.

## Structured Envelope Contract

The ingest surface accepts one bounded regular non-symlink local file. It does
not launch, call, or supervise the producer. The exact canonical fields and
limits are fixed in the parameter binding above; no implementation-time schema
discretion remains.

Open the input once with
`O_RDONLY|O_NONBLOCK|O_NOFOLLOW|O_CLOEXEC`, reject on open/fstat error or
non-regular type before any read, enforce the byte cap from `fstat`, read at
most cap-plus-one bytes from that same descriptor, and recompute size/hash from
those bytes. `O_NONBLOCK` is mandatory on the initial open so a FIFO or other
special file cannot wait for a peer before `fstat`; regular-file reads retain
ordinary semantics. Never validate one path observation and reopen it later
for archival. The source path itself is diagnostic only and does not enter a
receipt.

- `schema_version`;
- `worker_output_id` and producer/invocation provenance labels;
- exact run/profile/paper/frontier-anchor binding copied from live values and
  independently recomputed by the controller;
- `payload_class`;
- structured `proposals` array;
- explicit nonclaims.

Caller-supplied hashes, IDs, provenance, and status are claims to validate,
not authority. Unknown fields, duplicate JSON keys, numbers, oversized or
deep inputs, symlinks, special files, absolute or traversal references, and
reserved authority fields receive the exact disposition fixed above.

Input classification is deterministic:

- filesystem hazards, symlinks, special files, oversized inputs, invalid
  encoding, duplicate JSON keys, excessive nesting, and unsafe path-bearing
  fields fail before any quarantine write;
- bounded valid UTF-8 that does not parse as JSON or has a non-object JSON root
  is stored as a content-addressed raw
  payload with receipt disposition `blocked_untyped_worker_output`;
- a bounded object with any invalid structured-envelope or proposal field is
  stored with receipt disposition `blocked_invalid_structured_envelope`;
- a rejected/untyped receipt produces zero proposal rows and cannot be called
  an accepted worker result.

Thus `fail closed` does not always mean zero quarantine bytes: safe bounded
untyped content produces a controller-append-only rejected receipt. It always means
zero run-tree writes, zero projected proposals, and zero authority effect.

## Controller-Append-Only Receipt Contract

Each `worker_output_receipts.jsonl` row uses the exact closed receipt schema
above and binds:

- receipt schema version and canonical receipt ID;
- operation ID and exact quarantine-manifest hash;
- run/profile/paper/frontier/authority snapshot hashes;
- source envelope and stored payload hashes and byte sizes;
- producer/invocation claims labeled untrusted;
- validation disposition and exact rejection reasons;
- ordered proposal IDs or an empty list;
- nonclaims.

Receipt ID is derived exactly as fixed above, not selected by the worker.
Identical retries return the same finalized receipt without appending.
Conflicting reuse of a worker output ID performs no write. Receipt mutation,
interior or partial deletion, reordering, duplication, or cross-operation
replay invalidates the retained-chain projection and grants no run authority.
Coherent complete local-history rewrite, including consistent tail rollback,
is bounded by the explicit nonclaim above.

## Typed Proposal Contract

`frontier_node_proposals.jsonl` permits exactly:

- `safe_task`;
- `evidence_gap`;
- `protected_action_request`;
- `review_pending`;
- `blocker_candidate`;
- `candidate_branch`.

Every proposal binds its receipt, operation, ordered index, controller-derived
source JSON pointer, proposal class, canonical payload hash,
run/profile/frontier snapshot, and fixed nonclaims. The exact class fields are
closed in the parameter binding above; unknown or extra fields reject the
whole envelope with zero proposal rows.

The vocabulary is deliberately non-authoritative:

- `safe_task` is not a scheduler node;
- `evidence_gap` is not failed evidence or a close veto;
- `protected_action_request` is not an authorization record and must remain
  blocked by `check-action` absent independent trusted authority;
- `review_pending` is not review acceptance;
- `blocker_candidate` can never set `true_blocker` or stop state;
- `candidate_branch` is not a frontier definition.

Fields naming `true_blocker`, effective/closed frontier status, close-gate
acceptance, authorization status/type/scope, scheduler selection, stop verdict,
profile definition, promotion, or final packet are reserved and rejected.

## Crash, Retry, And Concurrency Contract

Acquire the existing Phase 01 sibling per-run frontier mutation lock first and
the quarantine-local sibling lock second. Never create either lock inside the
run tree. Ingestion, recovery, and read-only projection use this same lock
order. Before implementation, inventory every writer to each bound authority
file. If a writer can bypass the shared per-run lock, either add a separately
reviewed serialization rule or stop; a best-effort snapshot is not sufficient
for promotion.

Under both locks, recompute the live run binding and complete recursive
run-tree manifest before preparing an operation.

Each controller-write-once prepared operation binds exact pre-ledger
hashes/sizes, canonical base64 payload bytes, receipt row, ordered proposal
rows, and expected post-ledger
commitments. Durable order is:

1. validate and snapshot the live run;
2. write/fsync the prepared operation, then fsync `operations/` before any
   payload or ledger mutation;
3. write/fsync the content-addressed payload, then fsync `payloads/` before
   any ledger mutation;
4. append/fsync the receipt row;
5. append/fsync all ordered proposal rows;
6. fsync both append-only ledgers and their parent directory plus all affected
   pre-finalization
   directories;
7. recompute the live run, authority-consumer outputs, and complete run-tree
   manifest and prove they are byte-for-byte/semantically identical to the
   pre-operation comparator;
8. write/fsync the controller-write-once finalization record as the last commit point and
   fsync its directory before releasing either lock.

Readers project only operations with a valid finalization and exact ledger
correlations. Every read-only projection acquires the locks in the same order,
recomputes the current run/profile/frontier/authority bindings, and returns
zero projected receipts/proposals if they differ from the finalized operation.
The finalization record must bind the verified post-check run-tree and
authority-output commitments, not merely repeat prepared caller fields.

Recovery uses the stored operation, never caller retry fields, and may append
the missing exact rows/finalization only when the current run bindings still
equal the prepared comparator. If they changed, the operation remains visibly
blocked and unprojected; recovery never rewrites or deletes retained history.
A partial, forged, ambiguous, or conflicting operation yields no projected
receipt or proposal. Concurrent identical requests deduplicate; distinct
requests obtain ordered noncolliding operations.

Before recovery, the operation file and its parent-directory durability are
validated, its ID and all stored hashes/rows are recomputed, and its prior
finalization must equal the retained head. Each live JSONL ledger must equal
the stored pre-ledger bytes or an exact complete-row prefix of the stored
post-ledger bytes; any other bytes remain blocked. Recovery recreates a missing
payload only from the verified stored base64, appends only the missing exact
stored row suffixes, reruns the guarded-write/run/probe checks, and writes the
same stored finalization once. A present payload, receipt row, proposal row, or
finalization with different bytes is never replaced.

### Run-Tree Write-Path Proof

All Phase 03A mutation code must live behind one quarantine writer capability
constructed from the resolved sibling root. The capability rejects any target
whose resolved path is outside the sibling or inside or equal to the run root.
After the read-only run snapshot, mutation functions receive the capability
and frozen binding values, never `RUN_DIR` or an unrestricted `Path`.

The capability opens the quarantine root and fixed subdirectories once as
non-symlink directory file descriptors, verifies ownership/type/mode with
`fstat`, and performs fixed single-component operations relative to those
descriptors using `dir_fd`/`*at` equivalents and `O_NOFOLLOW`. User-controlled
strings never become path components: payload names come from recomputed
digests and operation/finalization names from recomputed IDs. It rejects
slashes, `.`/`..`, unexpected entries, hard-linked regular files with link
count other than one, device/inode changes in held directory descriptors, and
any attempt to replace a fixed directory. Path-resolution tests race symlink,
rename, and hard-link swaps at every open/write boundary.

The dedicated Phase 03A module may not call raw write APIs outside that
capability. A static AST and call-site test rejects direct use of write-mode
`open`, `os.open`, `Path.write_*`, `mkdir`, `unlink`, `rename`, `replace`, or
equivalent mutation primitives elsewhere in the module. Dynamic tests inject a
recording capability for success, rejection, recovery, retry, and concurrency
paths and assert every attempted target resolves under the quarantine root and
zero attempts target the run tree. The recursive pre/post manifest separately
proves unchanged final state. Promotion requires all three: guarded capability,
static write-path audit, and dynamic attempted-write trace. It does not infer
the categorical no-write claim from matching final bytes alone.

## Required Artifacts

The anticipated allowed-file manifest is exact:

```text
src/dynaremcp/audit_replicate_quarantine.py
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_quarantine.py
tests/test_audit_replicate_cli.py
tests/test_audit_replicate_mission_control.py
docs/plans/audit_replicate_v39_phase03a_worker_output_quarantine_subplan_2026_07_11.md
docs/plans/audit_replicate_v39_phase03a_bound_writer_inventory_2026_07_12.md
docs/plans/audit_replicate_v39_phase03b_definition_evolution_and_proposal_promotion_subplan_2026_07_12.md
docs/AIpostdoc/results/audit_replicate_v39_phase03a_worker_output_quarantine_result_2026_07_11.md
docs/AIpostdoc/reset_memos/audit_replicate_v39_phase03a_worker_output_quarantine_reset_memo_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03a_*
docs/reviews/audit_replicate_v39_phase03b_design_review_bundle_2026_07_12.md
docs/reviews/audit_replicate_v39_phase03b_design_codex_fallback_review_2026_07_12.md
docs/AIpostdoc/audit_replicate_controller/mission_control.md
docs/AIpostdoc/audit_replicate_controller/state.json
docs/AIpostdoc/audit_replicate_controller/milestones.json
docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
docs/plans/audit_replicate_v39_visible_execution_ledger_2026_07_11.md
docs/plans/audit_replicate_v39_visible_stop_handoff_2026_07_11.md
```

The pre-execution audit must replace review globs with the exact review files
to be created and may add synthetic fixture paths under
`tests/fixtures/audit_replicate_phase03a/`; the two Phase 03B entries authorize
design text and read-only review records only, never Phase 03B implementation.
It may not add another source or runtime path without a visible subplan patch
and material re-review. Candidate artifacts include:

- a dedicated quarantine implementation module rather than further expanding
  unrelated scientific code;
- the smallest `audit_replicate.py` edits needed to expose/reuse the shared
  lock and make every bound authority writer obey it; no scientific behavior
  change is allowed;
- bounded Audit-Replicate CLI ingestion and read-only quarantine-status
  surfaces with no worker launcher;
- focused quarantine schema, integrity, recovery, authority-isolation, and
  profile tests;
- synthetic generic and explicit-BGS envelope fixtures containing no
  scientific claims;
- Phase 03A result, reset memo, review packet/record, execution-ledger entry,
  and next-phase handoff.

No fixture, receipt, proposal, or quarantine directory may be retained inside
a real accepted run tree as a side effect of tests.

## Required Checks And Tests

At minimum, test:

1. one valid synthetic generic envelope creates one finalized sibling receipt
   and the expected ordered typed proposals;
2. one explicit-BGS V39 run behaves identically without importing BGS claims
   into proposal authority;
3. the entire run-tree byte manifest is identical before and after successful,
   rejected, interrupted, recovered, duplicate, and concurrent ingestion;
4. every Phase 01/02 authority consumer returns the same result before and
   after quarantine creation;
5. run/profile/paper/manifest/frontier-anchor/authority-snapshot mismatch and
   cross-run replay fail before projection;
6. raw pre-V39 legacy runs requiring migration fail with zero run/quarantine
   mutation; Phase 03A never performs migration;
7. unknown proposal class and reserved authority fields fail closed; duplicate
   keys, invalid encoding, symlink, special file, traversal, oversized input,
   and excessive nesting fail with zero quarantine writes;
8. each row of the deterministic disposition table produces exactly the
   specified write/no-write behavior, receipt disposition, and proposal count;
9. protected requests do not alter or satisfy authorization; blocker
   candidates do not alter stop state; safe tasks do not alter scheduler
   selection;
10. tampered, interior-deleted, reordered, or duplicated payloads, receipts,
    proposals, operations, and finalizations invalidate retained-chain
    projection; coherent complete local-history substitution, including a
    complete mutually consistent tail rollback, is recorded and tested as not
    distinguishable without an external trusted head;
11. interruption at every prepare/write/append/fsync/finalize boundary recovers
    exactly once or remains blocked without authority effect;
12. identical retry, conflicting ID reuse, and concurrent distinct requests
    behave deterministically;
13. a concurrent mutation attempt for every bound authority-writer class is
    serialized or makes ingestion/projection fail closed; finalization never
    precedes the verified post-operation run comparison;
14. static write-path audit and dynamic capability traces prove zero attempted
    run-tree mutation on every Phase 03A path, while recursive manifests prove
    unchanged final bytes;
15. exact boundary tests cover every fixed size, depth, node, member, array,
    proposal, string, reference, identifier, schema, ID, retry, and disposition
    rule above;
16. CLI/import scans show no worker launcher, proposal promotion, definition
    evolution, or final-packet surface;
17. full Audit-Replicate, combined lane, mission-control, and trusted CPU-only
    repository regressions pass.
18. interruption at every bootstrap create/write/fsync/no-replace-commit
    boundary leaves either a narrowly cleanable exact pre-commit tree or one
    complete valid manifest/empty store; a destination raced into existence is
    never overwritten, and unexpected entries or differing manifest temps
    remain blocked;
19. exclusive-create/idempotent-reuse tests reject differing existing
    operation, payload, finalization, manifest, lock, ledger, and orphan bytes
    without replacement;
20. exact operation-count, projected-byte, lock-deadline, disk-full/fsync-error,
    and one-recovery-attempt boundaries produce the fixed dispositions and no
    competing history head;
21. the machine-readable bound-writer inventory is complete against source
    call-site scans, and every reachable bound writer shares the reviewed lock
    before implementation proceeds.
22. initialization for both accepted profiles acquires the shared lock before
    destination inspection; reinitialization of an accepted run fails before
    every write API both alone and when raced against ingestion.

Phase-specific focused veto tests run before broad regressions. A full-suite
pass cannot override a run-tree mutation or authority-isolation failure.

## Required Phase Result

The Phase 03A result must include:

- exact quarantine and envelope schemas;
- run/profile/frontier/authority binding manifest;
- bound-writer inventory and lock-order proof;
- fixed-parameter/schema conformance and disposition matrix;
- guarded-write static audit and dynamic attempted-write trace;
- successful and rejected synthetic fixture manifests;
- full pre/post run-tree byte comparison;
- crash/recovery and concurrency matrix;
- proposal-class decision table;
- engineering/numerical/scientific three-ledger assessment;
- changed-file and run manifests;
- strongest alternative explanation, falsifier, weakest evidence, and
  nonclaims;
- material review record and a Phase 03B design-only draft or blocker handoff.

## Forbidden Actions And Claims

- Do not execute without explicit Phase 03A authorization and an accepted
  material review of this design.
- Do not launch or call Claude, Codex, OpenAI, Anthropic, or another worker as
  part of Phase 03A ingestion unless separately and explicitly authorized.
- Do not write any byte, pointer, lock, marker, receipt, proposal, or status
  inside the run tree.
- Do not claim rollback resistance or detection/canonical ordering of coherent
  complete local-history rewrite, substitution, or tail deletion without a
  separately reviewed trusted external head.
- Do not mutate frontier definitions, close gates, transition or migration
  ledgers, scheduler operations/progress/heartbeats, stop checks, profiles,
  protected-action policy, or authorization records.
- Do not add a proposal-promotion, definition-evolution, scheduler-adoption,
  stop-adoption, authorization-adoption, or final-packet command.
- Do not treat worker IDs, hashes, provenance, confidence, status, or prose as
  trusted authority.
- Do not permit a worker to declare `true_blocker`, review acceptance,
  scientific truth, protected authorization, or final readiness.
- Do not fetch sources, run scientific/model code, edit model/data/YAML files,
  publish, commit, push, or perform destructive actions.
- Do not claim worker safety, scientific validity, general paper support,
  product readiness, or Phase 03B readiness from synthetic fixtures.

## Exact Next-Phase Handoff Conditions

Phase 03A may close only if:

```text
phase03a_sibling_quarantine=passed_with_limits
run_tree_bytes=unchanged
authority_consumers=unchanged
receipts=controller_append_only_retained_head_tamper_evident
coherent_history_rewrite_or_rollback_detection=not_claimed_without_external_head
proposals=typed_non_authoritative_only
worker_execution=not_performed_unless_separately_authorized
definition_transition_scheduler_stop_profile_authorization_mutation=absent
phase03b_subplan=design_only_reviewed_not_authorized
phase03b_execution=hard_stop_pending_new_human_authorization
```

Phase 03B must separately design append-only definition evolution and proposal
promotion. No Phase 03A artifact can authorize or pre-approve that protocol.

## Stop Conditions

Stop with a durable blocker if:

- explicit Phase 03A authorization is absent;
- the accepted Phase 02 binding changes unexpectedly;
- any writer to a bound authority file can bypass the reviewed serialization
  rule;
- a sibling quarantine cannot be implemented without writing inside the run
  tree;
- a receipt/proposal path influences any authority consumer;
- exact run/profile/frontier/authority binding cannot be recomputed;
- crash recovery would require rewriting retained receipt/proposal history;
- a real worker/API call, retrieval, scientific runtime, model/data/YAML edit,
  publication, commit, push, or destructive action becomes necessary without
  explicit authorization;
- another agent creates overlapping implementation edits;
- a material blocker remains after five Phase-03A-specific review rounds;
- the user pauses or redirects the lane.

Current state:

```text
phase03a_subplan=design_only_execution_not_authorized
phase03a_implementation=absent
phase03a_execution=hard_stop_pending_explicit_human_authorization
phase03b_definition_evolution=not_planned_or_authorized
```
