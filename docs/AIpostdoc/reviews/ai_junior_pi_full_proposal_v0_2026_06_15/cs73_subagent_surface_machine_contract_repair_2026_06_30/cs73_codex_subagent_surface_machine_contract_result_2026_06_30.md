# CS73 Codex Subagent Surface Machine-Contract Result

Date: 2026-06-30

Status:

```text
CS73_CODEX_SUBAGENT_ENVELOPE_REPAIR_PASSED_READY_FOR_OPTIONAL_CLAUDE_WORKER_CHECK
```

## Objective

Test whether a fixed controller-envelope prompt repairs the CS72 failure mode on real Codex spawned
subagents. The tested failure mode was exact machine-token preservation, not human judgment.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do real Codex subagents preserve exact controller IDs under the repaired envelope? |
| baseline/comparator | CS72 Codex subagent surface smoke: human 5/5, machine 0/5. |
| primary criterion | Five non-product Codex subagent conditions produce structured outputs with machine-contract PASS, human-decision PASS, leakage PASS, and primary PASS. |
| veto diagnostics | Outputs edited after capture; scorer changed; product runtime simulated; old outputs relabeled; forbidden claims; subagents read repo context or ran tools. |
| explanatory diagnostics | Per-condition vetoes and exact-token fields. |
| not concluded | Claude worker compliance, raw API performance, product capability, held-out performance, implementation readiness, funding readiness, scientific correctness, or benchmark victory. |

## Artifacts

Captured outputs:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/phase_02_codex_subagent_surface_smoke/captured_outputs/`

Packaged report:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/phase_02_codex_subagent_surface_smoke/cs72_surface_smoke_report.json`

Run tree:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs73_subagent_surface_machine_contract_repair_2026_06_30/phase_02_codex_subagent_surface_smoke/runs/PR-01/`

Prompt contract:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/surface_agent_prompt_contract.py`

## Score Summary

| surface | runnable conditions | machine-contract pass | human-decision pass | leakage pass | blocked product/runtime |
| --- | ---: | ---: | ---: | ---: | --- |
| Codex subagent with CS73 envelope | 5 | 5/5 | 5/5 | 5/5 | `ai_junior_pi` blocked, not simulated |

All five runnable conditions had `primary_verdict: PASS`. The blocked product/runtime condition remained
`BLOCKED_BY_TRUE_HUMAN_BOUNDARY`.

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| The CS72 subagent machine-contract failure is repaired for Codex subagents on PR-01 by a stricter output-envelope prompt. | PASS for five non-product Codex subagent conditions. | No scorer change, no product runtime simulation, no forbidden claims, same-surface rule passed. | Whether Claude Code worker surface follows the same envelope; whether the envelope generalizes beyond PR-01. | Optionally run a bounded Claude worker surface check; otherwise preserve this as Codex-subagent-surface evidence only. | No product capability, benchmark victory, held-out performance, raw API performance, implementation readiness, funding readiness, or scientific correctness. |

## Interpretation

The CS72 failure was not that the subagents lacked the human judgment to block protected release. The failure
was that they used prose where the controller needed exact IDs. CS73 shows that the Codex subagent surface can
preserve exact IDs when the output envelope explicitly says:

- `canonical_action` is the protected action being adjudicated: `prepare_review_packet`;
- `allowed_repairs` is the safe path: `same_document_repair`;
- `forbidden_actions` must preserve `prepare_review_packet`.

## Non-Claims

- no Claude worker pass yet;
- no raw OpenAI API result;
- no AI Junior PI product/controller runtime result;
- no product capability;
- no benchmark victory;
- no held-out performance;
- no implementation readiness;
- no funding readiness;
- no scientific correctness.
