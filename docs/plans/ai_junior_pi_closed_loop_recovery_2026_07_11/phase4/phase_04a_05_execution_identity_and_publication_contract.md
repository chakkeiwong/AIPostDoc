# Phase 4A-5 Execution Identity And Publication Contract

Date: 2026-07-12

Status: `NORMATIVE_REVIEWED_ACCEPTED_FOR_LOCAL_P4A5_IMPLEMENTATION_NO_P4B`

## Scope And Threat Model

This contract closes causal record-mixing, plausible-runtime-field forgery,
and result-publication validation-to-use gaps inside one trusted Linux
supervisor process. The supervisor owns execution, retains `Popen` objects and
descriptors, and is not malicious. Worker/provider output is untrusted.
Persisted records are untrusted inputs during replay.

This is not remote attestation and does not defend against a privileged host,
malicious kernel, debugger with process-memory control, or an attacker that can
replace the running supervisor. No field, hash, nonce, or reviewer verdict may
be described as that stronger guarantee.

## Schema Versions

The repair must bump every changed strict schema. Reusing a prior version with
new semantics is forbidden.

| Object | Required schema |
| --- | --- |
| attempt | `ai_junior_pi_phase_04_attempt_consumed.v2` |
| capture manifest | `ai_junior_pi_phase_04_capture_manifest.v2` |
| transport evidence | `ai_junior_pi_phase_04_transport_evidence.v2` |
| controller execution | `ai_junior_pi_phase_04_controller_execution.v2` |
| live G1 invocation | `ai_junior_pi_phase_04_g1_invocation_live.v1` |
| synthetic G1 invocation | `ai_junior_pi_phase_04_g1_invocation_synthetic.v1` |
| live G1 child stdout envelope | `ai_junior_pi_phase_04_g1_attested_output_live.v1` |
| synthetic G1 child stdout envelope | `ai_junior_pi_phase_04_g1_output_synthetic.v1` |
| G1 regression | `ai_junior_pi_phase_04_g1_regression.v3` |
| run manifest | `ai_junior_pi_phase_04_run_manifest.v2` |
| G2 validation | `ai_junior_pi_phase_04_g2_validation.v2` |
| publication payload | `ai_junior_pi_phase_04_publication_payload.v1` |

All security-bearing objects use exact recursive fields and canonical JSON
with duplicate decoded members rejected. Unknown, missing, boolean-as-integer,
noncanonical, or out-of-range fields fail closed.

## Scalar Types

| Name | Exact contract |
| --- | --- |
| `execution_nonce` | exactly 64 lowercase hexadecimal characters |
| `pid` | integer, not boolean, `1 <= value <= 2^31 - 1` |
| `start_ticks` | integer, not boolean, `0 <= value <= 2^63 - 1` |
| `observed_monotonic_ns` | integer, not boolean, `1 <= value <= 2^63 - 1` |
| stage point | same type as `observed_monotonic_ns` |
| SHA-256 | exactly 64 lowercase hexadecimal characters |
| UTC time | timezone-aware ISO-8601 string, explanatory only |

## Process Birth Observation

Every process observation has exactly:

```json
{
  "pid": 123,
  "boot_id_sha256": "<64 lowercase hex>",
  "start_ticks": 456,
  "observed_monotonic_ns": 789
}
```

The birth tuple is `(pid, boot_id_sha256, start_ticks)`. Observation times are
not part of tuple equality.

The trusted observer must:

1. read `/proc/sys/kernel/random/boot_id` once through a no-follow regular-file
   descriptor, require one lowercase UUID plus newline or EOF, and retain its
   SHA-256 for the entire execution;
2. open `/proc/<pid>/stat` with `O_NOFOLLOW`, require a regular procfs file, and
   read a bounded single record;
3. require the decimal PID before the first space equals the requested PID;
4. locate the final `)` ending the command field, then parse the remaining
   whitespace-separated fields so Linux field 22 is selected correctly even
   when the command contains spaces or parentheses;
5. require the process is still live through the retained `Popen` object for a
   child, or `pid == os.getpid()` for the supervisor;
