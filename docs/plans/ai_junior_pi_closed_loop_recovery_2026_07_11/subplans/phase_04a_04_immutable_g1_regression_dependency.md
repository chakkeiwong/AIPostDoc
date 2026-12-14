# Phase 4A-4 Subplan: Immutable G1 Regression Dependency Closure

Date: 2026-07-11

Status: `IMPLEMENTED_ARCHIVE_DEPENDENCY_REVIEW_BLOCKED_ON_CAUSAL_RUNTIME_BINDING`

## Phase Objective

Replace the post-treatment G1 promotion dependency on mutable host pytest,
plugins, repository test files, and a parsed `116 passed` summary with one
deterministic candidate-bound validator archive. A fresh subprocess must
execute the retained, hash-verified archive and recompute all eight G1 rows
from an embedded canonical Phase 3 evidence snapshot. Pytest remains
supplemental local regression evidence and cannot satisfy G2-07.

This builds the immutable archive dependency but does not close P4A-4 for
promotion. Final review reproduced a coherent false pass in the parent replay:
a nonexistent positive child PID, fabricated cwd identity, and fabricated
self-consistent timestamps are accepted. The repair is carried by the
chronology/process-identity contract in P4A-5 and must be rereviewed before
P4A-4 can close. This phase does not execute a provider/model call, freeze the
Phase 4B packet, authorize P4B, or establish G2.

## Entry Conditions Inherited From P4A-3

- P4A-0 stale-packet quarantine remains in force.
- P4A-1 JSONL firewall plus the narrow native four-field usage amendment are
  accepted locally.
- P4A-2 provider SSE firewall is accepted locally with final `AGREE` review.
- P4A-3 exact request/response envelopes, secret quarantine, native model-free
  preflight, and final implementation review are accepted locally before P4A-4
  source edits begin.
- Mission control remains conservatively pinned to accepted Phase 3.
- Authorization, attempt, capture, current-core, and Phase 4 result paths are
  absent; no provider/model call has occurred in P4A.
- Historical packet/freezer outputs remain stale and quarantined.

## Required Artifacts

- deterministic archive builder:
  `scripts/phase4_build_g1_validator_bundle.py`;
- generated self-contained validator archive:
  `phase4/bin/phase4_g1_validator.pyz`, containing both code and an immutable
  canonical G1 evidence snapshot;
- archive manifest recording exact member names, uncompressed bytes, modes,
  fixed timestamps, member SHA-256 values, archive SHA-256, interpreter file
  record, Python version, argv, environment, and trusted-runtime boundary;
- non-authorizing P4A candidate-binding record:
  `phase4/phase_04a_04_candidate_packet_binding.json`;
- immutable pre-repair false-pass record demonstrating that a forged pytest
  executable/plugin or candidate-bound test-file mutation can still produce the
  expected summary under the old promotion logic;
- repaired packet schema, freezer, supervisor, replay validator, and focused
  tests;
- same-input post-repair record proving that forged pytest output and mutated
  repository tests cannot satisfy the archive validator contract;
- `results/phase_04a_04_immutable_g1_regression_dependency_result.md`;
- `subplans/phase_04a_05_chronology_pid_g2_result_binding.md`;
- bounded implementation and next-plan review bundle.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can G2-07 depend on a fresh-process, candidate-bound reconstruction of canonical G1 evidence instead of mutable host pytest state or a pass-count proxy? |
| Baseline | current `_run_post_treatment_g1_regression` launches `python -I -m pytest` against three repository test paths and promotes a zero exit plus exact `116 passed` summary |
| Primary criterion | the retained hash-verified self-contained validator archive runs in a fresh subprocess, recomputes the canonical G1 evidence snapshot embedded in that archive, and returns the exact final-G1 schema with G1-01 through G1-08 individually `PASS` and zero errors; before promotion, a parent-side protocol validator must separately check the exact output schema/order/count, archive/member/evidence hashes, causal child identity/chronology, argv/output bindings, and equality to the candidate-bound expected canonical report |
| Vetoes | pytest result or count remains promotion-bearing; any live repository import, test, spec, source, plan, result, or run path enters the child; archive or embedded evidence drift is accepted; stored G1 booleans substitute for derivation; missing/duplicate G1 row passes; child output differs from the candidate-bound expected report; a positive PID, caller-provided cwd identity, or self-consistent timestamps substitute for causal runtime evidence; candidate bindings are not revalidated immediately before spawn; archive path is reopened after validation instead of using a retained sealed descriptor; P4A writes or presents a canonical authorization packet |
| Explanatory only | pytest test count, duration, ordinary full-suite status, archive size, child latency |
| Not concluded | hostile privileged-host security, immutable Python stdlib/kernel, current Phase 4 treatment correctness, G2, product readiness, authorization |
| Artifact | red/green records, deterministic archive and manifest, candidate/replay bindings, focused/full tests, result, and read-only review |

