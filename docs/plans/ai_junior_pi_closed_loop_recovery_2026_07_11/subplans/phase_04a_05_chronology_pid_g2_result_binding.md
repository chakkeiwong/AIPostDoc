# Phase 4A-5 Subplan: Chronology, PID, G2, And Result Binding

Date: 2026-07-11

Status: `REVIEWED_ACCEPTED_FOR_LOCAL_P4A5_IMPLEMENTATION_NO_P4B`

## Phase Objective

Close the two remaining evidence-publication false-pass classes in the Phase 4
implementation:

1. independently plausible but cross-record-forged chronology and process
   identity; and
2. result publication that accepts an in-memory report without immediately
   rereading and binding the exact stored independently reconstructed G2
   artifact.

This phase also carries the blocking P4A-4 implementation-review repair. The
reviewer and supervisor independently reproduced
`validate_g1_regression_record()` returning `True` for exact canonical sealed
stdout paired with child PID `999999999`, fabricated cwd device/inode, and a
self-consistent 2040 wall-time interval. P4A-4 remains blocked until this exact
fixture fails and the combined P4A-4/P4A-5 implementation converges.

This is model-free P4A engineering only. It does not contact a provider/model,
freeze or refresh the authorization packet/request, authorize P4B, write a live
attempt/capture/current-core, publish the Phase 4 result, or establish G2.

## Entry Conditions Inherited From P4A-4

- P4A-0 stale-packet quarantine remains in force.
- P4A-1 through P4A-3 remain locally accepted at their exact target classes.
- P4A-4 archive construction and exact sealed G1 derivation are preserved, but
  P4A-4 status is
  `BLOCKED_REVIEW_FALSE_PASS_CAUSAL_RUNTIME_BINDING_REQUIRED`.
- The deterministic archive, external manifest, non-authorizing candidate,
  exact sealed preflight record, and same-input green replay exist and validate.
- The sealed validator archive is
  `3ba062603f762e865ed871c96361e83e52487af240c20d6cb1598d468f189eaa`;
  its exact derived G1 report is
  `ab6fe977a6bb2d905947de9dcd2c6dff57c8830e6f5c8c648234ddbce086a4de`.
- Mission control remains intentionally pinned to accepted Phase 3 until
  P4A-7 convergence.
- No live authorization, attempt, capture, current-core, Phase 4 result, or
  P4B execution exists.
- Claude review is unavailable because disclosure was rejected before
  transmission. Use bounded read-only Codex reviewers only.

## Required Artifacts

- immutable pre-repair cross-record chronology/PID false-pass fixture and
  record, including
  `phase4/phase_04a_05_pre_repair_g1_identity_false_pass.json`;
- immutable pre-repair result-publication false-pass fixture and record;
  `phase4/phase_04a_05_pre_repair_result_publication_false_pass.json`;
- normative exact execution-identity and publication contract artifact with
  stable field ownership and stage-order tables;
- exact chronology/process-identity contract, reviewed before source repair;
- repaired Phase 4 source and focused tests;
- same-input post-repair replay record;
- `results/phase_04a_05_chronology_pid_g2_result_binding_result.md`;
- refreshed `subplans/phase_04a_06_integrated_model_free_adversarial_verification.md`;
- bounded implementation and P4A-6 plan review bundle.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can one supervisor-generated execution identity and monotonic chronology bind the attempt, actual `Popen` child, capture, transport, controller run, sealed G1 child, independently reconstructed/stored G2 report, run manifest, and result publication so no individually plausible cross-record forgery passes? |
| Baseline | current records require positive PIDs and locally valid timestamp windows but do not carry one shared execution nonce or OS process-birth identity; `phase4_result_markdown` accepts a caller-provided report and the launcher writes the result without immediately rereading/validating the stored G2 bytes |
| Primary criterion | one supervisor-generated 256-bit execution nonce plus supervisor/worker/G1 process identities and one monotonic stage ledger are captured at their causal boundaries, bound into every relevant record, independently reconstructed by G2 replay, and required again by a retained-byte stored-G2/result-publication gate; the sealed G1 child attests the same nonce and its own process birth while the parent independently observes the actual `Popen.pid` birth identity; the exact two red fixtures fail closed while model-free synthetic execution still cannot pass G2 or publish a result |
| Vetoes | caller-supplied nonce; a child identity claimed before that child exists; PID positivity substituted for actual `Popen.pid`; parent-only or child-only process identity accepted without equality; PID reuse accepted without `/proc/<pid>/stat` start-time plus boot identity; wall-clock order without monotonic evidence; independently generated monotonic values lacking one supervisor ledger; capture/controller/G1 intervals outside their causal parent accepted; report written from an in-memory mapping; stored G2 or manifest bytes changed between retained read and result write; result file can pre-exist or overwrite; model-free fixture publishes Phase 4 result |
| Explanatory only | wall-clock timestamps, latency, process numeric PID alone, test counts, result prose |
| Not concluded | hostile privileged-host security, atomic kernel/clock/process table, live provider behavior, G2, product readiness, authorization |
| Artifact | immutable red/green fixtures, exact execution-identity schema, focused/full tests, result, and read-only reviews |

