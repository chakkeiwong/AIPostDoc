# BGS Process-History Phase 33 Subplan: Human-Readable Report Blueprint Generator

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Phase Objective

Implement a local report-blueprint generator for `audit-replicate` run
directories. The blueprint records what a committee-readable scientific report
must contain, with enough structure that future controller phases cannot pass
by producing only governance files, ledgers, JSON schemas, or artifact counts.

## Entry Conditions

- Phase 30 V10 short-theme/tool-design monograph exists.
- Phase 31 state-machine and pilot-screening schemas exist.
- Phase 32 no-run certificate generator exists.
- Public retrieval and runtime remain unauthorized.
- The controller validates local run directories without launching a pilot.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase33_report_blueprint_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase33_result.md
```

Run-directory artifact:

```text
human_report_blueprint.json
```

## Required Checks

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase33_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-blueprint /tmp/bgs_audit_replicate_phase33_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_audit_replicate_phase33_smoke
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller preserve a human-readable report contract instead of only machine ledgers? |
| Baseline | BGS D447 final report and V10 process-history/tool-design chapters. |
| Primary pass criterion | `report-blueprint` writes a JSON blueprint; validator accepts the full blueprint and rejects weakened reader-facing or nonclaim fields; focused tests pass. |
| Veto diagnostics | Blueprint contains only governance artifacts, lacks report chapters, omits code/package evidence, omits best reconstruction/no-run status, omits figure/table/appendix status, or implies final truth/product readiness. |
| Explanatory diagnostics | JSON field coverage, focused pytest, py_compile, smoke command output. |
| Not concluded | Final report generated, report quality accepted, fresh pilot launched, product readiness, universal replication, final truth. |

## Forbidden Claims And Actions

- Do not browse, fetch, download, or run public-source retrieval.
- Do not run Dynare, pydsge, MCMC, posterior, or model diagnostics.
- Do not edit source model/YAML/data files.
- Do not claim the blueprint is a generated final report.
- Do not claim product readiness, universal replication, or final scientific truth.
- Do not use governance sections as sufficient report content.

## Exact Next-Phase Handoff Conditions

The phase may hand off when:

- `human_report_blueprint.json` is initialized and validated;
- CLI can refresh the blueprint;
- validation rejects missing reader chapters, missing evidence objects, missing
  anti-governance-substitution rule, and missing nonclaims;
- focused tests and mission-control validations pass.

## Stop Conditions

Valid stops:

- the phase closes with the required checks and result note;
- a genuine senior-PI decision boundary appears;
- declared budget frontier is reached with state preserved.

Invalid stops:

- the plan exists but implementation is open;
- a JSON file exists but validator ignores it;
- the run directory validates while the report blueprint lacks reader-facing
  chapters or nonclaims;
- one smoke command passes while corruption tests are missing.

## Skeptical Plan Audit

Verdict:

```text
PHASE33_PLAN_AUDIT_PASS_LOCAL_REPORT_BLUEPRINT_CONTRACT
```

The main risk is fake progress: a report-blueprint artifact could become a
pretty name for another governance ledger. The phase guards against that by
requiring reader-facing chapters, evidence objects for each chapter, explicit
anti-governance-substitution language, and corruption tests that fail closed
when those fields disappear.
