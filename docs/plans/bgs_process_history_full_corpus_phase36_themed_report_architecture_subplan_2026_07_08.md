# BGS Process-History Phase 36 Subplan: Themed Report Architecture Repair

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

Repair the audit-replicate report blueprint and draft scaffold so the writing
surface matches the senior-PI instruction: many shorter, themed process-history
chapters first, followed by several tool-design chapters. The generated
scaffold must help a future writer tell the BGS process as a readable story and
then translate the lessons into concrete tool requirements.

## Entry Conditions

- Phase 33 report blueprint exists.
- Phase 34 report readiness manifest exists.
- Phase 35 draft scaffold command exists but is too generic for the requested
  chapter architecture.
- Public retrieval, model runtime, posterior sampling, and publication actions
  remain unauthorized.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase36_themed_report_architecture_subplan_2026_07_08.md
src/dynaremcp/audit_replicate.py
tests/test_audit_replicate_cli.py
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase35_result.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase36_result.md
```

Run-directory artifact:

```text
report/human_report_draft_scaffold.md
```

## Required Checks

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase36_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-blueprint /tmp/bgs_audit_replicate_phase36_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-readiness /tmp/bgs_audit_replicate_phase36_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-draft-scaffold /tmp/bgs_audit_replicate_phase36_smoke
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_audit_replicate_phase36_smoke
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller force the human report scaffold to split BGS process history into short themed chapters, then tool-design chapters, instead of producing a generic governance skeleton? |
| Baseline | Phase 35 generic seven-chapter report scaffold. |
| Primary pass criterion | Blueprint and scaffold contain separate ordered process-history and tool-design chapter groups; validator enforces the groups, draft-only labels, anti-padding rules, anti-artifact-table rules, evidence checklists, and nonclaims. |
| Veto diagnostics | Scaffold has only generic broad chapters; tool design is absent; process history is not first; raw artifact inventory/page-count padding is treated as substance; final-report/product/scientific-truth overclaims appear. |
| Explanatory diagnostics | Focused pytest, py_compile, smoke command output, mission-control validators. |
| Not concluded | Final human report quality, product readiness, fresh pilot launch, universal replication capability, final BGS truth, or committee submission readiness. |

## Forbidden Claims And Actions

- Do not browse, fetch, download, or run public-source retrieval.
- Do not run Dynare, pydsge, MCMC, posterior, or model diagnostics.
- Do not edit source model/YAML/data files.
- Do not claim the scaffold is a final report.
- Do not claim committee submission readiness, product readiness, universal
  replication, or final scientific truth.

## Handoff Conditions

The phase may hand off when:

- generated report blueprint has process-history chapters before tool-design
  chapters;
- generated report scaffold contains the same architecture and explicit
  writing obligations for each chapter group;
- validator rejects missing chapter groups, missing anti-padding guidance,
  missing nonclaims, and final-report overclaims;
- focused tests and mission-control validations pass.

## Skeptical Plan Audit

Verdict:

```text
PHASE36_PLAN_AUDIT_PASS_THEMED_ARCHITECTURE_REPAIR
```

The material risk is cosmetic compliance: adding headings without making the
future report more readable. The phase addresses this by requiring each
process-history chapter to include a reader lesson and each tool-design chapter
to translate a BGS failure mode into a concrete controller design obligation.
The validator will enforce the architecture and guard against appendix padding
or raw artifact-list substitution.