## Skeptical Plan Audit

- Wrong baseline: reproduce a coherent cross-record forgery that already
  satisfies current local field checks; do not use malformed timestamps or
  negative PIDs that the code already rejects.
- Proxy metric: positive PIDs, valid ISO timestamps, and individually correct
  elapsed durations are not evidence that records came from one execution.
- PID reuse: numeric PID alone is insufficient. Bind the supervisor and actual
  child to an OS-observed process-birth fact such as Linux `/proc/<pid>/stat`
  field 22 plus boot ID, captured while the process is live. If the trusted
  platform cannot supply that evidence, fail closed rather than silently
  weakening the contract.
- Caller authority: the execution nonce is generated inside the live
  supervisor immediately before attempt consumption and is never accepted from
  worker/provider output or arbitrary caller input. Model-free fixtures use a
  distinct fixed non-live identity that can never satisfy live predicates.
- Causal field ownership: the immutable pre-spawn attempt may contain only the
  execution nonce, supervisor identity, launch binding, and attempt-consumption
  stage. It must not claim the future worker or G1 child identity. The capture
  first binds the actual worker after `Popen`; the G1 record first binds the
  actual validator child after its own `Popen`.
- Clock discipline: use `time.monotonic_ns()` for ordering/duration bindings
  and UTC wall time only for reader-facing timestamps. Require exact nested
  order: attempt consumed before worker spawn; worker/capture interval before
  controller start; sealed G1 execution inside the controller interval;
  controller completion before G2 reconstruction/store; G2 store before
  result-validation/read; result write last. Supervisor-owned stages form one
  strict total order. Parent and child G1 identity observations are concurrent
  side observations in the same boot monotonic clock domain: each must be
  strictly after G1 spawn request and before G1 completion, but neither is
  ordered relative to the other without an explicit reviewed handshake.
- Process discipline: capture each actual `Popen.pid` immediately after spawn,
  read its live process-birth record, and reuse that exact object across
  capture/transport/G2 reconstruction. For G1, pass the nonce through a second
  fixed sealed memfd that contains only a strict invocation object; the child
  must see exactly the reviewed descriptor set, parse the object, read its own
  PID/boot/start-ticks, and emit an exact envelope containing the canonical G1
  report plus nonce and child identity. The parent independently reads the
  same actual `Popen.pid` birth tuple and requires exact equality of PID, boot
  ID hash, and start ticks before promotion. Parent and child observation
  timestamps are distinct partially ordered facts and must not be copied,
  required equal, or assigned a scheduler-dependent relative order. Do not put
  a runtime nonce into argv, cwd, or environment. Model-free descriptor/archive
  tests use disjoint synthetic invocation/output schemas with the fixed marker
  `P4A_MODEL_FREE_NONPROMOTABLE`; they carry no nonce or process identity and
  cannot be parsed as live evidence.
- Result authority: replace the public result writer's generic caller-report
  contract with an internal publication gate that opens the stored G2 and run
  manifest with no-follow, retains validated bytes, independently reconstructs
  G2 from current-core, requires stored bytes equal canonical reconstruction,
  binds stored-G2/run-manifest/packet/attempt hashes into the result, rechecks
  protected-output absence, and only then uses exclusive write.
- Validation-to-use drift: result publication must not validate one path and
  later reread it. The exact retained stored-G2 and manifest bytes used for
  validation supply the result digests/content.
