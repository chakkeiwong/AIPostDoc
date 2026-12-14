# BGS Process-History Phase 35 Subplan: Draft Report Scaffold Generator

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

Implement a local draft report scaffold generator. The scaffold is a
human-readable markdown writing aid built from the validated report blueprint
and readiness manifest. It must help future report-writing work begin in the
right chapter structure while refusing to masquerade as the final report.

## Entry Conditions

- Phase 33 report blueprint exists.
- Phase 34 report readiness manifest exists.
- Public retrieval and runtime remain unauthorized.
- The controller validates local run directories.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase35_report_draft_scaffold_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase35_result.md
```

Run-directory artifact:

```text
report/human_report_draft_scaffold.md
```

## Required Checks

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase35_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-draft-scaffold /tmp/bgs_audit_replicate_phase35_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_audit_replicate_phase35_smoke
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller create a useful report-writing scaffold without pretending the report is done? |
| Baseline | Phase 33 blueprint and Phase 34 readiness manifest. |
| Primary pass criterion | `report-draft-scaffold` writes markdown; validator accepts honest draft-only content and rejects final-report overclaim or missing nonclaims; focused tests pass. |
| Veto diagnostics | Scaffold lacks draft-only boundary, lacks chapter placeholders, omits evidence checklists, omits nonclaims, or claims final report/committee readiness/product readiness/final truth. |
| Explanatory diagnostics | Markdown content checks, focused pytest, py_compile, smoke command output. |
| Not concluded | Final report generated, report quality accepted, fresh pilot launched, product readiness, universal replication, final truth. |

## Forbidden Claims And Actions

- Do not browse, fetch, download, or run public-source retrieval.
- Do not run Dynare, pydsge, MCMC, posterior, or model diagnostics.
- Do not edit source model/YAML/data files.
- Do not claim the scaffold is a final report.
- Do not claim committee submission readiness, product readiness, universal
  replication, or final scientific truth.

## Handoff Conditions

The phase may hand off when:

- `report/human_report_draft_scaffold.md` is generated and validated;
- validation rejects missing draft-only labels, missing placeholders, missing
  evidence checklists, missing nonclaims, and final-report overclaims;
- focused tests and mission-control validations pass.

## Skeptical Plan Audit

Verdict:

```text
PHASE35_PLAN_AUDIT_PASS_DRAFT_ONLY_REPORT_SCAFFOLD
```

The risk is that a readable scaffold will be mistaken for report completion.
The phase avoids that by requiring explicit draft-only labels and placeholders
in every chapter and by validating that final-report/product/scientific-truth
claims are absent.
