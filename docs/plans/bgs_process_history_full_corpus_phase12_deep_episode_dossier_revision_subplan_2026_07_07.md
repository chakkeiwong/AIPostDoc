# BGS Process-History Phase 12 Deep Episode Dossier Revision Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase close:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase11_saturation_close_record.md
```

## Phase Objective

Revise the episode-level evidence spine after Phase 11 by producing deep
episode delta dossiers. The goal is to make the future process-history
monograph evidence-grounded without pretending that the final story can be
written directly from a 256-row status table.

This phase is not the final monograph rewrite.

## Entry Conditions Inherited From Phase 11

- Phase 11 stratified queue is exhausted:
  `PHASE11_STRATIFIED_QUEUE_EXHAUSTED_READY_FOR_DOSSIER_REVISION_WITH_LIMITS`.
- `deep_reading_status.tsv` has 256 queue paths and no unclassified queue
  paths.
- `contradiction_and_surprise_log.tsv` has entries from all four Phase 11
  batches.
- Phase 11 explicitly does not certify line-by-line reading of all 37k
  inventory rows.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/deep_episode_dossier_delta_index.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/deep_episode_dossiers/
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase12_result.md
```

Optional mechanical support artifact:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/build_phase12_deep_episode_dossiers.py
```

## Required Checks, Tests, And Reviews

- Verify Phase 11 status and contradiction logs are parseable TSV files.
- Produce one delta dossier for every macro episode that has Phase 11 evidence.
- Each delta dossier must cite direct Phase 11 rows and separate:
  - what changed relative to earlier dossiers or V4;
  - what merely confirms the existing story;
  - what should change in the future monograph;
  - what must not be overclaimed.
- The delta index must state which macro episodes received delta dossiers and
  which macro episodes remain unchanged or support-only.
- Run a coverage check: macros in Phase 11 status rows must match delta dossier
  macros unless an explicit no-delta reason is recorded.
- Run `git diff --check` on the generated Phase 12 artifacts.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What episode-level story changes, qualifications, and new lessons follow from the fully classified Phase 11 stratified queue? |
| Baseline | Phase 4 episode dossiers, Phase 5 lesson matrix, Phase 6 chapter-dossier crosswalk, V4 monograph, and Phase 11 reading notes. |
| Primary criterion | Every macro episode touched by Phase 11 has a delta dossier or explicit no-delta disposition, and the index summarizes how the future monograph should change. |
| Veto diagnostics | Writing final monograph prose; treating Phase 11 row count as total corpus absorption; repeating raw artifact lists without synthesis; losing contradiction/surprise evidence; promoting support-only rows into story changes. |
| Explanatory diagnostics | Per-macro evidence-row counts, contradiction/surprise counts, lesson IDs, direct evidence paths, and monograph-impact paragraphs. |
| Not concluded | Final process-history monograph readiness, total historical absorption, BGS scientific truth, final full-BGS replication, or product-ready automatic audit-replicate tooling. |
| Preserving artifacts | Deep episode delta index, per-macro deep dossiers, Phase 12 result. |

## Forbidden Claims And Actions

- Do not claim all 37k files were read.
- Do not claim final BGS replication or paper-error truth.
- Do not claim Phase 12 is the final monograph.
- Do not add raw artifact dumps as a substitute for episode synthesis.
- Do not edit BGS model/YAML/data/source files.
- Do not delete or rewrite earlier dossiers; Phase 12 adds a delta layer.

## Exact Next-Phase Handoff Conditions

Phase 12 may hand off to Phase 13 only if:

- `deep_episode_dossier_delta_index.md` exists;
- `deep_episode_dossiers/` contains delta dossiers for every Phase-11-touched
  macro or a no-delta reason;
- `phase12_result.md` records coverage checks and remaining limits;
- the result states that Phase 13 must update lesson saturation and controller
  memory before any final V5 rewrite.

## Stop Conditions

Stop only if:

- Phase 12 artifacts and checks are complete; or
- the Phase 11 logs are inconsistent in a way that blocks macro mapping; or
- a senior-PI decision is genuinely required about whether to change the
  monograph target, evidence standard, or corpus scope.

Invalid stops:

- one delta dossier written;
- one macro episode updated;
- generated index exists without per-episode synthesis;
- Phase 12 output exists but has no coverage check.

## Skeptical Plan Audit

Verdict:

```text
PHASE12_PLAN_PASS_GENERATED_DELTA_DOSSIERS_WITH_NO_FINAL_PROSE
```

The main risk is turning Phase 12 into another final-document shortcut. The
repair is to produce per-episode delta dossiers and a delta index only. The
second risk is mechanical row-count synthesis. The repair is to require
contradiction/surprise rows and monograph-impact paragraphs in each changed
episode dossier. The third risk is overclaiming Phase 11 as total corpus
reading. The repair is to preserve the Phase 11 saturation limit in every
phase-level result.
