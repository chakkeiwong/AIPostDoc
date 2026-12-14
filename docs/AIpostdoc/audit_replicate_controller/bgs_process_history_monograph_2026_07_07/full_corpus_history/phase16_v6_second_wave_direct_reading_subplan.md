# Phase 16 V6 Second-Wave Direct Reading And Scene Mining Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase close:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase15_result.md
```

## Phase Objective

Read and classify the V6 second-wave queue in sustained batches. The goal is
to extract scene-level material, correction pressure, and mechanism lessons
that V5 still lacked, not to add prose directly.

## Entry Conditions

- `v6_second_wave_reading_queue.tsv` exists with 486 unique paths.
- Phase 11 read paths are excluded from the second-wave queue.
- The queue includes under-covered technical and narrative strata:
  code/model, data/runtime, candidate/node, result, ledger, review, document,
  and plan witnesses.
- V6 prose remains blocked until Phase 16 reading and Phase 17 scene dossiers.

## Required Artifacts

```text
v6_second_wave_reading_status.tsv
v6_second_wave_scene_log.tsv
v6_second_wave_notes/
phase16_batch01_result.md
phase16_result.md
```

Later batches may add:

```text
phase16_batchNN_result.md
```

## Read Status Categories

```text
scene_deepens_v5
confirms_v5
corrects_v5
contradicts_v5
support_only
technical_witness_metadata
defer_duplicate_or_superseded
unreadable_or_missing
```

## Scene Log Categories

```text
human_scene
control_failure
scientific_turning_point
technical_archaeology
candidate_family_detail
validation_ladder_detail
report_writing_lesson
future_tool_requirement
possible_correction
possible_contradiction
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What second-wave artifacts provide concrete scenes, mechanisms, or corrections that V5 still lacks? |
| Baseline | V5 monograph, Phase 14 result, Phase 15 queue. |
| Primary criterion | Each attempted second-wave artifact has a status, and every scene-bearing artifact has a note and scene-log row explaining its V6 narrative value. |
| Veto diagnostics | Reading only plans; ignoring technical witnesses; treating file count as understanding; writing V6 prose before scene dossiers; no status ledger; no scene log; untyped skipped files. |
| Explanatory diagnostics | Batch size, macro/class coverage, scene-log category counts, V5 chapter impacts, examples of corrected or deepened story. |
| Not concluded | V6 readiness, final long memoir completion, total corpus absorption, BGS truth, product readiness. |

## Batch 01 Scope

Batch 01 should read/classify approximately 90--120 high-value rows from:

- M13 foundation/source spine;
- M01 active CBL/liquidity;
- M09 posterior/ridge/sampler;
- M02 Appendix I--L;
- M04 Dynare bridge;
- M08 OBC/lower-bound;
- UNMAPPED early support corpus if time permits.

The batch must include more than plan files. Minimum target:

```text
attempted rows >= 90
macro buckets >= 6
artifact classes >= 6
scene-log rows >= 25
technical witness rows >= 10
```

## Skeptical Plan Audit

Verdict:

```text
PHASE16_PLAN_PASS_DIRECT_READING_BEFORE_V6_PROSE
```

The main risk is producing another queue or status table without narrative
learning. The repair is the scene log: every useful artifact must say what a
future human-readable chapter can learn from it.

The second risk is plan-only reading. The repair is artifact-class coverage
targets and explicit technical-witness statuses.

The third risk is fake completion. A batch close is not Phase 16 close unless
the full queue is exhausted or the phase result records a budget frontier and
remaining queue.

## Stop Conditions

Valid stops:

- a batch meets minimum targets and writes a batch result, with the remaining
  queue preserved;
- the entire second-wave queue is exhausted and Phase 16 result exists;
- a genuine senior-PI decision boundary appears.

Invalid stops:

- one interesting artifact was read;
- a queue exists;
- status rows exist but no scene log;
- V6 prose starts before Phase 17 scene dossiers;
- Phase 16 is called complete while safe unread queue rows remain and no
  budget frontier is recorded.
