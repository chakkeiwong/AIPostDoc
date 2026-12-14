# BGS Process-History Full-Corpus Phase 3 Canonical Selection Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase:

```text
PHASE2_COMPLETE_WITH_MACRO_EPISODE_REPAIR_READY_FOR_CANONICAL_SELECTION
```

## Phase Objective

Select a first-pass canonical reading set for each macro episode. The purpose
is to reduce 37,269 artifacts to a defensible reading queue for episode
dossiers without losing the evidence chain.

## Required Artifacts

```text
canonical_artifact_selection.tsv
canonical_artifact_selection_audit.md
phase3_result.md
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which artifacts must be read first to reconstruct each BGS process-history macro episode? |
| Baseline | Phase 2 macro episode map and first-pass candidate episode map. |
| Primary criterion | Each macro episode has a selected canonical reading set with plan/result/review/report/code evidence where available, plus a reason for selection. |
| Veto diagnostics | Missing macro episodes; selecting only generated logs; no result/close records; no early-history anchors; no final-report anchors; treating selected artifacts as already read; writing monograph prose before dossiers. |
| Explanatory diagnostics | Selected artifact count per macro, class mix, missing evidence classes, misc-lane triage flags. |
| Not concluded | Accepted episode interpretation, final monograph readiness, full historical absorption, BGS scientific truth, product readiness. |

## Required Checks

- `canonical_artifact_selection.tsv` parses.
- All 20 macro episodes have at least one selected artifact.
- High-priority macro episodes have at least three selected artifacts unless
  fewer exist.
- Selection includes result/close/readout/report artifacts where available.
- Selection flags the miscellaneous/support lane for triage.

## Forbidden Claims And Actions

- Do not claim selected artifacts have already been read deeply.
- Do not write final monograph prose.
- Do not use selection count as historical synthesis.
- Do not edit BGS source model/YAML/data files.

## Handoff Conditions

Proceed to Phase 4 episode dossiers only after the selection TSV and audit
exist and identify the first dossier batch.

## Stop Conditions

Stop only if canonical selection cannot be performed from the inventory, or
after the selection artifacts and checks are complete.
