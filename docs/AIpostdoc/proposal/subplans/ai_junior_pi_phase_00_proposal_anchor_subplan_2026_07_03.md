# AI Junior PI Phase 00 Subplan: Proposal Anchor And Drift Guard

Status:

```text
PHASE_00_ACCEPTED_BASELINE_SUBPLAN_LOCK
```

## Phase Objective

Make the 159-page proposal the canonical AI Junior PI product specification and block stale proposal-index drift.

## Entry Conditions Inherited From Previous Phase

- This is the first phase.
- User identified `ai_junior_pi_full_proposal_v0.tex` and its 159-page PDF as the real proposal.

## Required Artifacts

- `docs/AIpostdoc/proposal/README.md`
- `docs/AIpostdoc/proposal/proposal_manifest.json`
- `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`
- `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.pdf`
- `docs/AIpostdoc/proposal/validate_proposal_anchor.py`
- `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_master_program_2026_07_03.md`
- `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_phase_00_anchor_result_2026_07_03.md`

## Required Checks / Tests / Reviews

- Run `python3 docs/AIpostdoc/proposal/validate_proposal_anchor.py`.
- Confirm PDF page count is `159`.
- Confirm the master program names the proposal-derived product goal.
- Local review: confirm no stale 96-page or packet-index artifact is treated as canonical.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is the canonical proposal anchored in a formal folder that future agents can find first? |
| Baseline/comparator | Legacy rendered-artifact path under the old review root. |
| Primary criterion | Proposal validator passes with no vetoes and manifest records 159 pages. |
| Veto diagnostics | Missing source/PDF, hash mismatch, page-count mismatch, stale canonical claim. |
| Explanatory diagnostics | Manifest rows and scratch build notes. |
| Not concluded | Product prototype evidence, funding readiness, benchmark victory, or proposal acceptance. |
| Artifact | Phase 00 close record. |

## Forbidden Claims / Actions

- Do not claim product capability.
- Do not claim benchmark readiness.
- Do not claim funding or proposal acceptance.
- Do not use a legacy packet index as the canonical proposal.

## Exact Next-Phase Handoff Conditions

- Phase 01 may start only if `validate_proposal_anchor.py` passes.
- Phase 01 inherits the canonical proposal paths and the non-drift rule from the master program.

## Stop Conditions

- Stop if the canonical source/PDF cannot be validated.
- Stop if another proposal is still being treated as canonical.

## End-Of-Phase Procedure

At the end of this subplan:

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

If review finds a fixable issue, patch this same subplan or the anchor manifest visibly and rerun focused checks.
Stop after five review rounds for the same blocker.

## Skeptical Plan Audit

Primary risk: treating the anchor as product progress. Audit result: the phase is anchor-only and already has a
non-claim boundary.
