# Phase 15 V6 Long Forensic Expansion Plan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase:

```text
PHASE14_COMPLETE_V5_DEEP_FORENSIC_PROCESS_HISTORY_PDF_BUILT_WITH_LIMITS
```

## Phase Objective

Design and execute the next evidence step for a proper long-form BGS
process-history study. The immediate goal is not to write V6 prose. The goal
is to build a second-wave direct-reading queue that targets the still-large,
under-covered high-value artifact strata left after V5.

## Entry Conditions

- V5 PDF exists and is a serious checkpoint, but its Phase 14 result records
  that it is not the final 100--200 page memoir.
- Phase 10 coverage audit identified large under-covered macro buckets.
- Phase 11 exhausted the first 256-row stratified reading queue.
- Phase 12--13 converted that first wave into delta dossiers and controller
  requirements.

## Required Artifacts

```text
v6_second_wave_reading_queue.tsv
v6_second_wave_queue_summary.md
phase15_result.md
```

Optional support artifact:

```text
build_v6_second_wave_reading_queue.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which additional high-value artifacts should be directly read to make V6 a proper long forensic study rather than another piecemeal prose patch? |
| Baseline | Phase 10 coverage audit, Phase 11 queue/status, Phase 12 delta dossiers, V5 monograph and Phase 14 result. |
| Primary criterion | A second-wave queue of high-value unread artifacts that covers the largest under-covered macro buckets and artifact classes while excluding Phase 11 read paths. |
| Veto diagnostics | Queue repeats Phase 11 paths; queue is plan-only; queue ignores M13/M01/M09/M02/M04/M08/UNMAPPED; queue treats generated caches/binaries as prose; queue is used to write V6 before reading. |
| Explanatory diagnostics | Queue size, macro mix, artifact-class mix, canonical-candidate mix, D-number/date spread, under-covered bucket rationale. |
| Not concluded | V6 readiness, total corpus reading, final BGS truth, product readiness, or completion of the long memoir. |

## Queue Design

The queue should prioritize:

- M13 source-led foundation, equation, and candidate-tree artifacts;
- M01 active liquidity/QE/CBL model-design artifacts;
- M09 posterior/sampler/prior/ridge artifacts;
- M02 Appendix I--L artifacts;
- M04 Dynare bridge and same-surface likelihood artifacts;
- M08 OBC/lower-bound exactness and approximation artifacts;
- M06 final report assembly and committee submission artifacts;
- UNMAPPED early support corpus artifacts;
- a small support slice from M03, M05, M11, M14, M15, M16, M17, M18, and M20
  where the first wave left scene-level gaps.

The default target is 360 rows, subject to available high-value unread files.
The queue may include technical artifacts, but the planned Phase 16 status must
distinguish direct human-readable reading from metadata-only technical witness
inspection.

## Skeptical Plan Audit

Verdict:

```text
PHASE15_PLAN_PASS_SECOND_WAVE_QUEUE_BEFORE_V6_PROSE
```

The main risk is repeating the V5 failure mode: adding prose after too small a
new evidence step. This phase blocks V6 prose until a second-wave queue exists
and is explicitly justified.

The second risk is treating more files as automatically better. The repair is
to target under-covered strata and to require scene-level/lesson-level value
in Phase 16, not raw row count.

The third risk is pretending that another queue will prove total absorption.
The repair is to preserve the same boundary: direct reading of a larger
stratified queue is stronger evidence, but still not line-by-line reading of
all 37,269 files.

## Stop Conditions

Valid stops:

- second-wave queue, summary, and Phase 15 result exist and checks pass;
- inventory/status files are inconsistent enough to block safe queue selection;
- a genuine senior-PI decision is required about changing the corpus target.

Invalid stops:

- plan exists but no queue;
- queue exists but repeats Phase 11 read paths;
- queue exists but no summary or rationale;
- V6 prose starts before second-wave reading.
