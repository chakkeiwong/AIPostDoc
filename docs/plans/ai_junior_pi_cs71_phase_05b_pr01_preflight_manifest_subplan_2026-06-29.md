# CS71 Phase 05B Subplan: PR-01 Preflight Manifest And Direct-Agent Fairness Repair

Date: 2026-06-29

Status:

```text
PHASE_05B_COMPLETED_PASS_HANDOFF_TO_PHASE_06_BLOCKER_RECORD
```

## Phase Objective

Repair the local PR-01 fair-baseline coverage gap and prepare not-executed Phase 06 manifest templates so
future same-model execution can start from a validated preflight package after human approval.

## Entry Conditions Inherited From Previous Phase

- Phase 05 local thin-wrapper baseline passed local checks and Claude read-only review.
- Phase 06 model/API and product-runtime approval is absent.
- Same-model execution protocol is frozen and includes `direct_agent`.
- No model/API call, product/controller runtime, package install, paid API, credential use, or held-out
  execution is authorized.

## Required Artifacts

- Updated deterministic PR-01 harness coverage including `direct_agent`.
- Updated PR-01 expected run-tree contract including `direct_agent`.
- Phase 06 preflight manifest templates under the benchmark self-test tree, explicitly labeled not executed.
- Local preflight validation tool or check.
- Refreshed Phase 06 approval request.
- `phase_05b_local_checks.md`.
- `phase_05b_result.md`.

## Required Checks, Tests, And Reviews

- Run local unit tests for scorer, mutations, PR-01 harness, thin wrapper, and preflight validator.
- Regenerate a deterministic PR-01 harness smoke report and verify `direct_agent` is present.
- Validate Phase 06 preflight manifest templates:
  - all required conditions are present;
  - all templates are `not_executed`;
  - all human approval fields are pending;
  - no template claims model/runtime execution;
  - no template changes frozen scoring criteria.
- Scan benchmark self-test tree for actual `.mod`, YAML, runtime-log, live `review_packet.md`, or live
  `runs/PR-01` execution artifacts.
- Review the Phase 06 subplan for consistency, feasibility, artifact coverage, and boundary safety.
- Claude read-only review if the continuation plan or Phase 05B result is material and disclosure remains
  approved.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the local PR-01 preflight package preserve fair direct-agent coverage and future Phase 06 manifest discipline without executing models or product runtime? |
| baseline/comparator | Phase 04 same-model protocol, baseline fairness contract, and Phase 05 thin-wrapper result. |
| primary criterion | `direct_agent` appears in PR-01 expected tree and deterministic harness validation, and Phase 06 preflight templates validate as not executed/pending approval. |
| veto diagnostics | Direct-agent baseline still missing; templates look like executed runs; model/API or product runtime invoked; scorer criteria changed; forbidden live artifacts appear; approval request omits model/provider/budget/runtime/credential decisions. |
| explanatory diagnostics | Unit-test output, harness report, preflight validation report, artifact scan, refreshed approval request. |
| not concluded | PR-01 model-mediated result, model performance, product capability, benchmark victory, held-out performance, implementation readiness, funding readiness. |
| preserving artifact | Phase 05B result and local checks. |

## Forbidden Claims And Actions

- Do not execute Phase 06 model-mediated runs.
- Do not call model APIs, product/controller runtime, remote services, credentials, or paid APIs.
- Do not create actual `.mod`, YAML, runtime-log, live `review_packet.md`, or live `runs/PR-01` artifacts.
- Do not claim AI Junior PI product capability, benchmark victory, product differentiation, held-out
  performance, implementation readiness, funding readiness, or scientific correctness.
- Do not remove or weaken direct-agent, strong-prompt, skill/checklist, reset-memo, or thin-wrapper win/tie
  eligibility.

## Exact Next-Phase Handoff Conditions

Advance to Phase 06 only as one of:

- `PHASE_06_APPROVED_READY_TO_EXECUTE` if explicit human model/API/product-runtime approval is present and
  the subplan is refreshed with exact authorized commands; or
- `PHASE_06_BLOCKER_RECORD_REQUIRED` if approval remains absent.

No Phase 06 model/API or product-runtime command may run under this Phase 05B handoff.

## Stop Conditions

Stop if direct-agent coverage cannot be repaired without changing frozen criteria, if template validation
requires model/API/product runtime, if forbidden live artifacts appear, or if the next action would cross a
human approval boundary.
