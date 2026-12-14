# Audit-Replicate Legacy Monolith Decomposition Program

Date: 2026-07-16  
Lane: `audit_replicate_controller` only  
Status: `COMPLETE_WITH_LIMITS`  
Supervisor/executor: Codex  
Execution runbook: `audit_replicate_legacy_monolith_decomposition_2026_07_16/runbook.md`

## Objective

Replace the 15,817-line implementation in
`src/dynaremcp/audit_replicate.py` with cohesive implementation modules while
retaining that path as the stable compatibility facade. Preserve public
callables, serialized schemas, run-directory behavior, recovery semantics,
CLI behavior, and historical evidence boundaries.

This is an engineering-maintainability program. It does not reopen historical
scientific runs, create Milestone 15, or promote a scientific or product claim.

## Baseline Audit

- `audit_replicate.py`: 15,817 lines, 347 module-level functions, 35 public
  callables, and 870 internal function-call edges;
- no recursive function strongly connected component was found;
- feature-level module groups do have bidirectional dependencies, so ordinary
  top-level cross-imports would create cycles;
- tests intentionally fault-inject private storage, transaction, migration, and
  scheduler helpers through the old module namespace;
- the V38 golden fixture executes a frozen historical Git blob and must remain
  historical evidence rather than be regenerated from the new facade;
- `audit_replicate_quarantine.py` imports controller operations and the shared
  mutation lock from the old module.

## Target Architecture

`src/dynaremcp/audit/legacy/` owns the historical controller implementation:

| Module | Ownership |
| --- | --- |
| `constants.py` | schemas, paths, statuses, fixed policy data |
| `storage.py` | lock, atomic I/O, canonical JSON/JSONL, filesystem helpers |
| `initialization.py` | BGS/generic initialization and run substrate payloads |
| `reviewed_evidence.py` | reviewed-package replay and transaction recovery |
| `validation.py` | top-level generic/BGS validation |
| `scientific_validation.py` | scientific object, bridge, foundation, and frontier validators |
| `scheduler_validation.py` | scheduler ledger, heartbeat, and operation-correlation validators |
| `governance_validation.py` | phase, authorization, protected-action, and state-machine validators |
| `report_validation.py` | no-run, report, traceability, and manual validators |
| `status.py` | status, resume, and gate-transition reporting |
| `writers.py` | bounded artifact and ledger writers |
| `frontier.py` | stop checks, close, and transition recovery |
| `frontier_projection.py` | frontier projection, migration validation, and close-result builders |
| `migration.py` | V39 migration transaction and recovery |
| `scheduler.py` | scheduler selection, transaction, recovery, and progress |
| `artifacts.py` | core deterministic payload and record builders |
| `scientific_artifacts.py` | scientific ladder, foundation, policy, and reconstruction builders |
| `report_artifacts.py` | report, traceability, and implementation-manual builders |

Cross-feature calls use explicit function-local imports where a top-level
import would form a cycle. Constants and storage primitives have single owners.
`audit_replicate.py` contains only compatibility exports and no implementation
body. New code must import the owning module rather than add behavior to the
facade.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the legacy implementation be decomposed into cohesive modules without changing its observable behavior or evidence claims? |
| Baseline | Current uncommitted candidate at Git baseline `9e26921acb621f5edda190412b7b90fb360a8169`, including the accepted generic-core work. |
| Primary criterion | `audit_replicate.py` is a thin facade, implementation functions have one owning module, and the complete Audit-Replicate suite passes. |
| Vetoes | duplicated implementation bodies; facade retains feature logic; circular import; public callable disappears or changes signature; golden V38 evidence is rewritten; serialized output drift without explicit repair evidence; recovery/fault-injection regression; other-lane mutation. |
| Explanatory only | line count, module count, import time, test count, and diff size. |
| Not concluded | fresh replication, scientific correctness beyond prior evidence, product readiness, universal capability, publication readiness, or removal of all legacy design debt. |
| Durable result | this plan, runbook, implementation modules, architecture/compatibility tests, and consolidated result. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Thin facade at the old path | user requirement and import inventory | preserves callers while implementation moves | facade becomes a second implementation | AST facade-body test | required design |
| Exact-source first extraction | high-risk 347-function baseline | minimizes semantic drift | arbitrary grouping preserves poor cohesion | module ownership review and size scan | migration strategy |
| Function-local cross-feature imports | measured bidirectional feature dependencies | avoids import cycles while keeping dependencies explicit | imports become scattered or runtime-only failures appear | clean-process import plus full tests | transitional reviewed design |
| Private fault injection moves to owner | tests patch internal transaction boundaries | patch must affect the function's real global lookup | tests patch inert facade aliases | focused injected-crash suite | required test repair |
| Historical frozen blob remains untouched | V38 fixture contract | it tests historical behavior | fixture is silently regenerated from new code | fixture hash and Git status | fixed boundary |
| No behavior cleanup during movement | decomposition objective | separates structural from semantic risk | existing oddity is accidentally changed | parity and fixture tests | scope restriction |

