# Phase 35 Result: Draft Report Scaffold Generator

Date: 2026-07-08

Parent plan:

```text
docs/plans/bgs_process_history_full_corpus_phase35_report_draft_scaffold_subplan_2026_07_08.md
```

Milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Verdict

```text
PHASE35_COMPLETE_WITH_LIMITS_DRAFT_SCAFFOLD_GENERATOR
```

Phase 35 implemented a local draft-scaffold command for the audit-replicate
controller. The command writes:

```text
report/human_report_draft_scaffold.md
```

The scaffold is explicitly draft-only. It is a writing surface, not a final
scientific report.

## Implemented Behavior

The CLI now accepts:

```text
dynaremcp audit-replicate report-draft-scaffold <run_dir>
```

The scaffold records:

- required BGS nonclaims;
- a draft-only warning;
- chapter placeholders;
- evidence checklists for each chapter;
- a required TODO telling the writer to replace placeholder text with
  reader-facing prose;
- a final boundary that the scaffold does not establish exact replication,
  scientific truth, product readiness, or committee acceptance.

## Validation Added

Validation rejects:

- missing scaffold file;
- missing draft-only boundary;
- missing placeholder status;
- missing evidence checklist;
- missing TODO placeholder;
- final-report, committee-readiness, product-readiness, or final-truth
  overclaims;
- missing required BGS nonclaims.

## Checks Run

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase35_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-draft-scaffold /tmp/bgs_audit_replicate_phase35_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_audit_replicate_phase35_smoke
```

Focused pytest result:

```text
18 passed
```

## Nonclaims

This phase does not claim:

- final report generation;
- report quality acceptance;
- committee submission readiness;
- fresh pilot launch;
- public retrieval authorization;
- Dynare, pydsge, posterior, MCMC, or model runtime authorization;
- exact replication;
- product readiness;
- universal paper replication;
- final scientific truth.

## Follow-Up Repair

The generic seven-chapter scaffold was useful but still too broad for the
senior-PI instruction to split the BGS process history into shorter themed
chapters followed by tool-design chapters. Phase 36 therefore repaired the
report architecture rather than treating this phase as final writing progress.