6. sample `time.monotonic_ns()` immediately after the stat read; and
7. fail if any read, syntax, PID, bound, liveness, or boot identity check fails.

For worker and G1 children, the parent observation PID must equal the retained
`Popen.pid`. A stored process observation is never reclassified as live merely
because `/proc` currently contains the same numeric PID.

## Live Execution Context

One internal context is created only inside
`execute_authorized_phase4_treatment()`. That public authorized entry point has
no nonce, identity, stage-ledger, or clock-injection parameter.

The context contains exactly:

```text
mode = authorized_live
execution_nonce
supervisor_identity
boot_id_sha256
last_stage_monotonic_ns
```

`execution_nonce` is generated once with `secrets.token_hex(32)`. The
supervisor identity is captured immediately afterward. Every new stage point
must be sampled by the same context and be strictly greater than the previous
point. If the platform clock returns equality or reversal, fail closed; do not
increment or synthesize a value.

Model-free execution uses `mode = model_free_synthetic`, no live execution
nonce, no live process observations, and the fixed marker
`P4A_MODEL_FREE_NONPROMOTABLE`. Its invocation and stdout use distinct exact
schemas defined below; neither object can be parsed by a live validator.
Model-free tests may launch a real local child to exercise descriptor and
archive mechanics, but the resulting process facts are test diagnostics only
and never enter a live schema or promotion predicate. Test-only dependency
injection may supply deterministic clocks and process records to pure
parsers/builders, but may not enter the authorized entry point.

## Causal Ownership And Exact Stages

The live ledger has exactly these points:

```text
supervisor_identity_observed_ns
attempt_record_prepared_ns
attempt_committed_ns
worker_spawn_requested_ns
worker_identity_observed_ns
worker_capture_completed_ns
controller_started_ns
g1_spawn_requested_ns
g1_parent_identity_observed_ns
g1_completed_ns
controller_completed_ns
manifest_prepared_ns
manifest_committed_ns
g2_reconstruction_started_ns
g2_reconstruction_completed_ns
g2_record_prepared_ns
g2_committed_ns
publication_snapshot_opened_ns
publication_reconstruction_completed_ns
publication_protected_check_ns
result_prepared_ns
```

Every adjacent inequality in this supervisor-owned ledger is strict. The G1
child observation is an attested side observation in the same Linux boot
monotonic clock domain, not a supervisor-owned ledger point, so it is governed
by the explicit partial order below and has no required order relative to the
parent observation. Additionally:

```text
attempt_record_prepared_ns < attempt_committed_ns
attempt_committed_ns < worker_spawn_requested_ns
worker_spawn_requested_ns < worker_identity.observed_monotonic_ns
worker_identity.observed_monotonic_ns == worker_identity_observed_ns
worker_identity_observed_ns < worker_capture_completed_ns
worker_capture_completed_ns < controller_started_ns
controller_started_ns < g1_spawn_requested_ns
g1_spawn_requested_ns < g1_parent_identity.observed_monotonic_ns
g1_spawn_requested_ns < g1_child_identity.observed_monotonic_ns
g1_parent_identity.observed_monotonic_ns < g1_completed_ns
g1_child_identity.observed_monotonic_ns < g1_completed_ns
g1_completed_ns < controller_completed_ns
controller_completed_ns < manifest_prepared_ns
manifest_prepared_ns < manifest_committed_ns
manifest_committed_ns < g2_reconstruction_started_ns
g2_reconstruction_started_ns < g2_reconstruction_completed_ns
g2_reconstruction_completed_ns < g2_record_prepared_ns
g2_record_prepared_ns < g2_committed_ns
g2_committed_ns < publication_snapshot_opened_ns
publication_snapshot_opened_ns < publication_reconstruction_completed_ns
publication_reconstruction_completed_ns < publication_protected_check_ns
publication_protected_check_ns < result_prepared_ns
```

The parent and child observations may occur in either order. Requiring one to
precede the other is forbidden unless a future reviewed handshake explicitly
creates that ordering. Both observations must use the boot identity already
bound to the execution, so their monotonic values share one kernel clock
domain. UTC start/end fields may be retained for humans but never promote or
repair a failed monotonic condition.

