# D429 Phase 04 Subplan: Posterior And Ridge Resolution

Status: `DRAFT_PENDING_PHASE03`

## Phase Objective

Determine whether posterior evidence can be upgraded, or whether the
theta/sigma ridge should become a defensible nonidentification certificate.

## Entry Conditions

- Phase 03 matching certificate or noncertificate exists.
- Selected surface and likelihood object are fixed.

## Required Artifacts

- ridge-aware posterior protocol.
- chain/profile diagnostics.
- convergence certificate or nonidentification certificate.
- stable posterior-functional table if full parameter convergence fails.

## Required Checks/Reviews

- Veto-first sampler diagnostics.
- Ridge-separated starts or profile checks.
- Multi-chain evidence if claiming convergence.
- Claude review of posterior claim boundaries.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is posterior failure numerical/tuning, or structural weak identification? |
| Baseline/comparator | D386 ridge-spread bounded posterior result. |
| Primary criterion | Publication-grade convergence passes, or ridge/nonidentification certificate explains why parameter convergence should not be claimed. |
| Veto diagnostics | High R-hat/split diagnostic; separated ridge starts; edge concentration; invalid proposal covariance; chain not targeting selected surface. |
| Explanatory diagnostics | ESS, acceptance, profile likelihood, posterior functionals. |
| Not concluded | Full replication if posterior alone passes. |

## Forbidden Claims/Actions

- No unbounded MCMC without explicit approval.
- No convergence claim from short diagnostic chains.
- No speed ranking if veto diagnostics fail.

## Exact Next-Phase Handoff Conditions

Phase 05 may start after posterior evidence status and stable functionals are
defined.

## Stop Conditions

Stop if publication-grade sampler budget/approval is missing and no bounded
nonidentification certificate can be written.

## End-Of-Subplan Requirements

Run local checks, write phase result, refresh Phase 05, review Phase 05.