## Skeptical Preflight

The following approaches fail the objective and are forbidden:

- moving the entire file unchanged to one new module;
- copying the implementation and leaving both copies live;
- creating dynamic namespace injection that hides dependencies;
- declaring success from import checks or line count alone;
- preserving private test monkeypatch locations when they no longer own the
  patched lookup;
- mixing scientific or serialized-contract changes into the structural move.

The plan passes preflight because the decomposition is bound to the actual call
graph, gives every function one owner, makes cycles explicit through local
bridges, and requires fault-injection plus full compatibility evidence.

## Phases

### D1: Inventory And Extraction Contract

Record public signatures, constants used outside the module, function owners,
cross-module edges, source-introspection tests, private patch sites, and frozen
fixture boundaries. Add an architecture test that fails while the facade still
contains implementation bodies.

### D2: Shared Substrate

Extract constants and storage/locking primitives. Redirect quarantine to the
shared owner. Move storage fault-injection tests to that owner. Run lock,
initialization, quarantine, and architecture tests.

### D3: Read/Write And Reviewed-Evidence Services

Extract initialization, reviewed-evidence replay, validation/status, bounded
writers, deterministic artifact builders, and their local cross-feature
bridges. Preserve adapter subprocess path resolution and repository-root
resolution explicitly.

### D4: Frontier, Migration, And Scheduler

Extract frontier projection/transition, V39 migration, and scheduler
transactions. Move every private fault injection to the function's owning
module and rerun interruption/recovery tests.

### D5: Thin Facade And Release Gate

Replace `audit_replicate.py` with compatibility exports only. Verify public
signature parity, one-owner function inventory, import-cycle absence, complete
Audit-Replicate tests, clean candidate, mission control, and diff hygiene.

## Completion Conditions

- `audit_replicate.py` has no implementation function body beyond delegation or
  export helpers and is small enough to audit directly;
- all 35 public callables remain importable with their baseline signatures;
- all externally used constants remain importable from the facade;
- every former implementation function has exactly one owner under
  `dynaremcp.audit.legacy`;
- no implementation module imports the facade;
- quarantine imports owners directly;
- focused crash/recovery, legacy CLI, quarantine, generic-core, full lane, and
  clean-candidate checks pass;
- no protected other-lane or historical fixture changed.

## Stop Conditions

Stop if decomposition requires a serialized-contract change, historical fixture
rewrite, scientific interpretation, another-lane edit, destructive action, or
unapproved model/runtime/network/install work. A repairable import, ownership,
or test-location defect stays inside the repair loop.

## Program Close

The program completed on 2026-07-16. `audit_replicate.py` is now a 56-line
compatibility facade; 347 implementation functions have one owner across 18
modules under `dynaremcp.audit.legacy`; all 35 historical public callables
remain importable; and quarantine imports implementation owners directly.

The final working-tree lane gate passed 537 tests. A clean Git candidate with
only this lane overlaid passed 436 controller/core/quarantine tests, and its
wheel contained the facade plus all 18 implementation modules. Mission-control
and scientific-control checks remained green. Details and limits are recorded
in `audit_replicate_legacy_monolith_decomposition_2026_07_16/result.md`.

This close is engineering-only. The private monkeypatch forwarding table in
the facade is retained for historical fault-injection compatibility, and the
largest owner module remains 1,758 lines. Neither limitation restores a
monolith or blocks current maintenance, but both are explicit residual debt.