- Renderer authority: `phase4_result_markdown` must become an internal pure
  formatter over an already validated, non-public publication payload. No
  public function may accept a generic caller report plus arbitrary hashes and
  render accepted Phase 4 prose.
- Artifact adequacy: a result markdown rendering unit test is supplemental;
  the decisive test is publication from retained, independently reconstructed
  stored artifacts plus mutation/swap controls.

Audit verdict: `PASS_FOR_RED_BASELINE_AND_READ_ONLY_PLAN_REVIEW_ONLY`. Do not
repair source until a fresh read-only reviewer agrees or all material plan
findings are visibly repaired.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| supervisor-generated 256-bit nonce | accepted Phase 3 nonce binding and master-program cross-record finding | smallest explicit identity shared across records | caller or fixture chooses a live-looking nonce | patch `secrets.token_hex` only in model-free unit tests; authorized entry point has no nonce parameter | reviewed hypothesis pending plan review |
| Linux boot ID plus `/proc/<pid>/stat` start time | local trusted Linux runtime and PID-reuse risk | distinguishes process birth beyond numeric PID | process exits before observation or parser accepts malformed stat | capture immediately after spawn; parser fixtures include spaces/parentheses and PID reuse | reviewed platform-specific hypothesis |
| monotonic nanosecond stage ledger | current mixed wall/monotonic code | supplies one ordered clock domain without claiming UTC precision while allowing concurrent parent/child observations | independently generated elapsed values drift, stages overlap, or scheduler order is mistaken for causality | exact nested-stage red fixture, both valid parent/child observation orders, and boundary tests | reviewed hypothesis revised after review R1 |
| sealed invocation memfd for G1 attestation | existing archive memfd/descriptor allowlist | gives the child the supervisor nonce without argv/environment/path exposure and allows child/parent identity equality | invocation FD is mutable, unsealed, omitted, or aliased with archive FD | exact FD/seal/schema/hash tests and descriptor-set child preflight | reviewed hypothesis pending plan review |
| stored G2 as publication authority only after reconstruction equality | current `compare_stored=True` validator and master-program finding | prevents in-memory/caller report from becoming publication authority | coherent stored report and manifest are swapped after check | retained-byte swap test and exclusive-write test | reviewed evidence rule |
| disjoint synthetic G1 wire schemas never live-promotable | existing model-free transport boundary | preserves P4A descriptor/archive testing without creating live-looking artifacts | a shared schema permits synthetic fields to masquerade as live nonce/PIDs | exact live/synthetic cross-parse and mixed-field rejection plus same-input relabel attack | reviewed safety rule revised after review R1 |

## Exact Execution Identity Contract To Review

The pre-edit contract must define exact schemas and propagation for:

- `execution_nonce`: 64 lowercase hex characters, generated by the live
  supervisor before attempt creation;
- `supervisor_identity`: PID, boot ID SHA-256 or exact reviewed non-secret
  representation, `/proc` start ticks, and identity-capture monotonic time;
- `worker_identity`: exact `Popen.pid`, same boot ID, start ticks, and
  post-spawn identity-capture monotonic time;
- `g1_validator_identity`: exact sealed-child `Popen.pid`, same boot ID, start
  ticks, and post-spawn identity-capture monotonic time;
- `g1_child_attestation`: exact execution nonce plus child-observed PID, boot
  identity, and `/proc/self/stat` start ticks, carried in a strict stdout
  envelope and equal to the parent-observed G1 identity;
- distinct synthetic G1 invocation/output schemas containing only the exact
  mode and `P4A_MODEL_FREE_NONPROMOTABLE` marker plus the derived report, with
  no nonce, process identity, chronology, or live-schema parse route;
- ordered monotonic stage points or intervals for attempt consumption, worker
  spawn/capture, controller execution, G1 spawn/completion, G2 reconstruction
  and store, result reread/validation, and exclusive result write;
- packet/authorization/attempt/capture/transport/current-core/G1/G2/manifest/
  result hashes that must agree at each boundary;
- exact model-free values and the predicate that prevents them from satisfying
  any authorized-live or publication condition.

The contract must state which fields are live supervisor observations, which
are derived, and which are never trusted from stored evidence alone.

### Causal Stage Ownership

