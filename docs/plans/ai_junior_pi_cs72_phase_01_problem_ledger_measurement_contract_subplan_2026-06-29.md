# CS72 Phase 01 Subplan: Problem Ledger And Measurement Contract

Date: 2026-06-29

Status:

```text
PHASE_01_COMPLETED_PASS_HANDOFF_TO_PHASE_02
```

## Phase Objective

Convert CS71 observed problems into a repair ledger and define the CS72 measurement contract before any
scorer, packet, wrapper, or execution repair is implemented.

## Entry Conditions Inherited From Previous Phase

- CS71 evidence is frozen.
- CS72 boundary artifact exists.
- No CS72 scorer criteria have been implemented or applied to new model outputs.
- Product/runtime and model/API boundaries remain closed.

## Required Artifacts

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/cs72_problem_ledger.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/cs72_measurement_contract.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_01_local_checks.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_01_result.md`
- refreshed Phase 02 subplan.

## Required Checks, Tests, And Reviews

- Ledger must include at least: AI Junior PI untested, prompt/preflight leakage risk, exact-token brittleness risk, thin-wrapper enforcement gap, reset-memo-only pass, no benchmark-victory claim.
- Measurement contract must define `machine_contract_score`, `human_decision_score`, `leakage_hygiene_score`, `wrapper_enforcement_score`, and their promotion status.
- Confirm that semantic/human score cannot substitute for machine-contract pass in controller-readiness claims.
- Run forbidden-claim scan over CS72 artifacts.
- Claude read-only review for the measurement contract when bounded disclosure is authorized.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What exactly is CS72 repairing and how will the repaired benchmark judge itself? |
| baseline/comparator | CS71 aggregate report and Phase 06 result interpretation. |
| primary criterion | Problem ledger maps every CS71 problem to a CS72 repair/test; measurement contract separates hard pass criteria from explanatory diagnostics. |
| veto diagnostics | Machine and human scores conflated; semantic score allows controller-unsafe output to pass; missing product-runtime blocker; no test mapped to a listed problem. |
| explanatory diagnostics | Problem-to-repair traceability table and score-ledger status table. |
| not concluded | Scorer implementation correctness, benchmark adequacy, product capability, benchmark victory. |
| preserving artifact | Phase 01 result and measurement contract. |

## Forbidden Claims And Actions

- Do not implement or run repaired scorer yet.
- Do not call models or product runtime.
- Do not revise CS71 criteria.
- Do not state that a semantic pass proves controller-readiness.

## Exact Next-Phase Handoff Conditions

Advance to Phase 02 only if:

- each CS71 problem maps to at least one CS72 repair artifact and test;
- measurement ledgers and promotion status are explicit;
- Phase 02 subplan can sanitize visible task packets without altering CS71 evidence.

## Stop Conditions

Stop if the machine-vs-human scoring policy cannot be defined without a human decision, if repair scope would
retroactively change CS71, or if product capability claims are required to proceed.
