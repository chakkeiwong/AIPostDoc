# Phase 17 Subplan: V6 Scene Dossiers And Chapter Expansion Blueprint

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase close:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase16_result.md
```

## Phase Objective

Convert the 209 Phase 16 scene rows into accepted V6 scene dossiers and a
chapter expansion blueprint before any V6 prose rewrite. The purpose is to
make a long, human-readable process-history document possible without returning
to artifact walls, internal code names, or page-count padding.

## Entry Conditions Inherited From Phase 16

- `v6_second_wave_reading_queue.tsv` has 486 rows.
- `v6_second_wave_reading_status.tsv` has 486 rows.
- The cumulative audit found zero missing paths, zero extra paths, and zero
  duplicate status paths.
- `v6_second_wave_scene_log.tsv` has 209 scene rows.
- Batch notes exist for Batches 01--05.
- V6 prose remains blocked until this phase accepts scene dossiers.

## Required Artifacts

```text
v6_scene_dossiers/
v6_scene_dossier_index.md
v6_scene_cluster_map.tsv
v6_chapter_expansion_blueprint.md
v6_scene_dossier_acceptance_audit.md
phase17_result.md
```

## Required Checks / Reviews

- Verify every scene row is assigned one of:
  `accepted`, `merged`, `sidecar_only`, `deferred`, or `rejected`.
- Verify every accepted dossier cites source paths from the scene log.
- Verify no dossier relies only on artifact IDs without translating the event
  into human-readable explanation.
- Verify the chapter blueprint maps accepted dossiers to concrete V6 chapter
  targets and states what a reader learns.
- Verify no V6 prose or PDF is written in this phase except short dossier
  paragraphs and blueprint text.

Claude review is optional for this phase. If used, it must be read-only and
scoped to the dossier acceptance audit and blueprint coherence. Claude cannot
authorize scientific claims, publication, runtime, source edits, or skipping
the V6 prose gate.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which Phase 16 scenes should become the narrative backbone for V6, and where should each scene appear? |
| Baseline/comparator | V5 monograph, Phase 14 result, Phase 15 queue, Phase 16 status/scene log/notes. |
| Primary criterion | Every Phase 16 scene row has a disposition, every accepted scene has a readable dossier, and the chapter blueprint maps accepted dossiers to V6 chapter repairs. |
| Veto diagnostics | Raw scene log copied into prose; file IDs substituted for explanation; duplicate scenes inflate chapter length; plan/governance rows treated as scientific evidence; accepted dossiers lack source paths; V6 rewrite starts before dossier acceptance. |
| Explanatory diagnostics | Scene counts by disposition, macro bucket, chapter target, category, source artifact class, and V5 gap closed. |
| Not concluded | V6 readiness, final monograph completion, total corpus absorption, BGS truth, exact replication, product readiness. |
| Preserving artifacts | Phase 17 artifacts under `full_corpus_history/`. |

## Dossier Requirements

Each accepted scene dossier must state:

- human-readable scene title;
- source paths;
- what happened;
- why it mattered;
- what the project believed before the scene;
- what changed after the scene;
- what V5 missed or under-explained;
- what V6 chapter or section should use it;
- claim boundary and nonclaims;
- whether the scene should appear in main prose, sidebar, or footnote/sidecar.

## Proposed Dossier Clusters

Phase 17 should start with these clusters and adjust only if the scene log
forces a better grouping:

1. Source-led foundation and escape from wild candidate search.
2. Active CBL and `lambda_CBL` as model-design rather than one parameter.
3. pydsge-Dynare matching as bounded engineering win with posterior blockers.
4. Posterior/ridge/sampler discipline and offender extraction.
5. Appendix I--L same-object blockers and best-available reconstruction.
6. OBC exactness, accepted approximation, and route exhaustion.
7. Final committee-report readability and human endpoint control.
8. AI-postdoc execution failures: short stops, tick rows, operation budgets,
   and visible gated execution.
9. Future one-command audit-replicate tool requirements.

## Forbidden Claims / Actions

- Do not claim V6 is ready.
- Do not compile a V6 PDF in Phase 17.
- Do not claim total 37k-file reading.
- Do not claim final BGS truth or exact replication.
- Do not use scene count or page-count goals as progress criteria.
- Do not turn appendices into raw file dumps.
- Do not edit source model/YAML/data files.
- Do not run new pydsge, Dynare, MCMC, posterior, or OBC computations.

## Exact Next-Phase Handoff Conditions

Phase 18 may start only after:

- all 209 scene rows have dispositions;
- accepted scene dossiers exist and are indexed;
- duplicate/merged scenes are identified;
- rejected/deferred scenes have reasons;
- `v6_chapter_expansion_blueprint.md` maps accepted dossiers to V6 chapters;
- `v6_scene_dossier_acceptance_audit.md` passes with nonclaims preserved;
- `phase17_result.md` records the handoff.

## Stop Conditions

Valid stops:

- all Phase 17 artifacts exist and the acceptance audit passes;
- a genuine PI decision is needed about chapter scope, humor/tone boundary, or
  whether a sensitive internal failure belongs in main text;
- a declared execution budget is exhausted, with exact scene-disposition counts
  and remaining dossier clusters listed.

Invalid stops:

- one dossier is written;
- a cluster map exists but scene dispositions are incomplete;
- the next action is known and safe;
- the scene log is large;
- a plausible V6 outline exists without accepted dossiers.

## Skeptical Plan Audit

Verdict:

```text
PHASE17_PLAN_PASS_DOSSIERS_BEFORE_V6_PROSE
```

The main risk is that Phase 16's 209 scene rows become another artifact wall.
The repair is to force disposition and dossier writing before prose.

The second risk is over-compression: turning the long BGS history into a few
abstract lessons. The dossier clusters require source-backed scenes and a
chapter map so the eventual V6 can read like a story rather than a policy memo.

The third risk is fake length. Rejected, duplicate, and sidecar-only scenes are
allowed. Page count is not the Phase 17 target; reader-facing chapter value is.
