# Phase 47 Result: Foundation-Contract Hardening

Date: 2026-07-08

Parent plan:

```text
docs/plans/bgs_process_history_full_corpus_phase47_foundation_contract_hardening_subplan_2026_07_08.md
```

## Verdict

```text
complete_with_limits_foundation_contract_local_surface_hardened
```

Phase 47 closed the local controller gap where "foundation first" existed as a
phase-template rule and prose lesson, but not as a first-class run-directory
contract. The controller now creates, refreshes, and validates
`foundation_contract.json`.

## Implemented Delta

- `src/dynaremcp/audit_replicate.py`
  - creates `foundation_contract.json` during `audit-replicate init`;
  - validates the foundation contract during full run validation;
  - adds `write_foundation_contract`;
  - registers `local_foundation_contract_write` as a safe local action;
  - adds the foundation contract to report-blueprint evidence and
    state-machine evidence ledgers;
  - updates TD03 from partial to implemented local surface;
  - keeps TD04 partial because automatic equation/notation extraction is not
    implemented.
- `src/dynaremcp/cli.py`
  - exposes `dynaremcp audit-replicate foundation-contract <run_dir>`.
- `tests/test_audit_replicate_cli.py`
  - checks init creation and CLI refresh;
  - checks safe protected-action registration;
  - blocks malformed foundation contracts;
  - checks report-blueprint and traceability integration.
- Refreshed:
  - `docs/AIpostdoc/audit_replicate_controller/tool_design_requirement_traceability_matrix_2026_07_08.md`
  - `docs/AIpostdoc/audit_replicate_controller/tool_design_requirement_traceability_matrix_2026_07_08.json`

## Evidence Contract Result

Primary question: can the controller enforce foundation-first behavior as a
validated local contract rather than as a nice sentence?

Result: yes, for the local BGS replay/backtest surface. Validation now checks:

- selected foundation roles;
- foundation gate ordering before candidate, runtime, bridge, appendix, best
  reconstruction, and report gates;
- required obligations such as source equation sequence, notation map,
  derivation ledger, code/no-run alignment, project delta map, and reader
  repair;
- forbidden shortcuts such as broad debugging before foundation, synthetic
  foundation, artifact synthesis before foundation, and final truth/product
  claims from the contract;
- nonclaim preservation.

## Checks Run

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_phase47_traceability_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate foundation-contract /tmp/bgs_phase47_traceability_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate tool-traceability /tmp/bgs_phase47_traceability_run
```

Results:

```text
py_compile: passed
audit-replicate tests: 27 passed
lane mission-control validator: accepted
repository mission-control validator: accepted
foundation-contract probe: accepted
tool-traceability probe: accepted
traceability counts: 10 implemented, 3 partial, 1 blocked, 1 planned
```

## Remaining Limits

This phase does not implement automatic foundation generation, source-equation
extraction, notation extraction, code alignment, public retrieval, Dynare or
pydsge runtime, broad MCMC, product readiness, or universal paper replication.
It implements the local contract that blocks those later claims from being
made before the foundation gate is explicit.

## Next Frontier

V15 prose and readback still state the old traceability counts
`9 implemented / 4 partial`. The next safe local frontier is a V16
reader-facing monograph repair that integrates the foundation-contract lesson,
updates stale counts, and keeps the process-history/tool-design split
understandable to a human reader.
