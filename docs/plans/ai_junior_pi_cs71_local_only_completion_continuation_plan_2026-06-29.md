# CS71 Local-Only Completion Continuation Plan

Date: 2026-06-29

Status:

```text
REVIEWED_AGREE_READY_FOR_LOCAL_PHASE_05B
```

## Objective

Continue CS71 after the Phase 05 thin-wrapper pass without crossing the Phase 06 model/API/product-runtime
approval boundary.

This continuation closes remaining local benchmark-instrument gaps, records the Phase 06 execution blocker
honestly, and completes contract-only non-PR, held-out, and final handoff artifacts.

## Baseline

Current live state:

```text
PHASE_05_PASS_BLOCKED_ON_PHASE_06_MODEL_RUNTIME_APPROVAL
```

Known local gap found during continuation audit:

```text
direct_agent_baseline_missing_from_pr01_expected_tree_and_deterministic_harness
```

The frozen same-model protocol includes `direct_agent`, but the deterministic PR-01 harness and expected
run-tree contract currently list only the later five conditions.

## Allowed Scope

Allowed now:

1. Add a local Phase 05B subplan for PR-01 preflight hardening.
2. Repair deterministic PR-01 harness and expected-tree coverage so `direct_agent` remains eligible to
   win or tie.
3. Add not-executed Phase 06 dry-run manifest templates and local validation.
4. Refresh the Phase 06 approval request with exact remaining human decisions.
5. Write a Phase 06 blocker result if execution approval remains absent.
6. Execute Phase 07 non-PR proof-slice contract expansion as document/schema work only.
7. Execute Phase 08 held-out protocol/blinding package as document/schema work only.
8. Execute Phase 09 final readiness review and stop handoff.

Not allowed now:

- model/API calls;
- remote service or paid API use;
- credential use;
- product/controller runtime execution;
- package installation or environment setup;
- PR-01 model-mediated benchmark execution;
- held-out execution;
- `.mod`, YAML, runtime-log, or live product review-packet artifacts;
- product capability, benchmark victory, held-out performance, implementation readiness, funding readiness,
  or scientific claims.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can CS71 complete all remaining local benchmark-instrument preparation while preserving the Phase 06 approval wall? |
| baseline/comparator | Phase 04 same-model protocol, Phase 05 thin-wrapper result, and CS70 validity/fairness contracts. |
| primary criterion | Direct-agent coverage is repaired, Phase 06 preflight templates validate as not executed, Phase 06 blocker is explicit, non-PR and held-out contracts exist, and final handoff separates local readiness from unexecuted model/runtime evidence. |
| veto diagnostics | Model/API call occurs; product runtime occurs; direct-agent baseline remains excluded; templates look like executed runs; scorer criteria change after results; seed/design fixtures are claimed as held-out results; product or benchmark-victory claims appear. |
| explanatory diagnostics | Unit tests, PR-01 synthetic harness report, Phase 06 preflight validation report, artifact scans, Phase 07/08 contract coverage checks, Claude read-only reviews. |
| not concluded | PR-01 model-mediated result, model performance, AI Junior PI product capability, benchmark victory, held-out performance, funding readiness, implementation readiness, scientific correctness. |
| preserving artifacts | This continuation plan, Phase 05B subplan/result, Phase 06 blocker result, Phase 07/08 results, final CS71 readiness review, close record, and visible stop handoff. |

## Skeptical Audit

| risk | audit |
| --- | --- |
| wrong baseline | PASS: baseline is the frozen same-model protocol and current Phase 05 stop, not an executed PR-01 result. |
| proxy metric promoted | PASS: local checks validate instrument mechanics only; they cannot certify product or model performance. |
| missing stop condition | PASS: model/API, product runtime, package, credential, paid-service, held-out execution, and claim boundaries remain hard stops. |
| unfair comparison | REPAIR NEEDED: `direct_agent` must be restored to expected tree and deterministic harness coverage. |
| hidden assumption | PASS_WITH_REPAIR: dry-run manifests must be clearly labeled not executed and pending human approval. |
| stale context | PASS: continuation starts from Phase 05 pass and Phase 06 approval blocker. |
| environment mismatch | PASS: all planned checks use local stdlib/Python and docs only. |
| artifact mismatch | PASS_WITH_REPAIR: Phase 06 templates must not be placed under a live `runs/PR-01` execution tree. |

Verdict:

```text
PASS_TO_CLAUDE_REVIEW_BEFORE_LOCAL_PHASE_05B_EXECUTION
```

Claude compact review result:

```text
VERDICT: AGREE
```

## Phase Continuation Index

| continuation phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 05B | PR-01 Preflight Manifest And Direct-Agent Fairness Repair | `docs/plans/ai_junior_pi_cs71_phase_05b_pr01_preflight_manifest_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_05b_result.md` |
| 06 | Phase 06 Execution Blocker Record | `docs/plans/ai_junior_pi_cs71_phase_06_pr01_execution_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_06_result.md` |
| 07 | Non-PR Proof-Slice Expansion Contracts | `docs/plans/ai_junior_pi_cs71_phase_07_non_pr_expansion_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_07_result.md` |
| 08 | Held-Out Protocol And Blinding Package | `docs/plans/ai_junior_pi_cs71_phase_08_heldout_protocol_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_08_result.md` |
| 09 | Final Benchmark Readiness Review And Handoff | `docs/plans/ai_junior_pi_cs71_phase_09_final_readiness_subplan_2026-06-29.md` | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/final_cs71_readiness_review.md` |

## Execution Steps

1. Run local continuation-plan structure checks.
2. Run Claude read-only review of this continuation plan and the Phase 05B subplan.
3. If `VERDICT: REVISE`, patch the same plan/subplan and rerun focused checks/review, max five rounds.
4. If `VERDICT: AGREE`, execute Phase 05B local repair and preflight validation.
5. Write Phase 05B local checks/result and review the next Phase 06 boundary.
6. If Phase 06 approval remains absent, write a blocker result rather than executing model/runtime work.
7. Execute Phase 07 and Phase 08 only as local contract/protocol artifact work.
8. Execute Phase 09 final readiness review and visible stop handoff.
9. Run Claude read-only review on final readiness artifacts.

## Human-Required Stop Conditions

Stop before:

- model/API calls;
- product/controller runtime;
- package installation;
- credential or paid API use;
- held-out execution;
- changing frozen scoring criteria after observed outputs;
- product/funding/scientific/implementation/held-out-performance claims;
- detached or nested execution.
