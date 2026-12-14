# Phase 36 Result: Themed Report Architecture Repair

Date: 2026-07-08

Parent plan:

```text
docs/plans/bgs_process_history_full_corpus_phase36_themed_report_architecture_subplan_2026_07_08.md
```

Milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Verdict

```text
PHASE36_COMPLETE_WITH_LIMITS_THEMED_PROCESS_HISTORY_AND_TOOL_DESIGN_SCAFFOLD
```

Phase 36 repaired the report blueprint and draft scaffold so they now enforce
the requested architecture:

```text
short themed process-history chapters
-> tool-design chapters
```

This is a controller/report-architecture repair. It is not a completed
human-readable monograph.

## Implemented Behavior

The human report blueprint now contains:

- 7 process-history chapters;
- 6 tool-design chapters;
- explicit `chapter_group` fields;
- human chapter titles;
- chapter themes;
- an architecture rule requiring process history first and tool design second;
- an anti-padding rule that treats raw inventories, long file-name tables,
  governance ledgers, and page-count appendices as sidecar evidence rather than
  chapter substance.

The generated scaffold now opens with:

```text
Chapter architecture: short themed process-history chapters first, then tool-design chapters.
```

Each process-history chapter must:

- open with the human research situation, not an artifact name;
- explain the original belief, what went wrong, how the team noticed, and what
  changed next;
- end with the lesson that the future tool must remember.

Each tool-design chapter must:

- state the BGS failure mode motivating the tool feature;
- specify the controller state, gate, command, or report object needed to
  prevent recurrence;
- state what evidence would show the feature works on a fresh paper.

## Chapter Architecture

Process-history chapters:

1. Why BGS Became The Test Case
2. The Short-Run Failure
3. The Foundation-First Turning Point
4. Candidate Trees And Bold Conjectures
5. Code Forensics And Execution Routes
6. Validation Lanes And Appendix I-L
7. Reader Repair And Final Verdict Pressure

Tool-design chapters:

1. Tool Design: Intake, Scope, And Corpus
2. Tool Design: Foundation And Derivation
3. Tool Design: Candidate Trees And Repair Loops
4. Tool Design: Runtime, Validation, And No-Run Certificates
5. Tool Design: Final Reports And Reviewers
6. From BGS To A One-Command Tool

## Validation Added

Validation now rejects:

- missing chapter architecture;
- wrong group order;
- missing process-history chapters;
- missing tool-design chapters;
- missing chapter title, group, or theme;
- missing `short_themed_chapter` or `lesson_or_design_requirement` obligations;
- scaffold text missing the architecture, anti-padding rule, process-history
  rule, tool-design rule, writing obligations, required nonclaims, or chapter
  IDs;
- final-report, committee-readiness, product-readiness, or final-truth
  overclaims.

## Checks Run

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate init --paper BGS --out /tmp/bgs_audit_replicate_phase36_smoke2
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-blueprint /tmp/bgs_audit_replicate_phase36_smoke2
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-readiness /tmp/bgs_audit_replicate_phase36_smoke2
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate report-draft-scaffold /tmp/bgs_audit_replicate_phase36_smoke2
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate validate /tmp/bgs_audit_replicate_phase36_smoke2
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Focused pytest result:

```text
18 passed
```

Both mission-control validators accepted.

## Nonclaims

This phase does not claim:

- the process-history monograph is complete;
- the final human report is generated;
- the future one-command tool is product-ready;
- a fresh pilot has been launched;
- public retrieval or runtime has been authorized;
- exact BGS replication or final BGS truth;
- committee submission readiness.

## Next Frontier

The next local-only frontier is to either:

- write a small content-population prototype that turns one process-history
  scaffold chapter into real prose from accepted BGS episode evidence, while
  preserving draft-only labels; or
- request explicit authorization for a bounded fresh-pilot public-source and
  runtime test of the audit-replicate controller.
