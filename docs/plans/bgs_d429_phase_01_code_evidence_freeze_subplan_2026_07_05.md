# D429 Phase 01 Subplan: Code Evidence Freeze

Status: `LAUNCHABLE_AFTER_PHASE00`

## Phase Objective

Identify and freeze the current package-local pydsge, Dynare, data, mode,
covariance, bridge, synthetic, and published-results code evidence needed for a
fresh-student rerun guide.

## Entry Conditions

- Phase 00 target contract accepted.
- No destructive git operation is pending.
- Phase 00 handoff requires code evidence inventory before any further
  scientific runtime.

## Required Artifacts

- code package inventory with hashes and roles.
- rerun-command ledger.
- git-tracking decision table.
- phase result.
- no-track/no-run/no-source certificate rows where relevant.

## Required Checks/Reviews

- Local file-existence and hash checks.
- No-overclaim check: package-local artifacts are not upstream source edits.
- Claude read-only review of inventory scope if material.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which exact code artifacts support the current claims? |
| Baseline/comparator | D378 code package index, D428 report paths, current workspace. |
| Primary criterion | Every claim-critical code/data artifact has path, role, hash, rerun command or blocker, and tracking status. |
| Veto diagnostics | Missing final-surface code path; source edits disguised as package-local variants; untracked evidence needed for claims without tracking decision. |
| Explanatory diagnostics | `git status`, hash manifests, import/smoke-only checks. |
| Not concluded | No code correctness beyond inventory. |

## Forbidden Claims/Actions

- No source model/data edits.
- No branch deletion.
- No final code claim.
- No broad runtime or MCMC.

## Exact Next-Phase Handoff Conditions

Phase 02 may start after the inventory names all candidate surfaces and their
code witnesses or blockers.

## Stop Conditions

Stop if evidence artifacts are missing and cannot be reconstructed without a
human decision or private source.

If artifacts are present but untracked, do not run `git add` unless the PI has
approved tracking or the phase result explicitly requests that approval.

## End-Of-Subplan Requirements

Run local checks, write phase result, refresh Phase 02, review Phase 02.
