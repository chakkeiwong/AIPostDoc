# V37 Phase Result: Frontier Scheduler Ledger

Date: 2026-07-10

## Result

Accepted with limits as a local controller productization slice.

V37 implemented the first-class frontier ledger for `audit-replicate`:

- new required run artifact: `frontier_node_ledger.jsonl`;
- new CLI commands: `audit-replicate frontier-node`, `frontier-status`, and
  `scheduler-next`;
- validation for frontier node rows, duplicate node ids, malformed priorities,
  missing nonclaims, and stop-effect mismatches;
- stop-check integration that derives safe-frontier and senior-PI-boundary
  status from the ledger instead of trusting caller declarations;
- scheduler inspection that returns the highest-priority open safe/protected
  node without executing it.

## Objective Delta

The reader-facing V37 monograph now explains the concrete change: the frontier
is no longer a self-reported flag at stop time. It is durable ledger state. A
worker cannot declare all safe nodes closed while `frontier_node_ledger.jsonl`
still contains an open safe local node.

## Checks

- `python3 -m pytest tests/test_audit_replicate_cli.py -q`: 43 passed.
- `PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate --help`: passed.
- `PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate frontier-node --help`: passed.
- `PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate frontier-status --help`: passed.
- `PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate scheduler-next --help`: passed.
- `latexmk -pdf -interaction=nonstopmode bgs_replication_bumpy_ride_monograph_v37.tex`: passed.
- `pdftotext` and anchor scan: passed.

## Artifacts

- `src/dynaremcp/audit_replicate.py`
- `src/dynaremcp/cli.py`
- `tests/test_audit_replicate_cli.py`
- `docs/plans/bgs_process_history_v37_frontier_scheduler_ledger_subplan_2026_07_10.md`
- `bgs_replication_bumpy_ride_monograph_v37.tex`
- `bgs_replication_bumpy_ride_monograph_v37.pdf`
- `bgs_replication_bumpy_ride_monograph_v37_pdf_text.txt`

## Nonclaims

This is not product readiness, not live autonomous scheduling, not fresh BGS
runtime evidence, not universal paper replication, and not final BGS truth.
The remaining product frontier is the live supervised work loop that creates,
closes, and revisits frontier nodes over time.
