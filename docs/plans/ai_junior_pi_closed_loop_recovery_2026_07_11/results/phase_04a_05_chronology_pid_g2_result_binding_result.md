# Phase 4A-5 Result: Causal Identity And Publication Binding

Date: 2026-07-12

Status: `ACCEPTED_LOCAL_MODEL_FREE_AFTER_COMBINED_P4A4_P4A5_REVIEW`

## Question And Verdict

Question: can one trusted Linux supervisor bind the actual worker and G1 child
process births, one monotonic chronology, all predecessor records, independently
reconstructed stored G2 bytes, and exclusive result publication so that the two
reproduced false-pass classes are impossible inside the stated threat boundary?

Local verdict: yes, after independent combined implementation review. The
exact fake-PID/cwd/2040 fixture now fails, the generic public result renderer is
gone, coherent multi-file rewrites do not rebind the supervisor's write-once
evidence digests, and publication retains the current-core descriptor through
the immediate protected-output recheck and exclusive result write.

The combined P4A-4/P4A-5 review returned `VERDICT: AGREE`; no
promotion-bearing false pass was identified inside the reviewed trusted
single-Linux-supervisor boundary. This closes local P4A-5 implementation. It
does not establish G2, provider/model behavior, authorization,
hostile-host security, product readiness, or P4B authority.

## Engineering Delta

- Added supervisor-generated 256-bit execution nonce and exact Linux process
  birth observations using PID, boot-ID SHA-256, and `/proc/<pid>/stat` start
  ticks.
- Bound the worker to the retained `Popen.pid`; bound the G1 child through
  independent parent observation and child self-attestation with equal birth
  tuples.
- Added sealed invocation FD 204 beside deterministic archive FD 203 and made
  live and model-free G1 schemas structurally disjoint.
- Added one strict monotonic supervisor ledger while preserving the reviewed
  partial order between parent and child G1 observations.
- Added exact capture, transport, controller, manifest, G2, and publication
  bindings with write-once predecessor digests retained in live supervisor
  memory.
- Added descriptor-relative immutable current-core and external snapshots. The
  external snapshot now includes every repository artifact bound by the frozen
  packet, not only the prompt/schema/instructions and capture files.
- Replaced the public generic result renderer with a private formatter over a
  closed internal payload. Publication reconstructs G2 from retained bytes,
  requires exact stored-G2 equality, rechecks protected-output absence through
  the same open run-root descriptor, and uses one exclusive non-overwriting
  write.
- Added recursive duplicate-member rejection to live security-bearing JSON and
  JSONL parsers.
- Added an explicit terminal live-G1 failure gate before controller or manifest
  construction.

## Bound Evidence

| Artifact | SHA-256 |
| --- | --- |
| immutable G1 identity false-pass fixture | `4661d1a30d97a7245904966ce9b1056d2ba4d3827a90f0787bd2f2947527f97a` |
| immutable caller-publication false-pass fixture | `7877d28a5a84c241e23801978a21f094fa09429e4243894d8aa7928db5e67dac` |
| final Phase 4 module | `ffb7d6f602a444f389f27f48a9ee0ef034c0ebbec0478de78d6b56b3017898ae` |
| final G1 bundle module | `231d05c3d44f38dd174223e61e15a1448c341f616ccd55e616d103a6b7101a79` |
| final Phase 4 tests | `76804150a03e8f74a1552a0bb4b8c643aba13953716c88a6dd266ed8a4ad7250` |
| deterministic G1 archive | `c009768678fd2ece7f34d077b1ea44447c2e5b43ce758ca65f8deb880a86c779` |
| deterministic G1 manifest | `5a861334dfd86eaa4475cd5e9b3405949a1ee7e8ec7ee76444be7826157d15f7` |
| non-authorizing G1 candidate | `33b364d20fa2dee6cfcda60a9c3bc5ff5d371aa9b4ebb9920bc3bdb32a8e8beb` |
| exact synthetic sealed stdout | `7e25427b587d729ab6a4917e743e197e1bd12b2f9b6feefc762a7fab15b750ae` |
| P4A-5 green replay record | `c98cd283cf45af7d3ae885b7577a8749e71ccd2ba3a163405b644f933b47123a` |

The archive, manifest, and candidate were rebuilt twice from the final source
and were byte-identical. The model-free runtime record intentionally varies in
timestamps and private temporary-directory identity; its exact canonical
stdout and empty stderr remained byte-identical.

## Adversarial Evidence

- the preserved PID `999999999`, fabricated cwd, and 2040 timestamp record is
  rejected;
- the preserved caller-created accepted-report mapping is rejected and no
  public generic renderer exists;
- one-field nonce, identity, G1 birth, controller, and manifest mutations fail;
- coherent controller-plus-manifest chronology/hash rewrites fail against the
  retained context;
- both legal parent/child G1 observation orders pass the partial-order check;
- duplicate members fail across all replay JSON/JSONL records and raw worker
  JSON;
- missing, symlinked, FIFO, special, and unexpected current-core artifacts
  fail;
- manifest and G2 mutations before snapshot fail validation, while path swaps
  after snapshot cannot replace the retained bytes;
- a protected output created between snapshot/reconstruction and result write
  fails the final same-descriptor check;
- a pre-existing result file is never overwritten;
- model-free synthetic execution remains unable to establish G2 or publish a
  result.

## Checks

- non-socket G1 plus Phase 4 suite: `288 passed, 4 deselected`;
- trusted exact socket slice: `4 passed, 245 deselected`;
- trusted complete selected AI Junior PI suite: `516 passed`;
- Python compilation: PASS;
- in-scope `git diff --check`: PASS;
- deterministic two-build archive/manifest/candidate comparison: PASS.

Test counts are explanatory. The primary evidence is closure of both exact red
fixtures plus the causal binding, retained-byte, mutation, and exclusive-write
matrices.

## Boundary Check

- provider/model contacted: no;
- stale packet/request refreshed: no;
- canonical authorization written: no;
- attempt written: no;
- capture/current-core written: no;
- Phase 4 result written: no;
- P4B executed: no.

The historical packet and request remain stale quarantine evidence. P4A-7 is
the earliest phase allowed to replace them.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept combined P4A-4/P4A-5 implementation at its local model-free target class | both immutable false passes close; actual process births, monotonic chronology, predecessor bytes, stored G2, and result publication are causally bound | no local or independent-review veto remains | privileged host/kernel/debugger and live provider integration remain outside evidence | execute only the reviewed P4A-6 integrated model-free matrix | G2, provider/model behavior, authorization, hostile-host security, product readiness |

## Post-Run Red Team

Strongest alternative explanation: the trusted root supervisor, kernel process
table, and in-memory context are within one local trust boundary. A privileged
host, debugger, malicious kernel, or replacement supervisor could defeat that
boundary. This phase therefore establishes causal local evidence integrity,
not remote attestation or hostile-host security.

The conclusion would be overturned by a coherent persisted rewrite that passes
against unchanged retained context, a path swap that changes rendered hashes,
either exact red fixture passing, synthetic evidence reaching publication, or
a partial/pre-existing result being overwritten.

## Handoff

The combined P4A-4/P4A-5 read-only implementation review and separate P4A-6
plan review both returned `AGREE`. Advance to P4A-6 only under its exact frozen
commands and case-level evidence contract. P4A-6 remains model-free and may not freeze a
packet, write authorization/attempt/capture/current-core/result artifacts,
contact a provider/model, or execute P4B.
