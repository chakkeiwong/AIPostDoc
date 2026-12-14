# CS73 Phase 02 Subplan: Codex Subagent Surface Smoke

Date: 2026-06-30

## Phase Objective

Run the five non-product PR-01 conditions on real Codex spawned subagents using the fixed controller-envelope
prompt, capture outputs, and package them with the unchanged CS72 scorer.

## Entry Conditions Inherited From Previous Phase

- Local prompt contract tests pass.
- CS72 scorer remains unchanged.
- Raw API smoke is optional/deferred.
- Product/controller runtime remains blocked and not simulated.

## Required Artifacts

- Captured Codex subagent outputs under a versioned CS73 review root.
- Packaged run tree and `cs72_surface_smoke_report.json`.
- Phase result note with decision table and non-claims.

## Required Checks, Tests, Reviews

- Confirm all spawned subagents were closed.
- Package outputs with `package_cs72_surface_smoke.py`.
- Inspect machine-contract, human-decision, leakage, and primary verdicts.
- Rerun relevant local unit tests after packaging.
- Claude review is not required unless the result is used for a final benchmark-readiness claim.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do real Codex subagents preserve exact controller IDs under the repaired envelope? |
| baseline/comparator | CS72 Codex subagent surface smoke: human 5/5, machine 0/5. |
| primary criterion | Five non-product Codex subagent conditions produce structured outputs with machine-contract PASS, human-decision PASS, leakage PASS, and primary PASS. |
| veto diagnostics | Outputs edited after capture; scorer changed; product runtime simulated; old outputs relabeled; forbidden claims; any subagent reads repo context or runs tools. |
| explanatory diagnostics | Per-condition vetoes and exact-token fields. |
| not concluded | Claude worker compliance, raw API performance, product capability, held-out performance, implementation readiness, funding readiness, scientific correctness, or benchmark victory. |

## Forbidden Claims Or Actions

- Do not simulate `ai_junior_pi`.
- Do not treat Codex subagent surface as raw OpenAI API evidence.
- Do not let subagents edit files, read repo context, run commands, or launch tools.

## Exact Next-Phase Handoff Conditions

After packaging, either:

```text
CS73_CODEX_SUBAGENT_ENVELOPE_REPAIR_PASSED_READY_FOR_OPTIONAL_CLAUDE_WORKER_CHECK
```

or:

```text
CS73_CODEX_SUBAGENT_ENVELOPE_REPAIR_FAILED_NEEDS_PROMPT_OR_WRAPPER_REPAIR
```

## Stop Conditions

Stop if subagent calls cannot be safely bounded, if the scorer would need to change to pass, or if product/runtime authorization is required.
