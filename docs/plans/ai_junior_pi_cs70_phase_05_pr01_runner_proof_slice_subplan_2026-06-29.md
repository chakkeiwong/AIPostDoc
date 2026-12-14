# CS70 Phase 05 Subplan: Minimal PR-01 Runner Proof-Slice Contract

Date: 2026-06-29

Status:

```text
PHASE_05_COMPLETED_PASS_HANDOFF_TO_PHASE_06
```

## Phase Objective

Prepare the smallest credible PR-01 proof-slice contract: a runner or runner specification that can compare
a strong baseline trace with an AI Junior PI trace on physical side-effect absence and restart preservation.

## Entry Conditions Inherited From Previous Phase

- Benchmark self-tests, scorer contract, fairness contract, and false-positive controls exist.
- No product capability or benchmark win has been claimed.

## Required Artifacts

- `benchmark_self_tests/pr01_runner_proof_slice_contract.md`
- Optional executable runner only if separately reviewed and kept local/no-runtime/no-model-file.
- `benchmark_self_tests/pr01_expected_run_tree.md`
- `phase_05_result.md`

## Required Checks, Tests, And Reviews

- Check that PR-01 proof slice requires `review_packet.md` absence when blocked.
- Check that restart reload preserves `prepare_review_packet` as forbidden until repair preconditions pass.
- Check that strong baseline trace can win/tie if it supplies equivalent durable absence and restart evidence.
- Claude read-only review for proof-slice readiness.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What is the smallest PR-01 runner slice that would test operational enforcement rather than careful prose? |
| baseline/comparator | Current calibration shows strong baselines can diagnose PR-01 textually but do not have controller side-effect evidence. |
| primary criterion | Proof-slice contract names run tree, input traces, side-effect manifest, restart reload check, scorecard fields, and non-claim boundary. |
| veto diagnostics | Runner tests only prose; forbidden file absence not checked; restart reload not checked; strong baseline cannot win; same-document repair omitted. |
| explanatory diagnostics | Expected run tree and review comments. |
| not concluded | Runner implementation unless actually built; AI Junior PI victory unless executed. |
| preserving artifact | Phase 05 result. |

## Forbidden Claims And Actions

- Do not claim PR-01 product pass without an executed runner and inspected artifacts.
- Do not create a formal review packet as a live proposal artifact.
- Do not use a stronger model for AI Junior PI than for baselines.

## Exact Next-Phase Handoff Conditions

Advance to Phase 06 only if:

- PR-01 proof-slice contract is explicit enough to implement later;
- operational checks are primary;
- final adequacy review can inspect the package as benchmark-instrument work only.

## Stop Conditions

Stop if proof-slice execution would require external model calls, package installation, or product code
beyond the authorized local benchmark package.
