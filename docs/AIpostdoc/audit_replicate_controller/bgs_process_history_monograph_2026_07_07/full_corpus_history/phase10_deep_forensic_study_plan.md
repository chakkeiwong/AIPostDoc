# BGS Process-History Phase 10 Deep Forensic Study Plan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Phase Objective

Set up a genuinely deeper forensic study of the BGS process-history corpus.
The aim is not to pretend that every derivative runtime file can be read like
an essay. The aim is to systematically enumerate the full declared corpus,
measure what the previous V4 story actually read, identify under-covered
artifact strata, create a high-value stratified reading queue, and only then
authorize a deeper V5 document.

## Entry Conditions

- Phase 0--9 artifacts exist.
- Mechanical inventory exists:

```text
full_corpus_history/bgs_artifact_inventory.tsv
```

- First-pass canonical selection exists:

```text
full_corpus_history/canonical_artifact_selection.tsv
```

- Macro episode map and dossiers exist.
- V4 PDF exists and is explicitly labeled as an expanded draft, not the final
  deep forensic memoir.

## Required Artifacts

Phase 10 must produce:

```text
full_corpus_history/deep_forensic_coverage_audit.tsv
full_corpus_history/deep_forensic_coverage_audit.md
full_corpus_history/deep_reading_queue.tsv
full_corpus_history/phase10_result.md
```

The reading queue is created in Phase 10 but executed in Phase 11.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What parts of the 37k-row BGS artifact corpus did V4 really cover, and what must a deeper forensic study read next? |
| Baseline | Phase 0--9 inventory, 234 first-pass selected artifacts, 20 macro dossiers, V4 monograph. |
| Primary criterion | A coverage audit and stratified reading queue that identify under-covered strata and high-value artifacts for deeper study. |
| Veto diagnostics | Calling enumeration reading; treating 234 artifacts as full corpus absorption; selecting only result notes; ignoring code/model/runtime strata; ignoring contradiction search; writing V5 prose before Phase 11 reading. |
| Explanatory diagnostics | Counts by macro episode, root, date, D-number, artifact class, extension, canonical-candidate category, selected/read status, and gap reason. |
| Not concluded | Final process-history memoir completion, total reading of all 37k rows, BGS scientific truth, exact replication, or audit-replicate product readiness. |

## Method

1. Load `bgs_artifact_inventory.tsv`, `canonical_artifact_selection.tsv`, and
   `macro_episode_map.tsv`.
2. Mark each inventory row as selected or unselected by first-pass canonical
   selection.
3. Infer macro-episode association using the existing macro representative
   paths where possible and keyword/D-number heuristics where necessary.
4. Compute coverage by:
   - root;
   - artifact class;
   - extension;
   - date hint;
   - D-number hint;
   - canonical-candidate category;
   - macro episode;
   - high-value but unselected strata.
5. Create a stratified reading queue that includes:
   - every macro episode with low first-pass coverage;
   - every high-priority episode whose selected evidence was dominated by
     result/close notes;
   - code/model/YAML/MAT/log/runtime strata that may change the lesson;
   - early Trial 1 artifacts that may explain repeated failures;
   - final report and D447 artifacts that preserve the final verdict boundary;
   - random or deterministic representative samples from massive derivative
     strata, labeled as sample evidence rather than full reading.
6. Write an audit note explaining what V4 can claim, what it cannot claim, and
   what Phase 11 must read.

## Skeptical Plan Audit

Verdict:

```text
PHASE10_PLAN_PASS_DEEP_COVERAGE_BEFORE_DEEP_PROSE
```

The main failure to avoid is another plausible story written from a thin
sample. Phase 10 blocks that by requiring coverage measurement and a reading
queue before any V5 prose.

The second failure is the impossible promise to personally read 37k generated
files. Phase 10 distinguishes enumeration, stratified sampling, direct reading,
and lesson-bearing evidence. A serious forensic study can be exhaustive about
the inventory while being explicit and disciplined about which artifacts are
actually read.

The third failure is result-note monoculture. The first-pass queue selected 234
artifacts but heavily favored result/close records. Phase 10 must deliberately
pull in code/model, runtime, log, YAML, data, review, plan, and early artifact
families when they can change the story.

## Forbidden Claims And Actions

- Do not claim every artifact has been read.
- Do not claim the 37k-row inventory is itself comprehension.
- Do not write V5 prose in Phase 10.
- Do not edit source model/YAML/data files.
- Do not treat artifact counts as lessons.
- Do not claim BGS scientific truth, product readiness, or exact replication.

## Handoff Conditions

Phase 10 may close only when:

- coverage audit TSV and MD exist;
- deep reading queue exists;
- under-covered strata and high-value next artifacts are named;
- Phase 10 result states exact limits and next Phase 11 reading plan.

If these do not exist, the correct label is:

```text
PHASE10_BLOCKED_COVERAGE_AUDIT_OR_READING_QUEUE_MISSING
```
