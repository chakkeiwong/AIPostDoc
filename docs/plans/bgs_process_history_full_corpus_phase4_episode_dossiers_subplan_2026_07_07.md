# BGS Process-History Full-Corpus Phase 4 Episode Dossiers Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase:

```text
PHASE3_COMPLETE_FIRST_PASS_CANONICAL_READING_QUEUE_READY
```

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Phase Objective

Read the selected canonical anchors and write evidence-grounded episode
dossiers. The purpose is to replace quick plausible storytelling with a
tractable historical evidence layer that can later support a reader-facing
process-history monograph.

This phase does not write the final monograph. It creates the episode dossiers
from which the monograph may later be written.

## Entry Conditions

- The Phase 0--1 inventory exists and covers the declared corpus roots.
- The Phase 2 macro episode map exists.
- The Phase 3 canonical artifact selection exists and covers all 20 macro
  episodes.
- The current active lane milestone is
  `arc_milestone_01_bgs_backtest_specification`.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/episode_dossiers/
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/episode_dossier_index.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase4_result.md
```

Each dossier must contain:

- objective;
- starting belief;
- key artifacts inspected;
- what happened;
- result;
- failure or success mechanism;
- lesson recorded;
- whether later work obeyed or violated the lesson;
- claims not made.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the selected reading anchors support real episode dossiers for the BGS process history? |
| Baseline | Phase 3 canonical reading queue, not the earlier V2 monograph. |
| Primary criterion | All high-priority macro episodes, as defined below, have dossiers grounded in inspected anchors, with claims separated from inferences and nonclaims; lower-priority episodes are accepted, merged, demoted, or explicitly deferred with reasons. |
| Veto diagnostics | Final narrative prose written before dossiers; artifact lists substituted for interpretation; internal D-labels used without human translation; unsupported claims of full historical absorption; page-count padding; miscellaneous/support lane left as an undifferentiated sink. |
| Explanatory diagnostics | Number of anchors read, dossier count, lane coverage, unresolved lane splits, source/result/review/report mix, downstream chapter implications. |
| Not concluded | Final monograph readiness, full inspection of every file, BGS scientific truth, product readiness, or universal audit-replicate capability. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Start with batch1 anchors | Phase 3 canonical selection | Batch1 contains senior-PI readouts, phase results, final report anchors, and high-signal historical records. | Batch1 could overrepresent late summaries and miss early mechanism evidence. | Dossiers must list when batch2 or raw run artifacts are needed. | baseline |
| Write macro-episode dossiers first | Phase 2 macro map | Twenty macro episodes are tractable and preserve the overall story. | A macro lane may hide multiple incompatible stories. | The miscellaneous lane and any overbroad dossier must be split, merged, or demoted explicitly. | hypothesis |
| Treat senior-PI readouts as historical anchors | Phase 3 selection heuristic | They are concise and often record outcome, blocker, and next step. | Readouts may compress technical detail or omit failed subnodes. | Cross-check with phase results, plans, or run artifacts when the readout carries a central claim. | reviewed default with limits |
| No final prose in Phase 4 | Master program | Prevents plausible story from outrunning evidence. | Work may feel less visibly like a monograph. | Phase 4 result must report evidence-spine progress, not chapter progress. | reviewed default |

## Required Checks And Reviews

- Confirm `canonical_artifact_selection.tsv` parses.
- Confirm all dossiers cite inspected artifacts from the Phase 3 queue or
  explain any replacement anchor.
- Confirm every dossier includes the required fields.
- Confirm no dossier claims full historical absorption or final scientific
  truth.
- Run a skeptical self-audit before writing dossiers.
- Use Claude as read-only reviewer for the subplan if available; if Claude is
  unavailable, record fallback review status and continue safe local reading.

## First Dossier Batch

The first execution batch follows the Phase 3 handoff:

1. `M05` Early governance, monograph standard, and reader-discovery lessons.
2. `M17` Trial 1 reports, reviews, and process logs.
3. `M13` Source-led foundation, equation, and candidate-tree lane.
4. `M20` pydsge/YAML runtime compatibility and setup lane.
5. `M04` Dynare bridge and same-surface likelihood lane.
6. `M08` OBC and lower-bound exactness/approximation lane.
7. `M02` Appendix I-L same-object and best-reconstruction lane.
8. `M03` D447 final committee report and final audit.

This batch is chosen because it spans the historical arc from early process
failure to final committee audit, while also covering the main technical lanes
that later shaped the audit-replicate controller design.

This batch is a checkpoint, not the whole Phase 4 acceptance surface. It does
not authorize Phase 5 unless the remaining high-priority macro episodes are
also accepted, merged, demoted, or explicitly deferred.

## High-Priority Episode Definition

For Phase 4, high-priority macro episodes are all macro episodes marked
`Dossier priority: high` in `macro_episode_map.md` plus any low-priority macro
episode whose selected artifacts become necessary to explain a high-priority
episode.

The current high-priority set is:

```text
M01, M02, M03, M04, M05, M06, M07, M08, M09, M10,
M11, M12, M13, M14, M15, M17, M18, M20
```

The lower-priority set is:

```text
M16, M19
```

`M07` is not accepted as a single story merely because it has a dossier. It
must be split, merged into other episodes, or demoted with a concrete reason
after reading.

## Dossier Acceptance Rule

A dossier is accepted only if its inspected artifacts support the required
fields. A lane with only plan/runbook anchors may receive a provisional dossier,
but that dossier must say `plan_only_limitation` and must either:

- add outcome/review/report anchors from the inventory or later episodes; or
- state exactly which claims remain unsupported and cannot be used for Phase 5
  synthesis.

Senior-PI readouts and phase results can support what happened and the result.
Plans alone can support intentions, scope, and governance design, but not
actual outcomes unless cross-checked with result, review, report, or later
episode evidence.

## Forbidden Claims And Actions

- Do not write final monograph prose in this phase.
- Do not present a dossier as proof that all files in the macro episode were
  read.
- Do not use artifact counts as a substitute for mechanism understanding.
- Do not edit BGS source model, YAML, data, or final scientific report files.
- Do not treat Claude review as execution authority or truth.
- Do not claim product readiness, exact BGS replication, BGS scientific truth,
  or universal paper-replication capability.

## Handoff Conditions

Proceed to Phase 5 only after:

- all high-priority macro episodes are accepted, merged, demoted, or explicitly
  deferred with reasons;
- every dossier has a concrete inspected-artifact list;
- open splits, missing anchors, and deferred readings are listed;
- `episode_dossier_index.md` summarizes coverage and nonclaims;
- `phase4_result.md` states whether Phase 4 is complete, partial, or blocked.

If only the first batch is complete, the handoff must say Phase 4 is partial and
name the remaining macro episodes or triage work.

## Stop Conditions

Valid stops:

- all high-priority episode dossiers are complete or explicitly merged/demoted;
- a genuine PI decision is required;
- the declared execution budget is reached and the phase result records exact
  remaining dossier gaps.

Invalid stops:

- one dossier is written;
- a plausible process story has emerged;
- the selected anchors are numerous;
- a review bundle exists;
- the next reading action is safe and obvious.
