# Phase 4A-4/P4A-5 Combined Implementation Review

Date: 2026-07-12

Scope: bounded read-only review of the final P4A-4 deterministic G1 dependency
and P4A-5 causal-identity/publication implementation. No provider/model call,
packet freeze, authorization, attempt, capture, current-core creation, Phase 4
result publication, treatment launch, or P4B authority was granted.

Claude review was unavailable because external-workspace disclosure was
rejected before transmission. A fresh Codex reviewer inspected the exact local
implementation and tests under the trusted single-Linux-supervisor threat
boundary.

## Reviewed Bindings

- Phase 4 module:
  `ffb7d6f602a444f389f27f48a9ee0ef034c0ebbec0478de78d6b56b3017898ae`;
- G1 module:
  `231d05c3d44f38dd174223e61e15a1448c341f616ccd55e616d103a6b7101a79`;
- Phase 4 tests:
  `76804150a03e8f74a1552a0bb4b8c643aba13953716c88a6dd266ed8a4ad7250`;
- G1 tests:
  `daf5354dc9b3ae735bee764fbdd5e0c952e86d91e3c1c213181b2b912f36b7d7`;
- G1 builder:
  `1efee1c45762b33de3972754f9a46c42b59b8e407d15f1f74a48fd095ea527f0`;
- fake PID/cwd/2040 fixture:
  `4661d1a30d97a7245904966ce9b1056d2ba4d3827a90f0787bd2f2947527f97a`;
- caller-publication fixture:
  `7877d28a5a84c241e23801978a21f094fa09429e4243894d8aa7928db5e67dac`.

## Findings

None. The reviewer identified no promotion-bearing false pass within the
declared boundary and confirmed:

- strict `/proc/<pid>/stat` field-22 parsing, bounded double reads, retained
  `Popen` liveness, and parent/child birth-tuple equality;
- supervisor-generated live nonce, strict monotonic chronology, and write-once
  in-memory predecessor digests;
- structural separation of live and synthetic G1, transport, G2, and
  publication schemas;
- retained descriptor-pinned reconstruction, exact stored-G2 equality,
  immediate protected-output recheck, and exclusive result publication; and
- terminal post-attempt failure records with `retry_allowed=false`.

## Residual Risks

- privileged or malicious host, kernel, debugger, or compromised supervisor;
- live provider/model integration, which was not executed;
- mission control remains conservatively pinned to Phase 3 until P4A-7.

## Verdict

`VERDICT: AGREE`

Status: `AGREE_FOR_COMBINED_LOCAL_MODEL_FREE_P4A4_P4A5_TARGET_ONLY`.

This is not G2, live runtime evidence, authorization, hostile-host security,
product readiness, funding readiness, scientific correctness, or P4B
authority.

## Test-Coverage Supplement

The P4A-6 pre-run inventory audit found that the original nested-reasoning
function-call fixture was contract-bound but not itself present in the
executable frozen-fixture parameterization. One test-only row was added for:

- fixture SHA-256:
  `2d81268de91c8a3721589c8d840efd6e9733e37264e483d8b7eaee143397fc57`;
- required normalized rejection: `added_reasoning_not_empty`;
- focused result: `6 passed`;
- revised Phase 4 test SHA-256:
  `270b6afeffcd837a51fa915bd6910082c0acafe66e02668adb53c41e6ed5d2fd`.

The same reviewer found no weakening, confirmed both production hashes remain
fixed, and returned `VERDICT: AGREE`. No production rereview was required.
