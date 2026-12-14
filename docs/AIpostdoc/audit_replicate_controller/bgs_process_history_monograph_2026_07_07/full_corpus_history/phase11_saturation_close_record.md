# BGS Process-History Phase 11 Saturation Close Record

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Subplan:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase11_stratified_reading_subplan.md
```

## Verdict

```text
PHASE11_STRATIFIED_QUEUE_EXHAUSTED_READY_FOR_DOSSIER_REVISION_WITH_LIMITS
```

The Phase 11 stratified high-value queue is exhausted. All 256 queued paths
have row-level status entries, and the contradiction/surprise log contains 58
lesson-changing or story-complicating rows.

This is a serious improvement over the earlier representative archaeology pass.
It is not a literal reading of every file in the 37k-row inventory.

## What Is Certified

Certified:

- the 256-row Phase 11 reading queue has been fully classified;
- each queued path has a row in `deep_reading_status.tsv`;
- every Batch 04 row has a corresponding status row;
- all four Batch result records exist;
- the contradiction/surprise log has entries from all four batches;
- no V5 monograph prose was written before the reading queue closed.

Not certified:

- total historical absorption of every generated file;
- line-by-line reading of all runtime logs, binary files, arrays, HDF files, or
  generated caches;
- BGS scientific truth;
- final full-BGS publication-grade replication;
- product readiness of an automatic audit-and-replicate tool.

## Full Phase 11 Coverage

Queue/status coverage check:

```text
queue rows: 256
status rows: 256
unique queue paths: 256
unique status paths: 256
unclassified queue paths: 0
extra status paths not in queue: 0
```

Status rows by batch:

```text
phase11_batch01: 56
phase11_batch02: 64
phase11_batch03: 72
phase11_batch04: 64
```

Read-status totals:

```text
deepens_v4: 222
support_only: 24
confirms_v4: 6
metadata_only_binary_or_runtime: 3
defer_duplicate_or_superseded: 1
```

Contradiction/surprise log:

```text
total rows: 58
phase11_batch01: 11
phase11_batch02: 22
phase11_batch03: 12
phase11_batch04: 13
lesson_delta: 32
surprise: 14
possible_correction: 10
possible_contradiction: 2
```

## Main Historical Corrections From Phase 11

### 1. Governance existed early; enforcement and durability failed

The early Trial-1 artifacts already had MCTS/UCB scoring, target-class
discipline, stop certificates, node budgets, operation accounting, branch
scorecards, and tool-design requirements. The repeated failure was not lack of
conceptual governance. It was weak durable enforcement, cross-session memory,
reader-facing transformation, and valid-stop discipline.

### 2. Branch search was useful but not sufficient

The early branch reports already implemented the hypothesis-node method:
preserve worlds, rank them, prune irrelevant reduced branches, and withhold
model-file promotion when hidden assumptions remain. The later correction was
foundation-first reconstruction: branch search needed SW/GK/predecessor source
baselines and self-contained derivations before it could support final BGS
delta inference.

### 3. The final report is a split-verdict scientific object

D134, D268, D429, D446, D447, and finalBGS records all make the same point:
the mature endpoint is a restricted committee-report surface with explicit
nonclaims and blocker certificates, not final full-BGS publication-grade
replication.

### 4. Compatibility, data, and code provenance are part of science

Generated `.mod`/YAML/script headers, pydsge compatibility shims, environment
reports, data delimiter/date parsing rules, source-copy hashes, and artifact
validation tables became scientific memory objects. Future tooling should
generate these automatically.

### 5. Review acceptance is narrow and target-class specific

Claude/Codex reviews and MathDevMCP audits are useful witnesses when their
target class is explicit. They do not transfer from node execution to final
thesis, from math-local check to implementation proof, or from source-path
replay to structural validation.

### 6. Reader-facing repair is scientific repair

Actual reader failure and later D427/D429/D446 repairs show that unreadable
reports were not fixed by prettier prose alone. They required claim-surface
selection, chapter spines, source-led derivations, OBC boundary explanations,
Appendix route decompression, and final nonclaim/verdict separation.

## Remaining Limits

The queue was high-value and stratified, but finite. The corpus still contains
many derivative generated files, runtime caches, repeated model siblings,
build products, and large data/log artifacts that were not individually read as
human prose. The final process-history monograph may cite the 256-row queue as
its direct evidence spine, but must not claim every one of the 37k files was
read.

If future writing makes a specific claim about an artifact outside the 256-row
queue, it should either cite a previously accepted dossier or perform a
targeted direct read before making the claim.

## Next Required Frontier

Proceed to Phase 12:

```text
episode_dossier_revision_from_phase11_evidence
```

Phase 12 should not start by writing the final monograph. It should revise:

```text
full_corpus_history/episode_dossiers/
full_corpus_history/episode_dossier_index.md
full_corpus_history/cross_episode_lesson_matrix.tsv
full_corpus_history/cross_episode_lesson_synthesis.md
full_corpus_history/chapter_dossier_crosswalk.tsv
```

using the Phase 11 reading notes and contradiction/surprise log.

Only after those dossiers and matrices are refreshed should the V5 long-form
process-history document be rewritten.