## Skeptical Plan Audit

- Wrong baseline: the exact old promotion fact is a parsed pytest summary, not
  the already accepted stored G1 report alone. The red fixture must show why
  that command surface is not an evidence closure.
- Proxy metric: `116 passed` is explicitly demoted. Eight individually
  recomputed G1 rows and exact parent/child report equality are the criterion.
- Hidden dependency: pytest, plugins, site packages, `PYTHONPATH`, repository
  imports, and mutable test files are forbidden from the promotion child.
- Validation-to-use drift: the supervisor opens the archive with no-follow,
  verifies its candidate-bound hash and size, copies it into a sealed memfd,
  verifies the required seals, duplicates it to one fixed descriptor, and
  invokes `/proc/self/fd/<fd>` using an exact `pass_fds` allowlist.
- Unbound external evidence: the current Phase 3 validator rereads the live
  external spec and source fixture in addition to the Phase 3 run directory.
  The archive therefore embeds a complete private evidence tree containing the
  canonical run plus those exact external inputs at their expected relative
  paths. The child receives no live repository or run-root argument.
- Stored-evidence self-certification: the bundled validator calls the accepted
  Phase 3 derivation and stored-report comparison against its extracted private
  snapshot, then emits the recomputed exact report. The parent does not claim a
  second independent implementation; it separately validates the output
  protocol and exact candidate-bound expected report.
- Environment mismatch: the archive runs with `-I -S`, a fixed minimal
  environment, `stdin=DEVNULL`, a fresh private non-repository working
  directory, `close_fds=True`, and exactly one allowed archive descriptor.
  Required project code and evidence live inside the archive. A source-closure
  audit plus runtime guards must show that the executed derivation path opens
  no network socket and launches no external command.
- Runtime boundary: the P4A candidate binding records the Python executable
  hash and version; only the future P4A-7 packet can bind them for P4B.
  The local proof trusts the kernel, dynamic loader, and host Python standard
  library under the existing trusted-single-writer supervisor boundary. It
  does not claim resistance to coherent privileged runtime replacement.
- Artifact adequacy: raw stdout/stderr and the exact derived JSON, rather than
  a summary line, answer the G1 regression question.

Audit verdict: `PASS_FOR_PLAN_REVIEW_ONLY`. No implementation begins until a
fresh read-only reviewer agrees or all material findings are visibly repaired.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| deterministic Python zipapp | current Python controller implementation and need to remove pytest/site dependency | packages the exact local derivation code without a new compiled runtime | zip metadata or imports are nondeterministic | build twice in separate temp roots and require identical archive SHA-256 | reviewed hypothesis pending plan review |
| `-I -S` child | Python isolated-mode semantics | excludes user site, site initialization, and environment import paths | archive imports repository code accidentally | run with repository modules renamed/hidden and require success from archive only | reviewed hypothesis pending test |
| canonical Phase 3 run | accepted G1 evidence and Phase 4 baseline | G2-07 is a regression dependency, not a second Phase 4 G1 claim | stale or tampered canonical evidence passes | mutate every bound evidence family and require child/parent failure | reviewed baseline |
| candidate-bound expected report plus child reconstruction | accepted Phase 3 validator contract | prevents a child summary from becoming authority while avoiding a false claim of separately implemented validation | bundled validator and expected report share a coherent historical defect | preserve tamper matrix, source-level tests, and read-only review; state shared-code limitation | reviewed local evidence rule |
| trusted host stdlib | existing local threat model | tractable without building a new static Python runtime | privileged actor swaps runtime coherently | bind interpreter/version; state explicit non-claim | scoped assumption, not security claim |

## Exact Archive Contract

The archive is built deterministically with:

- member order sorted lexicographically;
- fixed ZIP timestamp `1980-01-01T00:00:00`;
- stored or explicitly fixed compression method and level;
- normalized Unix creator/mode fields;
- no builder-source absolute paths, build times, `.pyc`, cache, or incidental
  host metadata. Accepted historical evidence bytes are not rewritten: their
  recorded original repository root remains as evidence of the Phase 3 fixed
  command and is explicitly inventoried as historical data, not a live path;
