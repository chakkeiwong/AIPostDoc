# AI Junior PI Phase 07 Subplan: Evidence Drawers And Trust Path

Status:

```text
PHASE_07_READY_AFTER_PHASE_06_LOCAL_PASS_OR_BOUNDARY_RECORD
```

## Phase Objective

Turn executed artifacts into reader-facing evidence drawers that answer why the prototype is more than process prose.

## Entry Conditions Inherited From Previous Phase

- Phase 06 local evaluation artifacts passed or produced an honest boundary record.
- Product claims remain limited by executed local evidence.

## Required Artifacts

- Evidence drawer index under `docs/AIpostdoc/proposal/results/ai_junior_pi_evidence_drawer_index_2026_07_03.md`.
- Protected-action drawer.
- Proposal-development drawer.
- Bad-paper reconstruction drawer.
- Tool-boundary drawer.
- Evaluation-boundary drawer.
- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_07_evidence_drawers_trust_path_result_2026_07_03.md`.

## Required Checks / Tests / Reviews

- Verify every drawer points to executed artifacts, validators, and non-claims.
- Verify no drawer claims product readiness, benchmark victory, funding readiness, or scientific correctness.
- Run `python3 docs/AIpostdoc/proposal/validate_agent_build_runbook.py`.
- Local next-subplan review for Phase 08.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can a skeptical PI or reviewer inspect the evidence without reverse-engineering the run tree? |
| Baseline/comparator | Raw artifact wall with no reader-facing objection mapping. |
| Primary criterion | Each drawer links a human objection to the exact run/result/check artifacts and states non-claims. |
| Veto diagnostics | Drawer points to nonexistent artifacts, overclaims replay/stub evidence, hides blockers, or loses proposal mapping. |
| Explanatory diagnostics | Drawer index, artifact map, phase result links. |
| Not concluded | Product readiness, funding readiness, scientific correctness, or benchmark victory. |
| Artifact | Phase 07 result plus drawer index. |

## Forbidden Claims / Actions

- Do not use evidence drawers as proof of product capability.
- Do not hide blockers.
- Do not create new benchmark/product claims.
- Do not edit proposal text in this phase.

## Exact Next-Phase Handoff Conditions

- Phase 08 may start if every drawer maps to executed evidence and bounded claims.
- Phase 08 inherits the drawer index and all unresolved blockers.

## Stop Conditions

- Stop if evidence drawers cannot be tied to executed artifacts.
- Stop if unresolved Phase 06 boundaries prevent a meaningful readiness review.

## End-Of-Phase Procedure

At the end of this subplan:

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

If review finds a fixable issue, patch this same subplan visibly and rerun focused checks. Stop after five review
rounds for the same blocker.

## Skeptical Plan Audit

Primary risk: file index replaces a reader argument. Control: drawer rows must answer objections and cite evidence.
