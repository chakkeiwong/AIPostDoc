# CS73 Phase 01 Subplan: Local Envelope Contract

Date: 2026-06-30

## Phase Objective

Create and test a reusable surface-agent prompt contract that instructs workers to preserve exact controller
IDs in machine fields while using prose only in the human packet.

## Entry Conditions Inherited From Previous Phase

- CS73 target is subagent/worker surface machine-contract repair.
- Raw API smoke is optional/deferred.
- Product/controller runtime is blocked and not simulated.
- Historical CS72 scorer and outputs are frozen.

## Required Artifacts

- `surface_agent_prompt_contract.py`.
- Local tests for fixed controller IDs and paraphrase regression.
- Updated deferred runner prompt source, if needed, so stale placeholder prompts do not remain.

## Required Checks, Tests, Reviews

- `python3 -m py_compile` on changed tools.
- `python3 -m unittest discover -s docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools -p 'test_*.py'`.
- Text scan for stale placeholder prompt text.
- Local Codex review; Claude not required unless scoring changes.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the local prompt contract encode the exact machine envelope required by CS72 scoring? |
| baseline/comparator | CS72 runner placeholder prompt and frozen dual-axis scorer. |
| primary criterion | Tests show exact envelope passes and semantically correct paraphrase still fails machine contract. |
| veto diagnostics | Scorer loosened; old outputs relabeled; prompt still invites choosing `same_document_repair` as `canonical_action`. |
| explanatory diagnostics | Prompt text inspection and full benchmark self-test suite. |
| not concluded | Real subagent compliance, Claude worker compliance, raw API performance, product capability, or benchmark victory. |

## Forbidden Claims Or Actions

- Do not claim live surface repair from local tests alone.
- Do not call external APIs.
- Do not edit CS72 historical score reports.

## Exact Next-Phase Handoff Conditions

Phase 02 may start when local tests pass and the prompt contract is ready for real Codex subagent calls:

```text
CS73_CODEX_SUBAGENT_SURFACE_SMOKE_READY
```

## Stop Conditions

Stop if local tests fail in a way that requires changing the scorer or retroactively reclassifying CS72 outputs.