`attempt_committed_ns`, `manifest_committed_ns`, and `g2_committed_ns` are
sampled only after the corresponding write, file fsync, close, and parent fsync
return successfully. They cannot appear in the artifact whose commit they
witness. They first appear in the next successor record. `result_prepared_ns`
may appear in the result bytes, but result completion cannot. The publication
function returns only after result write/file fsync/close/parent fsync; a later
phase close record rereads and hash-binds the exact result. No self-referential
completion claim is allowed.

## Record Propagation

| Record | Live-owned fields required | Forbidden future fields |
| --- | --- | --- |
| attempt v2 | nonce, supervisor identity, `attempt_record_prepared_ns`, packet/authorization/launch hashes | its own commit point, worker identity, G1 identity, later stages |
| capture v2 | nonce, supervisor identity, worker identity, attempt hash, `attempt_committed_ns`, worker spawn/identity/capture stages | controller/G1/G2/result stages |
| transport v2 | exact attempt/capture hashes, nonce, supervisor/worker identities, capture stages | G1/G2/result stages |
| controller v2 | nonce, supervisor/worker identities, capture binding, controller interval, nested G1 interval and G1 record hash | G2/result stages |
| G1 regression v3 | nonce, parent and child G1 observations, exact equal birth tuple, invocation hash, attested stdout/report hashes, G1 interval | G2/result stages |
| manifest v2 | nonce, all three process observations, chronology through `manifest_prepared_ns`, exact core hashes | its own commit point, G2/result stages |
| G2 v2 | reconstructed nonce/identities, `manifest_committed_ns`, chronology through `g2_record_prepared_ns`, exact manifest and core hashes | its own commit point, publication/result stages |
| publication payload v1 | retained packet/authorization/attempt/manifest/G2 hashes, reconstructed nonce/identities, `g2_committed_ns`, publication stages through `result_prepared_ns`, protected absence | result completion, arbitrary caller report |

Every consumer requires exact equality with its predecessor. Copying plausible
values across files without the exact predecessor hashes must fail.

## G1 Child Attestation

The G1 archive remains deterministic and packet-bound. Runtime invocation uses
two sealed memfds:

| FD | Content | Required seals |
| --- | --- | --- |
| 203 | deterministic validator archive | `F_SEAL_SEAL|F_SEAL_SHRINK|F_SEAL_GROW|F_SEAL_WRITE` |
| 204 | canonical live or synthetic G1 invocation | same full seal mask |

The live invocation contains exactly `schema_version`, `mode`,
`execution_nonce`, `supervisor_identity_birth_tuple`, and
`g1_spawn_requested_ns`, with `mode = authorized_live`. It contains no path,
authorization, model, provider, report, expected PID, or expected result. The
child descriptor set is exactly `{0, 1, 2, 203, 204}`.

The synthetic invocation is a disjoint object containing exactly
`schema_version`, `mode`, and `nonpromotion_marker`, with
`mode = model_free_synthetic` and
`nonpromotion_marker = P4A_MODEL_FREE_NONPROMOTABLE`. It contains no nonce,
process identity, chronology, packet binding, or live-looking substitute.
Unknown fields and any mixture of the live and synthetic field sets fail.

For a live invocation, after preflight the child reads and validates FD 204,
reads its own boot ID and `/proc/self/stat`, samples its own monotonic
observation time, derives the canonical G1 report, and writes one canonical
live envelope containing exactly:

```text
schema_version
mode
execution_nonce
child_identity
report
```

The live envelope requires `mode = authorized_live`. The parent independently
observes the actual G1 `Popen.pid`. Acceptance
requires exact equality between parent and child `(pid, boot_id_sha256,
start_ticks)`, exact nonce equality, both observation times inside the G1
interval, and exact report equality. Neither observation alone is sufficient.
The child cannot authorize or claim G2.

