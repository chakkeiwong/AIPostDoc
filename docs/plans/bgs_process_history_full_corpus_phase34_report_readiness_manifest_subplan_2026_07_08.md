# BGS Process-History Phase 34 Subplan: Report Readiness Manifest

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

Implement a local report-readiness manifest for `audit-replicate` run
directories. The manifest reads the human report blueprint, checks whether the
required evidence objects are present, and records the difference between an
evidence-backed chapter contract and actual reader-facing report prose.

## Entry Conditions

- Phase 33 report blueprint exists.
- Public retrieval and runtime remain unauthorized.
- The controller validates local run directories.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase34_report_readiness_manifest_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
src/dynaremcp/cli.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase34_result.md
```

Run-directory artifact:

```text
human_report_readiness.json
```

## Required Checks

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase34_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-readiness /tmp/bgs_audit_replicate_phase34_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_audit_replicate_phase34_smoke
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller make the gap between a report contract and an actual report visible? |
| Baseline | Phase 33 human report blueprint. |
| Primary pass criterion | `report-readiness` writes a manifest; validator accepts honest evidence-only statuses and rejects generated-report overclaims; focused tests pass. |
| Veto diagnostics | Manifest claims final report generated, omits chapter statuses, omits evidence presence, omits next report-writing action, or loses nonclaims. |
| Explanatory diagnostics | JSON field coverage, focused pytest, py_compile, smoke command output. |
| Not concluded | Final report generated, report quality accepted, fresh pilot launched, product readiness, universal replication, final truth. |

## Forbidden Claims And Actions

- Do not browse, fetch, download, or run public-source retrieval.
- Do not run Dynare, pydsge, MCMC, posterior, or model diagnostics.
- Do not edit source model/YAML/data files.
- Do not claim the readiness manifest is report generation.
- Do not claim chapters are reader-prose-populated unless actual report prose
  artifacts exist and are validated.

## Handoff Conditions

The phase may hand off when:

- `human_report_readiness.json` is initialized and validated;
- CLI can refresh it;
- validation rejects generated-report overclaims and missing chapter statuses;
- focused tests and mission-control validations pass.

## Skeptical Plan Audit

Verdict:

```text
PHASE34_PLAN_AUDIT_PASS_LOCAL_REPORT_READINESS_GAP_SURFACE
```

The main risk is again fake completion. The manifest must not say the report is
done merely because the blueprint and evidence objects exist. It must preserve
the gap: contracted and evidence-backed is not the same as reader-facing prose.