- `__main__.py`, `dynaremcp/__init__.py`, and exactly the accepted G1 closure:
  adapters, contracts, controller, validation, restart;
- `evidence_repo/` containing the full canonical Phase 3 run plus the exact
  source fixture and run-spec files at their expected repository-relative
  paths; no symlink, special file, unlisted file, or external absolute path;
- one manifest outside the archive that hashes the final archive and every
  source/member byte and records the expected final G1 report hash; the archive
  cannot contain its own final hash.

P4A-4 constructs and validates one deterministic candidate packet only in
memory. It must not write `PHASE4_PACKET_FILE`, an authorization request,
authorization, attempt, capture, current-core, or Phase 4 result. The durable
`phase_04a_04_candidate_packet_binding.json` is an evidence record, not an
authorization surface, and contains exactly:

- schema/status `ai_junior_pi_phase_04a_04_candidate_binding.v1` /
  `NON_AUTHORIZING_P4A_CANDIDATE_BINDING`;
- archive and external-manifest file records with path, SHA-256, size,
  regular-file, and no-symlink facts;
- a sorted embedded-snapshot inventory with member SHA-256 and size;
- the expected canonical-report SHA-256 plus the exact strict JSON report;
- interpreter path, SHA-256, size, version, exact child argv, private-cwd
  policy, exact environment, fixed descriptor, required seal mask,
  `close_fds=true`, exact `pass_fds`, `stdin=DEVNULL`, and output/time limits;
- `canonical_packet_written=false`, `authorization_request_written=false`,
  `authorizes_phase4b=false`, `next_engineering_phase=P4A-5`, and
  `earliest_authorization_packet_freeze=P4A-7`.

The future authorization-packet candidate removes every promotion-bearing
`post_treatment_g1_regression_argv`, argv hash, expected pytest count, and
test-file field. It adds one `g1_validator` object with the archive, manifest,
evidence inventory, expected-report digest, interpreter/runtime, sealed-FD,
private-cwd, output-protocol, and timeout bindings above. P4A-4 exercises
packet construction and strict validation against this shape only in memory.
Canonical packet publication and exact human authorization wording remain
deferred until P4A-7 freezes the converged P4B packet.

The retained archive is created with `os.memfd_create(...,
os.MFD_ALLOW_SEALING)`, written to completion with short-write handling,
rewound, and rechecked for exact size and SHA-256. The supervisor applies and
verifies `F_SEAL_WRITE | F_SEAL_GROW | F_SEAL_SHRINK | F_SEAL_SEAL`, duplicates
the sealed object to the fixed candidate-bound descriptor, closes the original
descriptor, and launches with `close_fds=True` and
`pass_fds=(fixed_validator_fd,)`. A missing or unexpected seal, missing or
wrong inherited descriptor, or additional inherited descriptor fails before
G1 output can pass.

The child argv is fixed as:

```text
<candidate-bound-python> -I -S /proc/self/fd/<fixed-validator-fd>
```

The archive extracts its embedded evidence tree to one private mode-`0700`
temporary directory, rejects any archive traversal/duplicate/symlink/special
entry before extraction, validates only that snapshot, and deletes it before
exit. The supervisor creates a separate private mode-`0700` non-repository
working directory, records and validates its inode/mode/containment facts, and
uses it as `cwd`; the child rejects a cwd inside the repository. The child
accepts no caller-selected repository, run-root, spec, or source path. Its
stdin is `DEVNULL`; its exact environment contains only reviewed fixed values;
it receives no repository path through argv, cwd, environment, open file
descriptors, or builder metadata. The only embedded original repository path is
the accepted historical argv value already present in the Phase 3 evidence.
The validator receives that fixed candidate-bound value as
`recorded_repo_root` solely to reconstruct the historical supervisor/child
argv. All filesystem containment, spec/source reads, run reads, and protected
absence checks use the private extracted physical `repo_root`; the child never
opens, stats, resolves, or otherwise uses `recorded_repo_root` as a live path.
`recorded_repo_root` remains a lexical string/`PurePosixPath` input only. During
derivation, child-side filesystem guards reject every `open`, `os.open`,
`stat`/`lstat`, `access`, `readlink`/`realpath`, directory scan, glob/walk, or
path resolution outside the private physical snapshot. Tests deliberately
route every guarded API to `recorded_repo_root` and require fixed-code failure,
while mutating the private snapshot still changes the derived result.

