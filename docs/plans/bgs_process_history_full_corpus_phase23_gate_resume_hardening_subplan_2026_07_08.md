# BGS Process-History Phase 23 Subplan: Gate Engine And Resume Status Hardening

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_02_cli_contract_and_run_directory
```

## Phase Objective

Harden the minimal BGS audit-replicate run-directory substrate so the run can
be resumed or inspected after interruption without relying on conversation
memory. The practical target is a small gate engine for the D447 replay
backtest: report current state, validate gate order, and refuse suspicious
state transitions.

## Entry Conditions Inherited From Phase 22

- `dynaremcp audit-replicate init --paper BGS --out <run_dir>` exists.
- `dynaremcp audit-replicate validate <run_dir>` exists.
- Phase 22 result records that the command is an init/validate skeleton only.
- `arc_milestone_02_cli_contract_and_run_directory` remains in progress
  because resume behavior and gate-transition validation are not complete.

## Required Artifacts

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/state.json
docs/AIpostdoc/audit_replicate_controller/milestones.json
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase23_result.md
```

## Required Checks, Tests, And Reviews

Run focused tests:

```text
python3 -m pytest tests/test_audit_replicate_cli.py
```

Run compile check:

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
```

Run mission-control validators:

```text
python3 docs/AIpostdoc/validate_mission_control.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
```

Run local smoke checks in `/tmp`:

```text
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate status <run_dir>
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate resume <run_dir>
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can a BGS replay/backtest run directory report its current state and block unsafe or incoherent gate transitions after interruption? |
| Baseline | Phase 22 init/validate skeleton over D447 seed evidence. |
| Primary pass criterion | `status` accepts valid run directories and `resume` accepts only when validation and gate-transition checks pass. |
| Veto diagnostics | Unknown current gate accepted; noncontiguous accepted gates accepted; missing state accepted; nonclaims dropped; resume claims fresh runtime or model execution. |
| Explanatory diagnostics | Accepted/blocked gate counts, next frontier, resume recommendation, validation error list. |
| Not concluded | Product readiness, generic paper replication, fresh BGS scientific evidence, runtime execution, model correctness, or autonomous long-run capability. |
| Preserving artifact | Phase 23 result note plus focused test output. |

## Forbidden Claims And Actions

- Do not run pydsge, Dynare, MCMC, posterior, or model diagnostics.
- Do not edit BGS source YAML/data/model files.
- Do not fetch external sources.
- Do not claim the generic audit-replicate controller is complete.
- Do not claim product readiness or fresh BGS scientific progress.

## Exact Next-Phase Handoff Conditions

Phase 23 hands off when the CLI can:

- emit status for a valid run;
- emit resume payload for a valid run;
- block missing `controller_state.json`;
- block unknown `current_gate`;
- block noncontiguous or premature gate acceptance;
- preserve all D447 nonclaims.

If accepted, the next frontier is Phase 24: replay-adapter mapping from D447
artifacts to the default workflow spine and phase ledger, still without fresh
runtime execution.

## Stop Conditions

Valid stops:

- focused tests and smoke checks pass, and Phase 23 result records limits;
- a real implementation blocker appears.

Invalid stops:

- status prints a payload but resume does not validate transitions;
- resume accepts corrupted state;
- tests cover only the happy path;
- product or scientific claims are made from this local control slice.

## Skeptical Plan Audit

Verdict:

```text
PHASE23_PLAN_AUDIT_PASS_NARROW_RESUME_GATE_HARDENING
```

The plan answers the active milestone requirement for resume/state behavior
without crossing into runtime science. The main risk is governance theater:
printing status is not useful if it cannot veto incoherent state. The tests
therefore must include deliberately corrupted gate/state cases and must require
blocking behavior.
