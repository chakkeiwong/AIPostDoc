# D446 Phase 04 Subplan: Fresh-Student Regeneration Route

## Phase Objective

Close or true-block the fresh-student regeneration route gap by preserving a
repeatable route from declared inputs to reported counterfactual quantities at
the accepted-approximation claim level.

## Entry Conditions

- Phase 01 surface/claim scope is known.
- OBC exactness remains closed as an accepted-approximation boundary unless new
  exact evidence appears.

## Required Artifacts

- `d446_phase04_regeneration_input_manifest.tsv`
- `d446_phase04_regeneration_runbook.md`
- `d446_phase04_quantity_definition_map.tsv`
- `d446_phase04_regeneration_comparison.tsv`
- `d446_phase04_regeneration_result_or_blocker.md`

## Required Checks/Tests/Reviews

- Freeze model, data, posterior/mode objects, shock paths, policy masks,
  initial state, and quantity definitions with paths/hashes.
- Provide a single fresh-student script or runbook.
- Regenerate headline-style quantities where allowed.
- Compare against author-output replay and label each quantity:
  author-output replay, approximation-regenerated, structurally validated, or
  blocked.
- Review route adequacy with Claude or Codex fallback.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can a fresh student reproduce the reported counterfactual quantities from declared inputs at the accepted-approximation claim level? |
| Baseline/comparator | D266/D270/D286/D338-D340/D388 author-output and fresh-pipeline evidence, D445 OBC boundary. |
| Primary pass criterion | Every verdict-used counterfactual quantity has a repeatable input-to-output route or precise missing-object blocker. |
| Veto diagnostics | Treating finite flagged paths as exact structural validation; missing input hashes; hidden dependence on stored answer dictionaries without label; unclear quantity definitions. |
| Explanatory diagnostics | Numeric differences, mask/date mappings, OBC flag labels, script return codes. |
| Not concluded | Exact OBC validation, independent structural effect-size validation, final full-BGS replication. |
| Artifact | Fresh-student route certificate or blocker. |

## Forbidden Claims/Actions

- Do not reopen exact OBC validation as an ordinary gap.
- Do not edit source model/data/YAML files.
- Do not claim stored-output replay is independent structural regeneration.

## Exact Next-Phase Handoff Conditions

Phase 05 may start once all verdict-used counterfactual quantities have route
statuses or blockers.

## Stop Conditions

Stop only if required inputs are missing in a way that cannot be bypassed by a
clear blocker certificate, or if the next action requires private author
materials or destructive edits.