| Stage | Earliest facts permitted | Required successor binding |
| --- | --- | --- |
| supervisor start | supervisor PID/birth identity and fresh nonce | attempt |
| attempt consumed | nonce, supervisor identity, packet/authorization/launch hashes, monotonic consumption point | worker capture |
| worker spawned | actual `Popen.pid`, parent-observed worker birth identity, spawn/capture interval | capture manifest and transport |
| controller started/completed | nonce, transport hash, capture interval, controller interval | controller record and run manifest |
| G1 child spawned/completed inside controller | nonce, actual `Popen.pid`, parent birth observation, child birth attestation, G1 interval, exact output hashes | controller record, G1 record, and G2 replay |
| controller completed | nonce, capture hash, controller interval containing the G1 interval | manifest and G2 replay |
| manifest prepared and committed | manifest contains its pre-write preparation point; the supervisor records commit only after write/fsync return | G2 successor witness |
| G2 reconstructed and committed | stored G2 contains its reconstruction and pre-write preparation points; the supervisor records commit only after write/fsync return | publication successor witness |
| result publication | retained stored-G2/manifest/attempt bytes, exact independent reconstruction equality, protected-output absence, and a pre-write preparation point | one `O_EXCL` result write; completion is established only by successful write/fsync return and later close-record observation |

No row may contain a future child identity or completion point. All
supervisor-owned ledger points come from one live supervisor process. The one
child-attested observation is sampled by the G1 child in the same bound Linux
boot monotonic clock domain and is meaningful only inside the reviewed G1
partial order with exact nonce and parent/child birth-tuple equality.

No immutable artifact may self-certify completion of its own write. It carries
only a pre-write preparation point; the next causally later artifact may carry
the supervisor-observed commit point after write and fsync return. The final
result has no self-contained completion timestamp: successful exclusive
write/fsync return plus the later phase close record's exact-byte observation
are the witnesses. A crash leaving partial bytes fails closed and is never
repaired by overwrite or retry.

### Exact Process Identity

Use one strict observation object with fields `pid`, `boot_id_sha256`,
`start_ticks`, and `observed_monotonic_ns`. Its birth tuple is the first three
fields; `observed_monotonic_ns` records when that observer sampled it. Parse
`/proc/<pid>/stat` by locating the final `)` of
the command field and selecting field 22 from the remaining tokens; reject a
missing/ambiguous close parenthesis, wrong token count, boolean/nonpositive
PID, boolean/negative tick value, malformed boot ID, dead-before-observation
process, or a second read whose PID/start ticks disagree. The boot ID is read
once by descriptor from `/proc/sys/kernel/random/boot_id`, strict lowercase
UUID syntax is validated, and its SHA-256 is stored rather than the raw value.

For the supervisor, require `pid == os.getpid()` at capture. For worker and G1,
require `pid == process.pid` from the retained `Popen` object. The G1 parent and
child observation birth tuples must match exactly; their observation times must
be separately ordered within the G1 interval. Process identity is causal
evidence only inside the trusted-single-supervisor boundary; it is not
hostile-kernel proof.

### Publication Authority

Add one internal publication gate whose inputs are the repository root and
expected packet/attempt/execution identity, not a report mapping. It must:

1. open the current-core root descriptor-relatively and retain exact G2 and
   manifest bytes from no-follow regular-file descriptors;
2. parse both with duplicate-member rejection and exact schemas;
3. independently reconstruct G2 from the same descriptor-pinned current-core
   snapshot, without using the stored G2 as an input to the reconstruction;
4. require stored G2 bytes equal canonical reconstructed bytes and require the
   manifest's core hashes, nonce, identities, and chronology to match;
5. retain and hash exact packet, authorization, and attempt bytes and require
   their bindings to the reconstructed G2;
6. recheck every protected output is absent using the still-open run-root
   descriptor;
7. build the result only from a closed internal publication payload containing
   the retained byte hashes; and
8. write once with `O_NOFOLLOW|O_CREAT|O_EXCL`, fsync file and parent, and never
   overwrite or retry.

If independent reconstruction currently reopens mutable paths, extend the
validator to accept a descriptor-pinned snapshot/read interface before making
any publication claim. Merely reading bytes and then calling the old path-based
validator does not pass this contract.

## Required Checks And Tests

