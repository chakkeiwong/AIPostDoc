# Audit-Replicate Legacy Monolith Decomposition Result

Date: 2026-07-16  
Status: `PASS_COMPLETE_WITH_LIMITS`  
Git baseline: `9e26921acb621f5edda190412b7b90fb360a8169` plus the uncommitted accepted generic-core candidate

## Decision

The legacy monolith is decomposed. `src/dynaremcp/audit_replicate.py` is a
56-line compatibility facade, not an implementation file. Its former 347
module-level functions now have one physical owner across 18 cohesive modules
under `src/dynaremcp/audit/legacy/`. All 35 historical public callables remain
importable with their baseline signatures.

Verdict:

```text
LEGACY_MONOLITH_DECOMPOSED_WITH_PUBLIC_COMPATIBILITY_AND_RESIDUAL_PRIVATE_PATCH_PROXY
```

## Baseline And Skeptical Audit

The baseline file contained 15,817 lines, 347 functions, 35 public callables,
and 870 internal function-call edges. The function graph had no recursive
strongly connected component, but feature groups called each other in both
directions. Tests also patched private storage, migration, frontier, and
scheduler helpers through the old module namespace.

The audit rejected a renamed monolith, a duplicated implementation, an
arbitrary line-range split, and completion based only on line count. The
accepted approach used exact historical function bodies, explicit single
ownership, function-local cross-feature imports at measured cycles, public
facade exports, and behavior/fault-injection evidence.

## Phase Ledger

### D1: Inventory And Extraction Contract - Passed

Recorded the public signatures, function graph, path-sensitive `__file__`
uses, frozen V38 blob contract, private injection sites, and static source
tests. Added architecture enforcement requiring a thin facade, at least 300
owned implementation functions, and no reverse import from the legacy package
to the facade.

### D2: Shared Substrate - Passed

Extracted constants, locking, atomic I/O, canonical JSON/JSONL, and filesystem
helpers. Preserved decorators after the first mechanical generator attempt
revealed that AST source segments omit decorator lines. Quarantine now imports
the shared lock and controller owners directly rather than through the facade.

### D3: Read/Write And Replay Services - Passed

Extracted initialization, reviewed-evidence replay, top-level validation,
status, writers, deterministic builders, and focused validator groups. Repaired
two physical-path assumptions introduced by movement:

- default BGS seed root resolves four parents from `audit/legacy/` to the repo;
- the reviewed-evidence adapter resolves from the `dynaremcp` package root.

No serialized schema or scientific result changed.

### D4: Frontier, Migration, And Scheduler - Passed

Extracted frontier transitions, frontier projection, V39 migration, scheduler
transactions, recovery, progress, and their validator groups. Historical tests
that assign private helpers through the facade remain effective through a
narrow `_PRIVATE_PATCH_OWNERS` forwarding table. This preserves fault-injection
compatibility without duplicating implementation bodies.

### D5: Thin Facade And Release Gate - Passed

The first clean Git candidate exposed a pre-existing fixture defect: Git omits
empty V38 run directories, while the helper assumed they existed. The helper
now materializes the complete frozen `RUN_DIRECTORIES` set with
`exist_ok=True`; no frozen file or hash changed. The repaired clean candidate
passed.

## Final Architecture

| Group | Modules |
| --- | --- |
| shared | `constants.py`, `storage.py` |
| lifecycle | `initialization.py`, `status.py`, `writers.py` |
| reviewed evidence | `reviewed_evidence.py` |
| frontier/runtime control | `frontier.py`, `frontier_projection.py`, `migration.py`, `scheduler.py` |
| artifact builders | `artifacts.py`, `scientific_artifacts.py`, `report_artifacts.py` |
| validators | `validation.py`, `scientific_validation.py`, `scheduler_validation.py`, `governance_validation.py`, `report_validation.py` |

`OWNERSHIP.md` records the function count for every module. The largest owner
is `scheduler.py` at 1,758 lines; the old facade is 56 lines.

## Verification

| Check | Result |
| --- | --- |
| clean-process compile/import | passed |
| facade/owner architecture | `5 passed` |
| legacy CLI, V38, recovery, and fault injection | `320 passed in 50.36s` before the finer split; `325 passed in 51.90s` with architecture after it |
| quarantine and owner-lock behavior | `90 passed in 26.49s` |
| final working-tree Audit-Replicate lane | `537 passed in 80.25s` |
| final scientific/milestone controls | `105 passed in 1.04s` |
| clean Git candidate | `436 passed in 79.85s` |
| public callable inventory | 35 present, 0 missing |
| wheel inspection | facade plus all 18 implementation modules present |
| `git diff --check` | passed during execution |
| protected Born validation artifact | unchanged SHA-256 `929ab6a17b239a1ccf5db229e2d16154fdbbc8a93d471ec1979cbf9d13ddbc20` |

All Python verification used `PYTHONPATH=src` and
`PYTHONDONTWRITEBYTECODE=1`. Scientific-control and lane release runs set
`CUDA_VISIBLE_DEVICES=-1`; GPU devices were intentionally hidden. Full logs
are under `/tmp/audit_replicate_legacy_decomposition/` and are non-durable
execution diagnostics.

## Decision Table

| Field | Result |
| --- | --- |
| Decision | accept the decomposition with explicit residual limits |
| Primary criterion | passed: facade is thin, functions have one owner, and complete lane behavior is green |
| Veto diagnostics | passed: no duplicate function definitions, reverse facade imports, public-callable loss, frozen-fixture rewrite, recovery regression, or other-lane mutation |
| Main uncertainty | private monkeypatch forwarding remains a compatibility mechanism; scheduler module remains relatively large |
| Next justified action | commit this lane when explicitly authorized; future behavior changes should target owner modules |
| Not concluded | fresh replication, new scientific validity, product readiness, universal replication, publication readiness, or removal of all legacy debt |

## Run Manifest

- source revision: `9e26921acb621f5edda190412b7b90fb360a8169` plus uncommitted Audit-Replicate candidates;
- environment: Python 3.11;
- CPU/GPU: CPU-only for scientific-control suites, GPU intentionally hidden;
- data: tracked historical fixtures and compact reviewed-evidence witnesses;
- seeds: N/A, deterministic engineering/replay tests;
- model/Dynare/Octave execution: none;
- network/install/publication/commit/push: none;
- plan: `docs/plans/audit_replicate_legacy_monolith_decomposition_2026_07_16.md`;
- result: this file;
- clean candidate: `/tmp/audit-replicate-decomposition-clean-ENyGjM`;
- wheel: `/tmp/audit_replicate_legacy_decomposition/D5/wheel/dynaremcp-0.2.0-py3-none-any.whl`.

## Post-Run Red Team

The strongest alternative explanation is that this is a mechanically faithful
split rather than a complete conceptual redesign. That is correct: changing
legacy behavior was explicitly out of scope. The result materially improves
navigation, ownership, testing, and future change locality, but it does not
prove that every inherited policy is still desirable.

The weakest evidence is semantic parity beyond the exercised public/file-format
surface. It is mitigated by exact-source movement, 537 lane tests, 436 clean
candidate tests, all historical recovery injections, frozen V38 execution, and
public signature inventory. An untested private helper could still carry
legacy debt; that is not evidence that the monolith remains.

## Nonclaims And Handoff

No fresh scientific computation, model execution, numerical promotion,
publication action, product claim, network access, install, commit, or push was
performed. Historical Milestone 14 remains closed with its prior limits. There
is no automatic scientific successor.
