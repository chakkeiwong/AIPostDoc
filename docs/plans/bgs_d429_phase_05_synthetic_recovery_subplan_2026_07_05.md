# D429 Phase 05 Subplan: Synthetic Recovery

Status: `DRAFT_PENDING_PHASE04`

## Phase Objective

Test whether the selected surface recovers known truth, or classify the
remaining recovery blocker.

## Entry Conditions

- Phase 04 posterior/ridge status exists.
- Selected surface and matching harness are fixed.

## Required Artifacts

- synthetic generation protocol.
- pydsge and Dynare replay logs.
- recovery table comparing truth, mode, posterior mean/functionals, and ridge
  alternatives.
- recovery certificate or blocker.

## Required Checks/Reviews

- Shock-scale and measurement-error audit before generation.
- Same-surface pydsge-Dynare likelihood parity.
- Multi-seed or justified reduced-seed diagnostics.
- Claude review of recovery claim.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the selected surface recover known truth under controlled data? |
| Baseline/comparator | D296-D302 active-lambda synthetic parity/ridge results. |
| Primary criterion | Recovery within declared tolerance for identified quantities, or ridge-aware recovery blocker. |
| Veto diagnostics | Misdeclared shock truth; tool mismatch; recovery judged only at one seed; ridge ignored. |
| Explanatory diagnostics | Holdout likelihood, profile gains, longer sample sensitivity. |
| Not concluded | Published-paper replication or posterior convergence unless separately passed. |

## Forbidden Claims/Actions

- No final validation from one short synthetic path.
- No changing truth vector after seeing results.
- No source edits.

## Exact Next-Phase Handoff Conditions

Phase 06 may start after the recovery status tells which appendix/posterior
claims can use synthetic support.

## Stop Conditions

Stop if generation/replay cannot be performed without runtime approval or
without changing the selected surface.

## End-Of-Subplan Requirements

Run local checks, write phase result, refresh Phase 06, review Phase 06.

