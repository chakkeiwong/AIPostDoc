# BGS Process History V37 Frontier Scheduler Ledger Subplan

Date: 2026-07-10

## Phase Objective

Implement the first class `audit-replicate` frontier ledger and scheduler surface
so the controller can preserve open safe work, protected boundaries, true
blockers, and next-node recommendations as executable state rather than prose.

This implements the AI Junior PI mission-control question:

> Which proposal section, prototype object, or six-month roadmap milestone does
> this implement or protect?

Answer: it protects the proposal controller contract for persistent supervised
research blocks by making "continue safe work" and "do not stop early" a
validated run-directory object.

## Entry Conditions

- Mission control validation passed on 2026-07-10.
- V36 objective-delta validator exists and focused tests previously passed.
- Current task is local controller productization, not fresh BGS runtime,
  public retrieval, model-file edits, or product-readiness certification.
- Existing dirty worktree changes are preserved and not reverted.

## Skeptical Plan Audit

Wrong baseline risk: using the existing stop-check alone would keep the old
failure mode because it trusts caller-supplied safe-frontier status. Repair:
derive frontier status from a ledger of nodes and make stop-check reject
contradictory declarations.

Proxy metric risk: creating another JSONL file or PDF section could be mistaken
for autonomy. Repair: focused tests must prove open safe nodes block stopping,
closed safe nodes allow safe-frontier closure, protected nodes remain decision
boundaries, and malformed rows fail validation.

Hidden assumption risk: a scheduler surface could imply a live autonomous
long-running worker. Repair: every payload carries a nonclaim that this is a
local frontier-record and scheduler-inspection surface, not live execution.

Environment mismatch risk: this is a repository-local CLI/test change. No
network, Claude, GPU, Dynare, pydsge, MCMC, or model edits are required.

Audit verdict: proceed with local code, tests, PDF/readback, and close records.

## Evidence Contract

- Question: can `audit-replicate` represent the live frontier and prevent
  premature stopping when safe local work remains?
- Baseline/comparator: V36 stop-check plus objective-delta surface, which can
  record invalid stops but does not derive safe frontier state from node rows.
- Primary criterion: focused tests pass showing ledger-derived frontier status
  controls stop acceptance/rejection.
- Veto diagnostics: malformed frontier nodes pass validation; open safe nodes
  allow all-safe-closed stop declarations; protected nodes are treated as safe
  work; duplicate node IDs are allowed silently; existing V36 tests regress.
- Explanatory diagnostics: CLI help, status payload fields, V37 monograph
  section, rendered readback anchor scan.
- Not concluded: product readiness, live autonomous scheduling, universal paper
  replication, final BGS truth, or fresh scientific evidence.
- Preserving artifact: code changes in `src/dynaremcp/audit_replicate.py` and
  `src/dynaremcp/cli.py`, focused tests, V37 PDF/readback, and V37 phase notes.

## Required Artifacts

- `frontier_node_ledger.jsonl` in initialized run directories.
- CLI commands:
  - `audit-replicate frontier-node`
  - `audit-replicate frontier-status`
  - `audit-replicate scheduler-next`
- Validation for frontier-node rows.
- Stop-check integration that derives safe-frontier contradictions from the
  ledger.
- Focused regression tests.
- V37 monograph/PDF explaining the mechanism in reader-facing language.
- V37 phase result, readback review, and anti-regression gate result.

## Required Checks

- `python3 -m pytest tests/test_audit_replicate_cli.py -q`
- `PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate --help`
- `PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate frontier-node --help`
- `PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate frontier-status --help`
- `PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate scheduler-next --help`
- V37 LaTeX build and text extraction.
- V37 text anchor scan for frontier-ledger and invalid-stop language.

## Forbidden Claims And Actions

- Do not claim product readiness or live autonomous execution.
- Do not claim final BGS truth or universal paper replication capability.
- Do not run fresh BGS runtime, broad MCMC, pydsge, Dynare, network retrieval, or
  Claude review for this local implementation unless a new material blocker
  appears.
- Do not edit source YAML/data/model files.
- Do not revert unrelated dirty worktree changes.

## Handoff Conditions

The phase can close when code, tests, V37 PDF/readback, and V37 close notes show
that frontier nodes are validated, inspectable, scheduler-ranked, and consulted
by stop-check.

## Stop Conditions

Stop only if a repository state prevents local implementation, focused tests
expose a design flaw that cannot be repaired locally, or an action crosses a
runtime/network/external-disclosure/destructive boundary.
