# Audit-Replicate Legacy Monolith Decomposition Runbook

Date: 2026-07-16  
Status: `COMPLETE_WITH_LIMITS`  
Execution mode: visible, foreground, and recoverable  
Master program: `../audit_replicate_legacy_monolith_decomposition_2026_07_16.md`

## Startup Gate

1. Validate Audit-Replicate mission control.
2. Record HEAD and dirty paths; preserve all other-lane changes.
3. Confirm the historical V38 fixture and protected AIpostdoc paths are clean.
4. Run `git diff --check`.
5. Record the structural inventory in `result.md`.

## Phase Loop

For D1-D5:

```text
PRECHECK
-> smallest structural edit
-> clean-process import
-> focused owner tests
-> compatibility tests
-> repair unchanged structural contract
-> phase ledger update
-> next dependency gate or stop handoff
```

Do not run phases detached or in copied workspaces. Large test output goes to a
declared `/tmp/audit_replicate_legacy_decomposition/` log and only bounded
failure tails are printed.

## Ownership Rules

- Each implementation function has one physical definition.
- The facade may re-export or delegate but may not duplicate logic.
- Cross-module imports are top-level when acyclic and function-local when they
  break a measured cycle.
- Private fault-injection tests patch the owning module.
- Public tests continue importing `dynaremcp.audit_replicate`.
- No new implementation imports `dynaremcp.audit_replicate`.

## Phase Gates

| Phase | Pass gate |
| --- | --- |
| D1 | inventory covers functions, public signatures, cross-edges, patch sites, and source-introspection tests |
| D2 | constants/storage have single owners; lock and atomic-write injections affect real lookups |
| D3 | initialization, replay, validation/status, writers, and builders import and pass focused tests |
| D4 | frontier, migration, and scheduler recovery/fault tests pass from owning modules |
| D5 | facade is thin; public parity, full lane, clean candidate, mission validation, and diff checks pass |

## Repair Loop

Classify failures as import-cycle, missing symbol, facade parity, monkeypatch
ownership, path-resolution, serialization drift, recovery regression, or
boundary violation. Patch only the smallest structural cause. A serialized
output change is a veto unless it is proven to restore baseline behavior.

## Verification Commands

Focused structural and compatibility gate:

```bash
PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q \
  tests/test_audit_core_architecture.py \
  tests/test_audit_replicate_cli.py \
  tests/test_audit_replicate_quarantine.py
```

Final gate uses the complete Audit-Replicate selection recorded in the prior
refactor runbook, plus a clean candidate containing only this lane's changes.

## Result And Stop Handoff

Maintain `result.md` with baseline, phase state, exact commands, repairs,
artifact paths, facade line count, function-owner inventory, test outcomes,
and nonclaims. On interruption, record the last completed phase, files changed,
failed command, durable log, safe resume point, and protected-path status.
