# CS71 Phase 00 Subplan: Freeze CS70 Contract And Scope

Date: 2026-06-29

Status:

```text
PHASE_00_COMPLETED_PASS_HANDOFF_TO_PHASE_01
```

## Phase Objective

Freeze the CS70 benchmark-instrument contract and define the rule-change, schema, and non-claim boundaries
that all CS71 implementation phases must inherit.

## Entry Conditions Inherited From Previous Phase

- CS70 closed with `CS70_BENCHMARK_INSTRUMENT_READY_FOR_PR01_PROOF_SLICE_EXECUTION`.
- CS71 master program and visible runbook exist.
- No CS71 scorer, runner, model call, product runtime, or benchmark result has been executed.

## Required Artifacts

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/cs71_frozen_contract_manifest.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_00_local_checks.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_00_result.md`
- refreshed Phase 01 subplan review note if repairs are needed.

## Required Checks, Tests, And Reviews

- Verify all CS70 source contract artifacts exist.
- Verify the frozen manifest lists allowed rule-change procedure and forbids post-result criterion edits.
- Verify no scorer/runner/model execution artifact exists under CS71.
- Claude read-only review if CS71 disclosure is approved; otherwise record `CS71_CLAUDE_REVIEW_PENDING_APPROVAL`.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can CS71 freeze CS70's benchmark contract before implementation begins? |
| baseline/comparator | CS70 final adequacy review, close record, scorer contract, mutation matrix, and PR-01 proof-slice contract. |
| primary criterion | Frozen manifest names source artifacts, immutable pass/fail criteria, allowed change procedure, non-claims, and stop boundaries. |
| veto diagnostics | Frozen manifest missing; criteria can change after results; CS70 source artifacts missing; scorer/runner/model execution occurs in Phase 00. |
| explanatory diagnostics | Artifact existence table and local text scans. |
| not concluded | Scorer correctness, runner correctness, product capability, benchmark victory, held-out performance. |
| preserving artifact | Phase 00 result. |

## Forbidden Claims And Actions

- Do not implement or run the scorer.
- Do not implement or run the PR-01 runner.
- Do not make model/API calls.
- Do not claim product capability, benchmark win, implementation readiness, funding readiness, or held-out performance.
- Do not edit CS70 criteria after freezing except through a new versioned change record.

## Exact Next-Phase Handoff Conditions

Advance to Phase 01 only if:

- frozen contract manifest exists and passes local checks;
- rule-change policy is explicit;
- no runtime/model/API boundary was crossed;
- Phase 01 scorer subplan remains feasible and boundary-safe.

## Stop Conditions

Stop if CS70 source artifacts are missing, if freezing would require changing criteria before implementation,
or if Claude review is required but CS71 disclosure approval is not available.
