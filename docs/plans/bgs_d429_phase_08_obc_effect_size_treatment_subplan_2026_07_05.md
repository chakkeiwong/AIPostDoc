# D429 Phase 08 Subplan: OBC/Effect-Size Final Treatment

Status: `DRAFT_PENDING_PHASE07`

## Phase Objective

Decide whether the lower-bound/effect-size lane remains an accepted-method
approximation boundary, can be upgraded to exact structural validation, or
should close as a no-go certificate under current evidence.

## Entry Conditions

- Phase 07 identifies which published quantities depend on OBC/effect-size
  claims.
- No new exact structural object is assumed without evidence.

## Required Artifacts

- mathematical explanation of exactness failure.
- author-method versus OccBin comparison.
- accepted-approximation/no-go/exact-pass certificate.
- phase result.

## Required Checks/Reviews

- Same-object lower-bound input check if reopening.
- No blind rerun check against D388/D427.
- Claude review of boundary language.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is the OBC/effect-size claim exact structural evidence or accepted approximation evidence? |
| Baseline/comparator | D388 route exhaustion and D427/D428 accepted-method boundary. |
| Primary criterion | Exact pass with new object/comparator, or accepted-approximation/no-go certificate with clear nonclaims. |
| Veto diagnostics | Reopening without new source/comparator/object; finite path treated as exact validation; author-output replay called structural proof. |
| Explanatory diagnostics | Regime flags, prefix alignment, path-scale error, OccBin comparison. |
| Not concluded | Exact QE/CBL effect-size validation unless exact gate passes. |

## Forbidden Claims/Actions

- No exact structural claim from old evidence alone.
- No repeated OBC diagnostics without new evidence object.

## Exact Next-Phase Handoff Conditions

Phase 09 may start after OBC/effect-size wording is final for the selected
target.

## Stop Conditions

Stop if exact validation is demanded but no new exact object/comparator exists.

## End-Of-Subplan Requirements

Run local checks, write phase result, refresh Phase 09, review Phase 09.

