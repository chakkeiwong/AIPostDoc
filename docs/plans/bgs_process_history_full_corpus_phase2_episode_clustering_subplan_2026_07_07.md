# BGS Process-History Full-Corpus Phase 2 Episode Clustering Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase:

```text
PHASE0_1_COMPLETE_INVENTORY_READY_FOR_EPISODE_CLUSTERING
```

## Phase Objective

Collapse the 37,269-row artifact inventory into a tractable episode candidate
map for historical synthesis. The episode map is the bridge between raw files
and future episode dossiers.

## Required Artifacts

```text
episode_candidate_map.tsv
episode_map.md
phase2_result.md
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What are the main BGS process-history episodes implied by the artifact corpus? |
| Baseline | Phase 0--1 inventory with D-number, phase, class, root, and canonical-candidate heuristics. |
| Primary criterion | A candidate episode map that groups artifacts by coherent work episodes, with counts, date/D-number span, root coverage, class mix, and canonical artifact candidates. |
| Veto diagnostics | One episode per file; one giant episode for all BGS; missing Trial 1/early history; D-number directory flood not summarized; no canonical candidates; final prose written before dossiers. |
| Explanatory diagnostics | Episode count, artifact count per episode, canonical-candidate count, top artifact classes, roots, and representative paths. |
| Not concluded | Accepted episode interpretations, final chapter structure, full historical synthesis, or monograph readiness. |

## Episode Heuristic

Use directory and path structure to create first-pass episodes:

- dedicated named historical roots such as Trial 1, FullRealLifeCaseStudy,
  Snapshot08, finalBGS, and process-history monograph;
- D-number run directories under `08_foundation_model`;
- BGS plan/review families by D-number or named phase;
- non-D-number BGS phase/master/governance plans as named early-history
  episodes.

This is a clustering pass. Phase 3 must read canonical artifacts before
accepting or merging episodes.

## Required Checks

- Episode map must parse.
- Episode count must be tractable, with high-volume D-number directories
  preserved as episodes rather than exploded into files.
- At least 40 candidate episodes should appear unless the data justify fewer.
- Each episode must have at least one representative path.
- High-priority early and final episodes must be present.

## Forbidden Claims And Actions

- Do not claim that episode summaries are accepted historical interpretations.
- Do not write final monograph prose.
- Do not demote or delete files.
- Do not claim all 37,269 files have been read.

## Handoff Conditions

Proceed to Phase 3 if the episode map identifies canonical artifact candidates
per episode and can drive episode-dossier reading.

## Stop Conditions

Stop only if the inventory cannot be clustered without a PI decision, or after
the Phase 2 artifacts and checks are complete.
