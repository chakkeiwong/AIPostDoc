# D429 Phase 03 Subplan: pydsge-Dynare Final Matching

Status: `DRAFT_PENDING_PHASE02`

## Phase Objective

Produce a pydsge-Dynare matching certificate or noncertificate for the surface
selected in Phase 02.

## Entry Conditions

- Phase 02 selected a surface or restricted target.
- Code artifacts are package-local and inventoried.

## Required Artifacts

- parameter/data/observable mapping table.
- matching harness commands and logs.
- likelihood/transition/measurement comparison results.
- matching certificate or noncertificate.

## Required Checks/Reviews

- Same-parameter and same-data preflight.
- Bounded likelihood comparisons at mode, posterior points, perturbations, and
  synthetic paths when available.
- Claude review of certificate/noncertificate.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Do pydsge and Dynare implement the same selected surface on declared objects? |
| Baseline/comparator | D285/D296 restricted bridge evidence and Phase 02 selected surface. |
| Primary criterion | Residual/tolerance contract passes on declared comparison set, or exact mismatch/noncertificate is localized. |
| Veto diagnostics | Hidden covariance mismatch; observable mismatch; parameter transform mismatch; using a different surface in one tool. |
| Explanatory diagnostics | Matrix comparisons, point likelihoods, synthetic paths. |
| Not concluded | Posterior convergence or published-paper replication. |

## Forbidden Claims/Actions

- No source edits.
- No unbounded posterior/MCMC.
- No final paper claim from bridge alone.

## Exact Next-Phase Handoff Conditions

Phase 04 may start after the matching object and its limits are known.

## Stop Conditions

Stop if matching requires changing source model/data files or a new surface
decision.

## End-Of-Subplan Requirements

Run local checks, write phase result, refresh Phase 04, review Phase 04.

