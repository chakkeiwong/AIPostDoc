# BGS Process-History Phase 11 Stratified Reading Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase:

```text
PHASE10_COMPLETE_DEEP_COVERAGE_AUDIT_AND_STRATIFIED_READING_QUEUE_READY
```

## Phase Objective

Read the Phase 10 stratified queue in disciplined batches, looking for lesson
deltas, contradictions, surprises, and evidence that V4 missed or compressed.
The phase should create durable reading notes and a contradiction/surprise log
before any V5 prose is written.

## Entry Conditions

- `deep_forensic_coverage_audit.md` exists.
- `deep_forensic_coverage_audit.tsv` exists.
- `deep_reading_queue.tsv` exists with 256 queue rows.
- V4 is explicitly labeled as an expanded draft, not a deep forensic memoir.

## Required Artifacts

```text
full_corpus_history/deep_reading_notes/
full_corpus_history/deep_reading_status.tsv
full_corpus_history/contradiction_and_surprise_log.tsv
full_corpus_history/phase11_batch01_result.md
```

Later Phase 11 batches should append or update:

```text
full_corpus_history/phase11_batchNN_result.md
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What does the deeper stratified artifact queue add, correct, or contradict relative to the V4 process-history story? |
| Baseline | V4 monograph, Phase 0--9 dossiers, Phase 10 coverage audit and 256-row reading queue. |
| Primary criterion | Each read artifact receives a status and, when lesson-bearing, a note that states whether it confirms, deepens, contradicts, or is support-only relative to V4. |
| Veto diagnostics | Treating binary/runtime files as prose; reading only plans; ignoring contradictions; writing V5 before queue evidence; artifact-count progress without lesson delta; unlogged skipped/unreadable files. |
| Explanatory diagnostics | Batch size, macro coverage, class coverage, read-status counts, contradiction/surprise count, V4 lesson impact. |
| Not concluded | Full queue completion, lesson saturation, final V5 readiness, total reading of the 37k-row corpus, BGS scientific truth, or product readiness. |

## Read Status Categories

Each queue row must be assigned one of:

```text
confirms_v4
deepens_v4
contradicts_v4
support_only
metadata_only_binary_or_runtime
unreadable_or_missing
defer_duplicate_or_superseded
```

Binary, `.mat`, `.npz`, large runtime, generated JSON, and similar files may be
handled as metadata-only or structural witnesses unless a safe parser or text
summary is already available. Do not pretend to have read their contents as a
human narrative.

## Batch 01 Scope

Batch 01 reads a mixed, high-risk subset from the top Phase 10 risk buckets:

- `UNMAPPED`: early Trial 1 partial thesis/report/review artifacts;
- `M13`: source-led foundation/candidate-tree artifacts;
- `M01`: active liquidity/QE/CBL artifacts;
- `M09`: posterior/sampler/ridge artifacts;
- `M02`: Appendix I--L artifacts;
- `M04`, `M06`, `M08` as time permits.

Minimum Batch 01 coverage target:

```text
read_or_classify >= 36 queue rows
macro buckets >= 5
artifact classes >= 5
lesson-bearing notes >= 12
contradiction/surprise log rows >= 5
```

## Skeptical Plan Audit

Verdict:

```text
PHASE11_PLAN_PASS_BATCHED_DEEP_READING_WITH_NO_FAKE_COMPLETION
```

Main risk: reading a few interesting files and declaring the corpus understood.
Repair: record row-level status and keep the queue open.

Second risk: treating technical files as prose. Repair: use
`metadata_only_binary_or_runtime` where appropriate and cite the technical
witness role rather than pretending to inspect hidden arrays by eye.

Third risk: only confirming V4. Repair: maintain a contradiction/surprise log
and actively look for artifacts that weaken, complicate, or reframe the V4
story.

## Stop Conditions

Valid stops for Batch 01:

- minimum batch coverage target is met and `phase11_batch01_result.md` is
  written;
- a file access or parsing issue blocks multiple planned rows but other safe
  rows are exhausted for the batch;
- a genuine senior-PI decision boundary appears.

Invalid stops:

- one interesting contradiction found;
- one macro bucket finished;
- notes directory exists but row-level status is absent;
- queue remains unread but V5 prose is started.

## Handoff Conditions

Batch 01 hands off to the next Phase 11 batch when:

- `deep_reading_status.tsv` records all rows attempted in Batch 01;
- `contradiction_and_surprise_log.tsv` exists;
- note files exist for lesson-bearing artifacts;
- `phase11_batch01_result.md` states what changed relative to V4 and what
  remains in the queue.
