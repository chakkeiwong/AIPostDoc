# Claude Read-Only Review Bundle

Date: 2026-07-07
Review name: `bgs-process-history-phase4-episode-dossiers-subplan`
Supervisor/executor: Codex
Reviewer: Claude read-only reviewer

## Role Boundary

Claude must not edit files, run mutating commands, launch agents, approve
boundary crossings, or act as execution authority.

## Objective

Review whether the Phase 4 episode-dossier subplan is sufficient to prevent
another quick plausible story and to produce evidence-grounded dossiers before
any final monograph rewrite.

## Artifacts To Inspect

- `docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md`
- `docs/plans/bgs_process_history_full_corpus_phase4_episode_dossiers_subplan_2026_07_07.md`
- `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase3_result.md`
- `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/canonical_artifact_selection_audit.md`

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the Phase 4 subplan create the right evidence layer before process-history prose? |
| Baseline/comparator | Phase 3 reading queue and master-program requirement that final prose waits for accepted dossiers. |
| Primary criterion | The subplan requires grounded dossiers, required fields, checks, nonclaims, and handoff conditions before Phase 5. |
| Veto diagnostics | Allows final monograph prose too early; treats reading queue as interpretation; lacks stop conditions; fails to triage the miscellaneous lane; omits nonclaim boundaries; creates artifact-count progress. |
| Explanatory diagnostics | Suggestions for dossier fields, reading order, lane split criteria, and review/check improvements. |
| Not concluded | Dossier correctness, full corpus absorption, monograph readiness, BGS scientific truth, product readiness. |

## Review Questions

1. Is there a material correctness or boundary issue?
2. Is the evidence contract internally consistent?
3. Are required artifacts and checks sufficient for the stated phase?
4. Are there unsupported claims or hidden authority transfers?
5. Does the plan adequately guard against another fast narrative draft?

## Required Output

Return concise findings. End with exactly one final line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
