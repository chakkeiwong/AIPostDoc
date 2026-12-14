# Phase 00 Subplan: Anchor And Current Surface Audit

## Phase Objective

Confirm the canonical proposal anchor, current CLI/test surface, and exact real-worker controller
wrapper gap before implementation.

## Entry Conditions Inherited From Previous Phase

- This is the entry phase.
- The proposal is expected at `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`.
- The current implementation is expected to support deterministic `run-lifecycle --agent stub`.

## Required Artifacts

- `results/phase_00_anchor_current_surface_audit_result.md`
- Updated `execution_ledger.md`
- Local validator output recorded in the result or ledger.
- Exact baseline tuple with commit/dirty marker, command family, fixture flags, and baseline artifact list.

## Required Checks / Tests / Reviews

- Run `python3 docs/AIpostdoc/proposal/validate_proposal_anchor.py`.
- Run `python3 docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/validate_runbook.py`.
- Inspect `src/dynaremcp/ai_junior_pi_cli.py` for `SUPPORTED_AGENT`, `run-lifecycle`, and action proposal behavior.
- Inspect or smoke-check that current lifecycle side effects are isolated to the selected output directory.
- Claude read-only review of the master program/runbook after local validator passes.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Are we anchored to the right proposal and implementing the actual current wrapper gap? |
| Baseline/comparator | Current deterministic stub lifecycle and prior readiness report. |
| Primary criterion | Proposal anchor validator passes, runbook validator passes, exact baseline tuple is recorded, current lifecycle side effects are output-directory-local, and result records that no worker-output wrapper currently exists. |
| Veto diagnostics | Wrong proposal path, missing current CLI surface, non-output-directory side effects, baseline drift in `run-lifecycle`, protected-action policy, packet/restart semantics, or stable invariant behavior, or plan claims product readiness. |
| Explanatory diagnostics | `rg` snippets showing current command names and proposal examples. |
| Not concluded | No implementation completion, no real-agent execution, no product capability. |
| Artifact | Phase result with command outcomes and current-gap summary. |

## Forbidden Claims / Actions

- Do not claim product readiness.
- Do not claim real-agent execution.
- Do not launch model workers.
- Do not edit unrelated source files.

## Exact Next-Phase Handoff Conditions

- Phase 00 result exists.
- Proposal anchor and runbook validator pass.
- Claude plan review is `VERDICT: AGREE` or fixable findings are repaired and reviewed.
- Phase 01 subplan remains consistent with the current gap.

## Stop Conditions

- Stop if the proposal path is wrong or missing.
- Stop if local validator cannot accept the runbook after fixable repairs.
- Stop if current lifecycle writes outside the output directory by default.
- Stop if current lifecycle/protected-action/restart/packet behavior has drifted from the assumed
  baseline before wrapper work begins.
- Stop if Claude identifies a material blocker that cannot be repaired within five rounds.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

If checks fail because of missing section coverage or stale paths, patch the same plan files visibly
and rerun the focused validator. Use Claude at high/max effort only for material plan-safety issues,
up to five rounds for the same blocker.

## Skeptical Plan Audit

The phase artifacts answer only whether the build is correctly anchored. They do not prove the
wrapper works. Any wording that treats validator acceptance as product progress must be repaired.