For a synthetic invocation, the child does not emit a process identity. It
writes a canonical synthetic envelope containing exactly `schema_version`,
`mode`, `nonpromotion_marker`, and `report`, repeating the two fixed synthetic
values. Live validation accepts neither synthetic schema and rejects the fixed
marker anywhere in a live object. Synthetic validation accepts neither live
schema and has no promotion-bearing return value. This disjointness, rather
than a caller assertion, is the nonpromotion predicate.

## Stored G2 And Publication

The public result renderer must no longer accept `report`, packet hash, attempt
hash, or manifest hash arguments. It becomes a private formatter accepting only
an internal publication payload constructed by the publication gate.

The publication gate must keep the current-core `SecureRunRoot` descriptor open
while it:

1. reads every required current-core artifact once into a bounded immutable
   byte snapshot;
2. retains stored manifest and stored G2 bytes from that snapshot;
3. reads packet, authorization, attempt, capture artifacts, and source fixture
   once through no-follow regular-file descriptors into a bounded external
   snapshot;
4. independently reconstructs G2 using only those snapshots and trusted frozen
   constants, never the stored G2 object as an input;
5. requires stored G2 bytes equal canonical reconstructed G2 bytes;
6. requires stored manifest bytes and every bound predecessor hash/identity/
   stage to match the reconstruction;
7. checks protected paths absent descriptor-relatively while the same run-root
   descriptor remains open;
8. constructs publication payload v1 from retained byte hashes and the new
   publication stages; and
9. writes the result once using `O_NOFOLLOW|O_CREAT|O_EXCL`, fsyncs file and
   parent, and never retries or overwrites.

The result bytes contain `result_prepared_ns`, not a completion timestamp. The
gate returns success only after the complete exclusive write and both fsyncs.
The phase close record then rereads the exact result, records its SHA-256, and
acts as the durable successor witness. If the process crashes after creating
partial result bytes, the pre-existing invalid file blocks retry and the phase
closes as failed; it is never overwritten.

The ordinary path-based validator may remain as a diagnostic wrapper only if
it first creates the same bounded snapshot and delegates to the same snapshot
validator. It must not contain a second promotion algorithm.

Mutation hooks must prove that swapping paths after retained reads cannot alter
validation or rendered hashes, while mutation before the retained read fails
equality. Missing, duplicate, malformed, oversized, symlinked, special,
unexpected, or cross-run artifacts fail with zero result bytes.

After a live attempt is consumed, any identity, chronology, snapshot,
reconstruction, or publication failure is terminal for that attempt. Existing
attempt/capture/current-core/result bytes are never deleted, rewritten, or
renamed away to permit relaunch. The launcher writes only the fixed-code
blocker surface allowed by the existing runbook and reports `retry_allowed=false`.
P4A tests simulate these states only in temporary model-free roots; they do not
create or remove the canonical live paths.

## Red Baselines And Green Criteria

The exact immutable red fixtures are:

- `phase_04a_05_pre_repair_g1_identity_false_pass.json`, SHA-256
  `4661d1a30d97a7245904966ce9b1056d2ba4d3827a90f0787bd2f2947527f97a`;
- `phase_04a_05_pre_repair_result_publication_false_pass.json`, SHA-256
  `7877d28a5a84c241e23801978a21f094fa09429e4243894d8aa7928db5e67dac`.

Green requires both exact attacks to fail, plus positive model-free mechanics,
cross-record one-field and coherent multi-file forgery matrices, strict schema
tests, process-exit/PID-reuse tests, chronology boundary tests, retained-byte
swap tests, exclusive publication tests, and proof that no protected runtime
artifact or result was written during P4A.

## Forbidden Shortcuts

- No signature/MAC whose key is stored beside the evidence and controlled by
  the same untrusted input.
- No positive PID, current `/proc` lookup of a stored PID, wall time, or stored
  `accepted=true` as promotion evidence.
- No child self-claim or parent-only claim as sufficient process proof.
- No nonce accepted through the authorized entry point or provider/worker
  output.
- No mutable path reread after snapshot creation.
- No caller-supplied mapping to accepted result prose.
- No cleanup, overwrite, or relaunch after live attempt consumption.
- No packet freeze, authorization, attempt, capture, current-core, result,
  provider/model call, or P4B execution during P4A-5.