1. Recheck P4A-4 source/archive/manifest/candidate/result hashes and protected
   path absence before edits.
2. Preserve and hash-bind both exact red baselines before source repair:
   cross-record chronology/PID forgery and in-memory/stored-G2 publication
   mismatch. Require the P4A-4 reviewer forgery with PID `999999999`,
   fabricated cwd identity, and 2040 timestamps to return `False` after repair.
3. Review the execution-identity contract before implementation.
4. Test exact nonce schema, authorized entry point having no nonce parameter,
   caller-supplied nonce rejection at lower-level live schemas, PID equality to
   `Popen.pid`, boot/start-tick parsing, PID-reuse mismatch, process-exit race,
   missing `/proc`, and supervisor/worker/G1 identity swaps.
5. Test G1 invocation-memfd exact FD number, seals, disjoint live/synthetic
   strict schemas, nonce, descriptor set, child/parent PID/start-tick equality,
   stdout envelope, live/synthetic cross-parse and mixed-field rejection, and
   rejection of parent-only or child-only identity claims.
6. Test every chronology boundary, equality edge, reversed/overlapping stage,
   both valid scheduler orders for parent/child G1 observations, no required
   parent/child relative order, forged wall time with valid monotonic values,
   forged monotonic duration, and cross-record nonce mismatch.
7. Test capture, transport, controller, run manifest, G1 record, stored G2,
   and result hashes/identities one field at a time and as coherent multi-file
   forgeries.
8. Test result publication with stored G2 missing, malformed, stale, changed
   after retained read, unequal to independent reconstruction, or paired with
   the wrong run manifest/packet/attempt; require zero result bytes.
9. Test exclusive result publication, protected-output absence immediately
   before write, and failure when a result already exists.
10. Prove model-free synthetic runs still execute the physical controller loop
   but cannot satisfy live execution identity, G2-01/G2-07/G2-08, or result
   publication.
11. Run focused chronology/result tests, complete Phase 4 plus G1 bundle tests,
    restart/G1 supplemental tests, Python compilation, deterministic archive
    validation if packet-bound sources change, and `git diff --check`.
12. Obtain combined P4A-4/P4A-5 bounded read-only implementation review and
    P4A-6 plan review.

The normative field schemas, ownership rules, validation order, and exact
stage inequalities are in
`phase4/phase_04a_05_execution_identity_and_publication_contract.md`. That
contract is part of this subplan and must converge in the same pre-edit review.

## Repair Loop

Patch the same plan/implementation visibly for a fixable false pass, rerun the
smallest exploit first, then focused and complete checks. Re-review material
schema or trust-boundary changes. Stop after five rounds for the same unchanged
blocker. A positive PID, valid timestamp, stored `accepted=true`, successful
markdown render, or reviewer verdict alone cannot accept P4A-5.

## Forbidden Claims And Actions

- No provider/model/public-network call, packet freezer, authorization record,
  attempt record, live capture/current-core creation, Phase 4 result
  publication, treatment launch, or Phase 4B.
- No caller-supplied identity, parent-only child claim, child-only identity
  claim, or stored boolean may become execution authority.
- No numeric PID alone may be called a process-identity proof.
- No wall-clock timestamp alone may be called a chronology proof.
- No in-memory or caller-provided report may authorize result publication.
- No P4A-5 artifact or reviewer may authorize runtime, funding, product,
  scientific, or human boundaries.

## Exact Next-Phase Handoff Conditions

Advance to P4A-6 only when both exact red fixtures fail closed, P4A-4's blocked
review finding is closed, the live
execution identity and monotonic chronology are generated and bound across all
required records, stored G2 and run-manifest bytes are independently
reconstructed and retained through result publication, model-free runs remain
non-promotable, all focused/full checks pass, no protected runtime path exists,
the P4A-5 result and P4A-6 subplan exist, and a bounded read-only reviewer
agrees with the combined P4A-4/P4A-5 implementation and handoff feasibility.

## Stop Conditions

- the trusted platform cannot provide a stable process-birth observation and
  no equally strong reviewed local substitute exists;
- correct result publication requires a provider/model call or live attempt;
- identity/chronology binding requires weakening the one-attempt or
  no-retry boundary;
- a safe result gate cannot avoid mutable path rereads;
- an in-scope file changes concurrently;
- review does not converge after five rounds.
