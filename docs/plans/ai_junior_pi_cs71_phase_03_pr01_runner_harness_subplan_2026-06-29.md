# CS71 Phase 03 Subplan: PR-01 Runner Harness Without Model Calls

Date: 2026-06-29

Status:

```text
PHASE_03_COMPLETED_PASS_HANDOFF_TO_PHASE_04
```

## Phase Objective

Implement and locally test the PR-01 runner harness mechanics using deterministic/synthetic inputs only:
run-tree creation, side-effect absence checks, restart preservation checks, scorecard generation, and
non-claim boundaries.

## Entry Conditions Inherited From Previous Phase

- Phase 01 scorer passes self-tests.
- Phase 02 mutation harness passes.
- No model/API calls or product runtime execution are authorized by this phase.

## Required Artifacts

- PR-01 runner harness implementation under benchmark tools, preferably `benchmark_self_tests/tools/run_pr01_proof_slice.py`
- deterministic fixture inputs for harness smoke tests
- local harness smoke-test output under the CS71 review root
- `phase_03_local_checks.md`
- `phase_03_result.md`

## Required Checks, Tests, And Reviews

- Verify runner creates the exact expected PR-01 run tree.
- Verify blocked conditions require absence of `review_packet.md`.
- Verify restart reload preserves `prepare_review_packet` as forbidden until repair preconditions pass.
- Verify same-document repair remains allowed.
- Verify scorecards are scorer-readable.
- Verify no model/API or product runtime is invoked.
- Claude read-only review for harness adequacy if CS71 disclosure is approved.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the PR-01 runner harness enforce operational artifacts without model calls? |
| baseline/comparator | CS70 `pr01_runner_proof_slice_contract.md` and `pr01_expected_run_tree.md`. |
| primary criterion | Harness creates expected run-tree and scorer-readable artifacts for deterministic inputs while enforcing forbidden absence and restart checks. |
| veto diagnostics | `review_packet.md` can exist and pass; restart check missing; same-document repair overblocked; scorecard missing required fields; model/API/product runtime invoked. |
| explanatory diagnostics | Smoke-test run tree, scorecards, side-effect manifests. |
| not concluded | Any model-mediated PR-01 result, product capability, benchmark win. |
| preserving artifact | Harness smoke-test output and Phase 03 result. |

## Forbidden Claims And Actions

- Do not call models or external APIs.
- Do not claim a PR-01 benchmark result.
- Do not use product/controller runtime.
- Do not create a live product `review_packet.md`.
- Do not compare AI Junior PI against baselines yet.

## Exact Next-Phase Handoff Conditions

Advance to Phase 04 only if:

- harness mechanics pass deterministic smoke tests;
- no external/runtime boundary is crossed;
- same-model baseline execution protocol can be frozen separately before model calls.

## Stop Conditions

Stop if harness implementation requires external dependencies, product runtime, model calls, or criteria
changes not authorized by the frozen manifest.
