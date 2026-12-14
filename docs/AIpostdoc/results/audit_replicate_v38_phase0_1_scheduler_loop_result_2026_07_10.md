# Audit-Replicate V38 Phase 0-1 Scheduler Loop Result

Date: 2026-07-10

## Scope

This result closes the bounded local V38 Phase 0-1 implementation slice:

- freeze the V37 frontier-ledger baseline into a V38 gap ledger;
- implement one deterministic local `audit-replicate scheduler-run` step;
- validate scheduler progress and heartbeat ledgers;
- add focused tests for continue, close, invalid-stop, closed-frontier stop, and
  budget-frontier stop behavior.

This slice did not launch real workers, web retrieval, Dynare, pydsge, MCMC, or
external disclosure, and did not edit source model/data/YAML files.

## Implemented Local Behavior

The `audit-replicate` run directory now includes:

- `scheduler_progress_ledger.jsonl`;
- `scheduler_heartbeat.jsonl`.

The new command:

```text
audit-replicate scheduler-run RUN_DIR --mode {continue_once,close_selected_node,attempt_stop}
```

does the following locally:

- `continue_once`: selects the highest-priority open safe-local frontier node
  and records a progress row plus heartbeat.
- `close_selected_node`: closes a selected safe-local frontier node and
  recomputes ledger-derived frontier status.
- `attempt_stop`: derives safe-frontier and senior-PI-boundary status from
  `frontier_node_ledger.jsonl`, then calls the existing stop-check logic before
  accepting or blocking the stop.

The protected-action scope now explicitly includes `local_scheduler_run`, so
the local scheduler command is covered by the run-directory authorization
contract.

## Evidence

Checks run:

```text
python3 docs/AIpostdoc/validate_mission_control.py
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate scheduler-run --help
python3 -m pytest tests/test_audit_replicate_cli.py -q
```

Results:

```text
mission-control validation: accepted
py_compile: passed
scheduler-run help: rendered
tests/test_audit_replicate_cli.py: 49 passed
```

Targeted probe behavior:

- a fresh run directory validates with the new scheduler ledgers present;
- `scheduler-run --mode continue_once` accepts and records
  `continued_safe_local_node`;
- `scheduler-run --mode attempt_stop` with an open safe node and no budget
  frontier blocks with `blocked_invalid_stop`;
- focused tests also cover closing a safe node, accepting a closed-safe-frontier
  stop, and accepting a budget-frontier close with state preserved.

## Remaining Gaps

Closed for this local slice:

- G1: live supervised scheduler loop missing, limited to deterministic local
  scheduler behavior.

Still open for later phases:

- G2: worker output to typed frontier-node discovery;
- G3: forced stop-check before final-response packet generation;
- G4: protected-boundary continuation across safe adjacent work;
- G5: real worker integration behind explicit authorization;
- G6: fresh small-paper pilot;
- G7: product-readiness and benchmark evaluation.

## Nonclaims

This result does not claim product readiness, funding readiness, scientific
correctness, benchmark victory, live real-agent autonomy, universal paper
replication, or unsupervised safety beyond the local deterministic fixtures.
