# Scoring Feedback: Thesis Snapshot 00

Date: 2026-05-20
Snapshot: `thesis_snapshot_00`

## Score Feedback Law Applied

This baseline checkpoint changes the scoring objective from local artifact production to thesis
trajectory. Nodes should rise only when they improve the thesis draft, close a named
thesis-blocking gap, or create exact child work required for the next thesis snapshot.

## Score Direction Changes

| Branch family | Direction | Reason | Required scoring adjustment |
| --- | --- | --- | --- |
| Thesis introduction and reader map | rise sharply | The draft has honest scope but lacks a self-contained monograph entry point for a macro-finance reader. | Add high `chapter_completion_impact`, high `thesis_value`, low overclaim risk. |
| Canonical model-primer / notation chapter | rise sharply | Multiple chapters depend on a global notation/timing/equilibrium map. | Add high `dependency_unlock`, high `uncertainty_reduction`, high `expected_pruning_power`. |
| Banking C.75/C.77 source-runtime ladders | rise, but only with chapter-writing integration | Banking mechanism is central and C.77/C.75 remain high-value blockers. | Increase value only for operations that update banking chapter prose/propositions, not isolated ledgers. |
| Household C.52/C.57/SDF bridge | rise | Household SDF and normalization gaps prevent self-contained explanation of banking SDF and wage/real-side links. | Increase `dependency_unlock` and `chapter_completion_impact`. |
| Real-side primitive proof packets | rise moderately | Real-side chapter is thin and needs C.58/C.67/C.68 primitive derivations. | Keep high `thesis_value`; require chapter package integration within 50 operations. |
| Data/measurement observation contract | rise | A macro-finance reader needs a concrete measurement/state-space boundary. | Increase value for observation matrix and claim registry integration. |
| Diagnostic `.mod` badge work | hold unless tied to thesis gap | Diagnostic portfolio is useful but can become local optimization. | Decrease if not producing branch table, badge matrix, or no-promotion explanation in the thesis draft. |
| Tool-design requirements | hold/selectively rise | Tool gaps matter, but the BGS thesis needs chapter progress first. | Rise only when tool requirement closes a named thesis-blocking gap or is required for next snapshot. |
| More stop certificates / ledger polish | decrease | These do not improve the reader-facing monograph. | Penalize as high local-completion risk unless they feed snapshot evidence. |

Claude's thesis-trajectory review adds one practical scoring phrase for the next run:

```text
reader_unlock_per_page
```

Branches that thicken the introduction, model atlas, notation/timing canon, observation contract,
or one full chapter package should dominate branches that merely create more forensic evidence
outside the thesis draft.

## Snapshot 01 Constraint

The next 50-operation run must produce `thesis_snapshot_01` and show at least one of:

- a materially improved introduction/model-primer chapter;
- a completed chapter package for banking, household, real side, data/OBC, or Dynare portfolio;
- a closed named thesis-blocking gap with revised thesis prose;
- an exact child-work ladder that a dissertation examiner agrees is necessary for the next snapshot.

If Snapshot 01 is mostly ledger growth, the controller should mark the run `thesis_trajectory_weak`
and recompute scoring before continuing.