Because the bundled modules contain code paths not used by final G1 derivation,
the builder records a static import/source-closure inventory and the child
installs runtime guards that fail any `socket.socket`, `subprocess` launch,
`os.system`, or equivalent external-command/network attempt during derivation.
Tests exercise each guard. This proves only the executed P4A-4 path, not that
every bundled but unreachable function is side-effect-free.

The child emits one canonical JSON value and no stderr. Its output must use
`ai_junior_pi_final_g1_validation.v1`, contain exactly G1-01 through G1-08 in
order, contain eight passes and zero failures/errors, and equal the parent
candidate-bound expected report byte for byte.

## Required Checks And Tests

1. Recheck final P4A-3 hashes and protected-path absence before edits.
2. Build the archive twice in separate temporary directories and require
   byte-identical output.
3. Reproduce the old pytest-summary false pass without changing live packet or
   runtime artifacts; preserve exact red fixture/hash.
4. Test archive member/path/mode/timestamp drift, duplicate members, traversal,
   unknown members, truncated archive, source/member hash mismatch, and
   validator output schema/order/count drift.
5. Test mutation of each embedded canonical G1 artifact family, external spec
   and source input, protected output
   presence, stored final-report forgery, archive swap between check/use, child
   PID/argv/time/hash forgery, stdout/stderr truncation, timeout, and nonzero
   exit.
6. Test missing sealing support, every missing required seal, wrong or omitted
   inherited validator FD, additional inherited FDs, short memfd writes,
   post-copy hash mismatch, and descriptor/path swap attempts.
7. Test that hiding or modifying repository test files and injecting a fake
   pytest/plugin cannot change the validator outcome. Prove the child argv,
   cwd, environment, descriptor table, and embedded members expose no live
   repository/run/spec/source dependency. Assert the historical recorded root
   is used only for exact argv reconstruction and is never opened or statted.
   Inject socket and subprocess attempts and require the runtime guards to fail
   closed.
8. Run the final validator locally in a fresh process from the private cwd and
   preserve its raw exact output as model-free P4A evidence. Validate the
   non-authorizing candidate binding in memory, assert `PHASE4_PACKET_FILE` was
   not written or refreshed, and assert all authorization/runtime paths remain
   absent.
9. Run G1 focused tests as supplemental regression evidence, complete Phase 4
   tests, Python compile, archive validation, full repository suite if no
   unrelated collision prevents attribution, and `git diff --check`.
10. Obtain bounded read-only implementation and P4A-5 plan review.

## Repair Loop

Patch the same plan/implementation visibly for a fixable false pass, rerun the
smallest exploit, then focused and complete checks. Re-review material changes.
Stop after five rounds for the same unchanged blocker. A passing pytest count,
archive hash alone, silence, or reviewer verdict alone cannot accept P4A-4.

## Forbidden Claims And Actions

- No provider/model/public-network call, packet freezer, authorization record,
  attempt record, capture/current-core creation, treatment launch, or Phase 4B.
- No pytest output, stored G1 `accepted` field, or archive manifest boolean may
  be described as the primary criterion.
- No unreviewed dependency may be silently added to the archive.
- No canonical authorization packet/request may be written, refreshed,
  validated as live, or presented for authorization in P4A-4; the candidate
  binding cannot authorize execution.
- No claim of atomic/immutable kernel, dynamic loader, stdlib, or hostile-host
  security.
- No mission-control transition before P4A-7 convergence.

## Exact Next-Phase Handoff Conditions

The immutable archive work may hand off to P4A-5 repair only when the
deterministic archive and manifest exist, two
independent builds are byte-identical, the exact old false pass is closed,
the fresh child reconstructs an eight-row G1 PASS report exactly equal to the
candidate-bound expected report and the parent separately validates the output
protocol/bindings, all focused/full checks pass or an unrelated full-suite gap
is honestly isolated, no canonical packet or protected runtime path exists,
the P4A-4 result and P4A-5 subplan exist, and the P4A-4 result is visibly
blocked from promotion pending the exact causal identity repair. P4A-4 cannot
close until a bounded read-only reviewer agrees with the combined P4A-4/P4A-5
runtime binding and handoff feasibility.

## Stop Conditions

- the validator cannot run without mutable repository or third-party imports;
- deterministic archive construction cannot be achieved;
- a safe closure requires package installation, provider/model contact, or a
  new privileged runtime;
- canonical G1 evidence no longer independently validates;
- an in-scope file changes concurrently;
- review does not converge after five rounds.
