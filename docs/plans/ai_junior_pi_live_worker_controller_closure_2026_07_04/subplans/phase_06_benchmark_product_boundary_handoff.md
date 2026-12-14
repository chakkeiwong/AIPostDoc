# Phase 06 Subplan: Benchmark And Product Boundary Handoff

## Phase Objective

Write the final evidence handoff: completed capability, remaining gaps, benchmark plan, product
boundary, and next approvals.

## Entry Conditions Inherited From Previous Phase

- Phase 05 accepted or produced a blocker.
- All results reflect actual executed phases.
- Non-claims remain intact.

## Required Artifacts

- Final handoff result.
- Benchmark plan seed.
- Product-boundary gap ledger.
- Updated execution ledger.

## Required Checks / Tests / Reviews

- Run local runbook validator.
- Run focused tests if code changed.
- Claude read-only review of final wording if material claims are present.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What is actually complete, what remains, and what benchmark/product work is justified next? |
| Baseline/comparator | Proposal goal, prior local wrapper result, and this lane's results. |
| Primary criterion | Handoff names evidence, gaps, non-claims, and exact next approvals without overclaiming. |
| Veto diagnostics | Product readiness, benchmark win, scientific correctness, or live-loop reliability claimed without evidence. |
| Explanatory diagnostics | Artifact index and next-phase options. |
| Not concluded | Product capability unless separately proven. |
| Artifact | Final handoff result. |

## Forbidden Claims / Actions

- Do not claim AI Junior PI prototype is complete.
- Do not claim benchmark superiority.
- Do not imply funding/product/scientific readiness.
- State live-worker status explicitly and preserve not product, not benchmark, and not runtime/model-file authorization boundaries.

## Exact Next-Phase Handoff Conditions

- Final status recorded.
- Next approval packet or next program seed exists.
- Remaining gaps are named.

## Stop Conditions

- Stop if final evidence cannot be stated without overclaiming.
- Stop if required checks fail and cannot be repaired within scope.
- Stop if live-worker status is ambiguous or product/benchmark/runtime/model-file claims leak into the handoff.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Patch final wording and rerun validator/review. Do not change prior pass/fail criteria after seeing
results.

## Skeptical Plan Audit

The final handoff should make the next work safer, not inflate the current result.
