# BGS Process-History Full-Corpus Phase 6 Outline And Crosswalk Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase:

```text
PHASE5_COMPLETE_CROSS_EPISODE_LESSON_MATRIX_READY_FOR_PHASE6
```

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Phase Objective

Design the V3 process-history monograph from accepted episode dossiers and
cross-episode lessons. The output is a chapter outline plus a
chapter-dossier crosswalk that says what each chapter teaches, which dossiers
and lesson rows support it, and which claims it must not make.

This phase does not write the full monograph. It authorizes the shape of the
Phase 7 rewrite only if every planned chapter is grounded in accepted dossiers
and Phase 5 lessons.

## Entry Conditions

- Phase 4 episode dossier coverage is complete.
- Phase 5 lesson matrix and synthesis exist.
- The current active lane milestone remains
  `arc_milestone_01_bgs_backtest_specification`.
- The master program still forbids final monograph prose before Phase 6
  outline and crosswalk.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/monograph_outline.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/chapter_dossier_crosswalk.tsv
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase6_result.md
```

The crosswalk must include:

- chapter ID;
- chapter title;
- reader job;
- supporting dossiers;
- supporting lesson rows;
- expected technical/background load;
- required human-readable examples;
- forbidden padding;
- nonclaim boundary.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What chapter structure can turn the accepted episode dossiers and lesson matrix into a coherent, human-readable process-history monograph? |
| Baseline | Phase 4 dossiers plus Phase 5 lesson matrix, not raw artifact directories and not the V2 draft. |
| Primary criterion | Every planned chapter cites at least one accepted dossier and at least one Phase 5 lesson row, and explains what a reader will learn. |
| Veto diagnostics | Chapter exists because a folder exists; chapter relies on raw artifact volume; chapter uses internal labels without explanation; appendix planned as page filler; final prose written before crosswalk acceptance; chapter duplicates another chapter without new reader job. |
| Explanatory diagnostics | Number of chapters, dossier coverage, lesson coverage, reader jobs, appendix length discipline, Phase 7 writing order. |
| Not concluded | Final monograph readiness, full prose completion, full corpus absorption, BGS truth, product readiness, or universal audit-replicate capability. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Organize by reader learning arc, not artifact chronology alone | Phase 5 synthesis | A readable book needs a story arc, while still preserving evidence grounding. | The outline could distort history or hide chronology. | Crosswalk must cite dossiers and include a chronology appendix/section if needed. | hypothesis with check |
| Keep appendices short and explanatory | User instruction and master program | Avoids V1 witness-plate padding. | Important evidence could be hidden from readers. | Sidecars preserve evidence; appendices include only human-readable support. | reviewed default |
| Include both science and agent-process chapters | Phase 5 matrix | The monograph is about BGS and the AI-postdoc learning process. | Too much process could crowd out the science. | Each chapter must state reader job and technical/background load. | reviewed default |
| Defer full prose to Phase 7 | Master program | Prevents plausible story from outrunning the outline. | Phase 6 may feel incomplete. | Phase 6 result must explicitly hand off to Phase 7. | reviewed default |

## Skeptical Plan Audit

Verdict:

```text
PHASE6_PLAN_PASS_WITH_CROSSWALK_BEFORE_PROSE
```

The main risk is that the outline becomes a disguised monograph rewrite. The
repair is to keep Phase 6 at the level of chapter jobs, evidence support,
lesson support, and nonclaims.

The second risk is that the outline follows directories instead of reader
understanding. The repair is to require a reader job for every chapter and to
merge/demote chapters that only correspond to support clusters.

The third risk is that appendices become page filler again. The repair is to
allow appendices only when they are short, human-readable, and tied to a
chapter job.

## Required Checks And Reviews

- Confirm every chapter row in the crosswalk cites at least one `Mxx` dossier.
- Confirm every chapter row cites at least one `Lxx` Phase 5 lesson.
- Confirm all high-priority dossiers are covered directly or by an explicit
  merge/demote rationale.
- Confirm M07, M16, and M19 are not promoted to standalone chapters.
- Confirm no appendix is planned as raw artifact padding.
- Confirm Phase 6 artifacts do not claim final monograph readiness.
- Use local Codex fallback review unless a safe, non-disclosing Claude review
  route becomes available.

## Forbidden Claims And Actions

- Do not write full monograph chapters in Phase 6.
- Do not use raw artifact directories as chapter structure.
- Do not create a standalone miscellaneous chapter.
- Do not plan a long evidence-plate appendix as page filler.
- Do not claim BGS scientific truth, exact replication, product readiness, or
  universal audit-replicate capability.
- Do not edit BGS source model, YAML, data, or final scientific report files.

## Handoff Conditions

Proceed to Phase 7 only after:

- `monograph_outline.md` exists;
- `chapter_dossier_crosswalk.tsv` exists and passes dossier/lesson coverage
  checks;
- `phase6_result.md` records the approved chapter sequence, merge/demote
  decisions, nonclaims, and Phase 7 writing order.

## Stop Conditions

Valid stops:

- Phase 6 artifacts are complete and Phase 7 is the next safe frontier;
- a genuine PI decision is required;
- the declared execution budget is exhausted and the phase result records the
  exact unfinished outline/crosswalk rows.

Invalid stops:

- a plausible chapter list exists without crosswalk checks;
- one chapter has a nice title;
- all dossiers have been mentioned but reader jobs are missing;
- a future prose rewrite is obvious and safe.
