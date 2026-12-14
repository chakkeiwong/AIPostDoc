# Phase 4A-4 Result: Immutable G1 Regression Dependency

Date: 2026-07-11

Status: `BLOCKED_REVIEW_FALSE_PASS_CAUSAL_RUNTIME_BINDING_REQUIRED`

## Question And Verdict

Question: can G2-07 depend on a fresh-process, candidate-bound reconstruction
of canonical G1 evidence instead of mutable host pytest state or a parsed test
count?

Verdict: partial only. The immutable dependency and exact sealed reconstruction
work, and the
old forged `116 passed in 0.01s` transcript no longer reaches any promotion
path. A deterministic self-contained archive now recomputes the exact
canonical G1 report from an embedded private evidence snapshot, and the parent
requires byte-identical `G1-01` through `G1-08` output plus exact artifact
fields. Final review nevertheless reproduced a promotion-bearing false pass:
the parent accepts a nonexistent positive child PID, fabricated cwd
device/inode, and fabricated self-consistent future timestamps. Causal runtime
binding is therefore not accepted.

This preserves the P4A-4 archive delta but blocks P4A-4 acceptance until the
P4A-5 execution-identity repair closes the exact red fixture and the combined
implementation converges in read-only review. It is not P4A closure, G2,
authorization, provider or model evidence, or Phase 4B execution.

## Engineering Delta

- Added `src/dynaremcp/ai_junior_pi_g1_bundle.py` and
  `scripts/phase4_build_g1_validator_bundle.py`.
- Added a deterministic ZIP_STORED validator archive with exact member order,
  fixed metadata, complete canonical Phase 3 evidence, source inventory, and
  AST-derived import closure.
- The archive is read once, hash/size/member validated from retained bytes,
  copied into a sealed memfd, and launched at fixed FD 203 with `-I -S`, an
  exact three-variable environment, `close_fds=True`, `pass_fds=(203,)`,
  `stdin=DEVNULL`, and a private mode-0700 non-repository cwd.
- The child rejects extra/missing descriptors, wrong seals, archive drift,
  filesystem access outside the extracted private snapshot, and network or
  external-command APIs. It emits no raw exception text.
- Added `recorded_repo_root` to restart validation solely for historical argv
  reconstruction. All live file reads use the extracted private root.
- Phase 4 packet schema v3 removes promotion-bearing pytest argv/count/test
  fields and adds a strict `g1_validator` runtime object. The durable P4A
  candidate record remains separately and explicitly non-authorizing.
- G2-07 now requires the unchanged source plus exact replay of the sealed
  validator result. Model-free synthetic runs remain unable to pass G2-07.
- Phase 4 result prose no longer reports a pytest count.

## Bound Evidence

| Artifact | SHA-256 |
| --- | --- |
| validator archive | `3ba062603f762e865ed871c96361e83e52487af240c20d6cb1598d468f189eaa` |
| external manifest | `43b62c8a7a2b1fc08e670e861df4b9cccae5c0f13db6be952888b9c22c650078` |
| non-authorizing candidate binding | `a040a16b58b512b568d4081b0c5db7e6365e284e177699469411e87936cd3548` |
| exact derived G1 stdout/report | `ab6fe977a6bb2d905947de9dcd2c6dff57c8830e6f5c8c648234ddbce086a4de` |
| sealed preflight stderr | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| post-repair replay record | `0ef3a6e8055a28e7441e43fe5bcdb55790cd27a39ccaacb083f11cb4cd97d569` |

Two independent builds produced byte-identical 256,630-byte archives and
byte-identical 13,453-byte manifests. The final child returned zero, emitted
2,671 stdout bytes equal to the canonical report, emitted zero stderr bytes,
and reported eight passes with zero failures/errors.

## Adversarial Evidence

The 38 focused bundle tests cover deterministic rebuild, duplicate/traversal/
unknown/symlink/special/truncated archive members, wrong hashes and metadata,
source/import-closure drift, missing/wrong/extra descriptors, missing seals,
short writes/copy mismatch, private-cwd enforcement, every guarded filesystem
API against the historical root, verified versus untrusted `dir_fd`, network/
subprocess/exec/spawn/system guards, embedded evidence mutation, exact replay
field drift, path-swap after retained read, pathlib glob/iterator bypasses,
symlinked repository/output parents, bounded child capture, write-mode and
mutation APIs, and the preserved forged pytest transcript.

The validator also passes from an otherwise empty repository root while a
hostile fake `pytest` is present on the parent `PYTHONPATH`; the child receives
neither dependency.

## Checks

- trusted `tests/test_ai_junior_pi_phase4.py` plus
  `tests/test_ai_junior_pi_g1_bundle.py`: `253 passed`;
- supplemental restart/closed-loop/physical suites: `116 passed`;
- Python compilation: PASS;
- deterministic double build: PASS;
- repository `git diff --check`: PASS.

Test counts are explanatory only. The primary criterion is the exact sealed
eight-row reconstruction and strict parent replay.

## Boundary Check

- provider/model contacted: no;
- canonical authorization packet refreshed: no;
- authorization request refreshed: no;
- authorization or attempt written: no;
- capture/current-core/Phase 4 result written: no;
- Phase 4B executed: no.

The pre-existing packet and request remain stale quarantine evidence. P4A-7 is
the earliest phase allowed to freeze a new packet/request.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| block P4A-4 promotion while preserving its archive delta | exact sealed G1 report equals candidate-bound eight-row report, but causal process identity/chronology is not established | reviewer reproduced coherent positive-PID/cwd/time false pass | bind actual process births, child attestation, execution nonce, and monotonic chronology before G2-07 | review then execute P4A-5 causal identity/G2/result-binding repair | P4A-4 acceptance, G2, authorization, provider/model behavior, product readiness |

## Post-Run Red Team

Strongest alternative explanation: the bundled validator and expected report
share the accepted Phase 3 derivation code and could share a historical defect.
The evidence therefore establishes an immutable regression dependency, not an
independent mathematical proof of G1. Tamper controls, exact source/evidence
closure, and read-only review constrain but do not eliminate that shared-code
risk.

The archive conclusion would be overturned by any archive/member/evidence
mutation that still yields the exact report, any live repository/test-runner
dependency, or any inability to rebuild the same archive deterministically.
The stronger promotion conclusion is already blocked by the reproduced causal
identity/chronology forgery.

## Handoff

Required repair phase: P4A-5. It must close the exact P4A-4 reviewer exploit,
repair cross-record chronology and process identity, and bind result
publication to retained, immediately reread, independently reconstructed
stored G2 and manifest bytes. P4A-4 and P4A-5 must then be reviewed together.
It may not freeze a packet, write authorization, contact a provider/model, or
execute P4B.
