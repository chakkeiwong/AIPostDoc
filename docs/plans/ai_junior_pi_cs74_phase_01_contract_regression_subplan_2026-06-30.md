# CS74 Phase 01 Subplan: Contract Standardization And Regression Gates

Date: 2026-06-30

## Phase Objective

Promote the CS73 envelope into documented benchmark infrastructure and add regression tests that prove old
CS72 surface outputs remain failures while CS73 exact-envelope outputs remain passes.

## Entry Conditions Inherited From Previous Phase

- Claude plan review has accepted the CS74 boundary or only non-blocking suggestions remain.
- CS72 and CS73 reports exist.
- Product/runtime remains blocked.

## Required Artifacts

- Surface-agent contract documentation under benchmark self-tests.
- Immutable fixture manifest naming frozen CS72 old-fail and CS73 new-pass reports.
- Field-provenance report showing machine fields come from captured worker outputs, not post-hoc rewriting.
- Regression tests for old-fail/new-pass reports.
- Updated or added local check result.

## Required Checks, Tests, Reviews

- `python3 -m py_compile` on changed tools.
- Full benchmark self-test discovery under `benchmark_self_tests/tools`.
- Text scan for stale placeholder prompt in live prompt code.
- Local review sufficient unless scorer/measurement changes are proposed.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the repo now protect the CS73 envelope repair against regression and retroactive scorer drift? |
| baseline/comparator | CS72 Codex/Claude reports and CS73 Codex report. |
| primary criterion | Tests assert CS72 old outputs fail machine contract and CS73 outputs pass under the exact same scorer, with fixture paths and field provenance preserved. |
| veto diagnostics | Scorer loosened; fixture contents drift; tests inspect only synthetic examples; CS72 old failures relabeled as success; product/runtime touched; passing fields filled by wrapper rather than captured worker output. |
| explanatory diagnostics | Per-condition old/new score summaries. |
| not concluded | Claude worker compliance, generalization beyond PR-01, benchmark victory, product/runtime readiness. |

## Forbidden Claims Or Actions

- Do not claim broad benchmark adequacy from PR-01 regression tests.
- Do not edit old captured outputs.
- Do not call external services.

## Exact Next-Phase Handoff Conditions

Phase 02 may start after:

```text
CS74_CONTRACT_REGRESSION_GATES_PASS_CLAUDE_WORKER_SMOKE_READY
```

## Stop Conditions

Stop if tests can pass only by changing scorer criteria or rewriting old outputs.
