# BGS Process-History Full Corpus Phase 50 Subplan

## Phase Objective

Implement a local `audit-replicate foundation-workbench` scaffold surface. The
surface should create the concrete files named by the foundation contract so a
future source-led derivation pass has places to record source equation
sequences, notation, derivation obligations, assumptions, code/no-run
alignment, project deltas, and reader-comprehension repairs.

This is not a derivation phase.

## Entry Conditions

- Phase 47 created and validated `foundation_contract.json`.
- Phase 49 built V17 and selected the foundation workbench as the next safe
  local frontier.
- Public retrieval, pydsge/Dynare runtime, broad MCMC, source YAML/data/model
  edits, publication, and final scientific truth claims remain forbidden.

## Required Artifacts

```text
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
foundation/source_equation_sequence.json
foundation/source_grounded_notation_map.json
foundation/derivation_obligation_ledger.json
foundation/project_delta_map.json
foundation/reader_comprehension_repair_pass.json
inventories/assumption_inventory.json
code/code_or_no_run_alignment.json
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase50_result.md
```

## Required Checks, Tests, And Reviews

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_phase50_foundation_workbench_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate foundation-workbench /tmp/bgs_phase50_foundation_workbench_run
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_phase50_foundation_workbench_run
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller write and validate concrete foundation-workbench scaffold files without claiming that foundation derivation has been performed? |
| Baseline | Phase 47 contract records obligations but does not materialize their target files. |
| Primary criterion | Init and `foundation-workbench` write seven nested scaffold files; validation accepts honest scaffolds and rejects missing, malformed, or overclaiming scaffold files. |
| Veto diagnostics | Missing files, bad schema version, scaffold status not local-only, rows claiming completed source-derived derivation, missing nonclaims, or protected actions silently authorized. |
| Explanatory diagnostics | CLI payload counts, JSON content checks, pytest, py_compile, smoke validation. |
| Not concluded | Actual source equation extraction, completed foundation chapter, notation harmonization, executable baseline correctness, fresh pilot launch, product readiness, or final BGS truth. |

## Forbidden Claims And Actions

- Do not call scaffold rows source-derived, complete, accepted, or final.
- Do not use the workbench command to fetch sources, run code, or edit model
  files.
- Do not weaken the Phase 47 foundation contract.
- Do not claim product readiness, universal replication, exact BGS
  replication, final scientific truth, or committee acceptance.

## Exact Next-Phase Handoff Conditions

- The CLI can write the workbench files.
- The validator enforces their schema, local-only status, row shape, evidence
  placeholders, and nonclaims.
- The result record identifies the next safe frontier after the scaffold.

## Stop Conditions

- Stop only if the local files/tests cannot be made to validate without
  changing protected boundaries, or if a test failure reveals an unrelated
  dirty-worktree conflict that requires senior-PI direction.

## Skeptical Plan Audit

Pass with one correction: the phase must not be framed as foundation
generation. The right claim class is scaffold generation plus validation. The
planned artifacts answer the stated question because they directly create the
missing per-obligation slots and add validator checks that can veto overclaim.
