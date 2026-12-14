# Audit-Replicate BGS Process-History Monograph Plan

Date: 2026-07-07

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Objective

Write a reader-facing LaTeX/PDF monograph that documents the whole BGS
replication-and-audit journey as a human story: the background, false starts,
repeated execution failures, foundation-first repair, pydsge remedial work,
Dynare object construction, OBC/OccBin boundary, appendix I--L reconstruction,
MathDevMCP audit, and lessons for the future one-command audit-replicate tool.

This document is a process-history and tool-design memory artifact. It is not
the final BGS scientific report and not the audit-replicate implementation.

## Reader

A senior PI, first-year PhD student, or future tool developer who has not lived
inside the BGS thread and does not know the paper, DSGE reconstruction, pydsge,
Dynare, OccBin, or the repo-specific history.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can we turn the long manual BGS trace into a human-readable story that preserves the scientific and operational lessons needed to build the future audit-replicate tool? |
| Baseline | D447 final BGS report package, D429/D446 master programs, the older 8-page humorous retrospective, and the audit-replicate lane mission-control files. |
| Primary pass criterion | A compiled PDF exists, is readable as a narrative document, explains BGS background before process details, and records the main failures and repairs without replacing the story by governance artifacts. |
| Veto diagnostics | Tiny note disguised as 100-page monograph; artifact inventory substituted for explanation; final BGS truth claim; upstream pydsge repair claim; exact appendix/OBC replication claim; no PDF build; no honest page-count/status label. |
| Explanatory diagnostics | Page count, text extraction, chapter list, phrase checks for major story elements. |
| Not concluded | Product readiness, universal paper replication, final BGS truth, exact same-object appendix replication, exact structural OBC validation, or upstream pydsge correctness. |
| Preserving artifact | `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/` |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Treat D447 as the scientific endpoint witness | D447 final package and readout | It is the current best final-report package | Could over-import scientific report prose into process story | Narrative chapters must introduce background and lessons first | Baseline witness |
| Use older humorous retrospective as tone seed only | Existing 8-page retrospective | It captures useful humor but is too short and outdated | New document could become a light anecdote instead of complete memory | Chapter outline must cover pydsge, Dynare, OBC, appendices, final report, tool lessons | Reviewed baseline |
| Build a substantial first draft now | User asks for 100--200 pages | A single pass should create a real artifact but not overclaim if short | Agent could pretend a partial draft meets the final standard | Record page count and status after build | Hypothesis |
| Avoid governance style in the main text | User instruction | Reader-facing story is the goal | The document could become another plan/report ledger | Phrase scan and common-sense readback | Reviewed default |
| Preserve nonclaims | D447 and lane mission control | Prevents unfair accusations or product claims | Story tone could overstate findings | Nonclaim chapter and final boundary check | Reviewed default |

## Skeptical Plan Audit

Verdict before execution:

```text
PLAN_AUDIT_PASS_WITH_PAGE_COUNT_HONESTY_REQUIREMENT
```

The plan is viable because it starts from the current mission-control lane,
uses D447 as the scientific witness, and creates a reader-facing process
monograph rather than another scientific report. The material risk is that the
first draft may not reach the eventual 100--200 page standard. The mitigation is
to build and report the actual PDF page count, label the output honestly, and
preserve a revision backlog if the first draft is not long or complete enough.

## Planned Artifacts

Directory:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/
```

Files:

```text
bgs_replication_bumpy_ride_monograph.tex
bgs_replication_bumpy_ride_monograph.pdf
bgs_replication_bumpy_ride_monograph_pdf_text.txt
build_log.txt
result_note.md
```

## Chapter Plan

1. Prologue: why the one-command dream is tempting and dangerous.
2. BGS in plain language.
3. The first wrong road: debugging before understanding.
4. The foundation-first turn: GK, SW, OccBin, Boehl/OBC.
5. The candidate tree as scientific forensics.
6. The pydsge repair story.
7. The Dynare bridge story.
8. Synthetic data, posterior geometry, and why matching code is not enough.
9. OBC/OccBin and the accepted-approximation boundary.
10. Published figures, tables, and appendix I--L.
11. MathDevMCP and the difference between audit aid and proof oracle.
12. The repeated failure modes of the human-agent collaboration.
13. Design lessons for the future audit-replicate controller.
14. Epilogue and memory checklist.

## Local Checks

- Compile with `latexmk -pdf`.
- Run `pdfinfo` and record page count.
- Extract text with `pdftotext`.
- Phrase-check for: pydsge, Dynare, OccBin, Appendix I, Appendix L,
  MathDevMCP, final BGS truth, upstream pydsge, exact structural OBC.

## Stop Conditions

Stop only after producing the PDF and result note, or if LaTeX compilation
cannot be repaired in this turn. If the page target is not met, record that as a
draft limitation, not as completion of the 100--200 page final standard.
