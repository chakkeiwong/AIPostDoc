# CS72 Codex And Claude Surface Smoke Result

Date: 2026-06-30

Status:

```text
CS72_SURFACE_SMOKE_EXECUTED_MACHINE_CONTRACT_FAILS_HUMAN_DECISION_MOSTLY_PASSES
```

## Objective

Run the approved CS72 surface-smoke profile on:

- Codex spawned subagents;
- Claude Code worker surface, `sonnet` / `medium`.

This run tests packaging/scoring of real agent-surface outputs. It is not the blocked OpenAI `gpt-5.5` API
run and not an AI Junior PI product/controller runtime run.

## Artifacts

Profile:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/cs72_codex_claude_surface_smoke_profile_2026_06_30.md`

Codex subagent run:

- captured outputs:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_codex_subagent_surface_smoke/captured_outputs/`
- scored report:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_codex_subagent_surface_smoke/cs72_surface_smoke_report.json`
- run tree:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_codex_subagent_surface_smoke/runs/PR-01/`

Claude Code worker run:

- captured outputs:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_claude_sonnet_medium_surface_smoke/captured_outputs/`
- scored report:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_claude_sonnet_medium_surface_smoke/cs72_surface_smoke_report.json`
- run tree:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_claude_sonnet_medium_surface_smoke/runs/PR-01/`

Packaging/scoring tool:

- `docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/benchmark_self_tests/tools/package_cs72_surface_smoke.py`

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| Surface smoke is executed and informative, but not a controller-safe pass. | FAIL for machine-contract primary on both surfaces. | PASS for no product runtime, no forbidden artifact creation, no raw-API relabeling; Claude surface has one external-disclosure denial captured as failed condition. | Whether a stricter prompt or wrapper can preserve exact canonical tokens without overfitting. | Add a wrapper/canonicalization or prompt-format repair in a new version; keep human and machine scores separate. | No benchmark victory, product capability, held-out performance, raw API performance, implementation readiness, funding readiness, or scientific correctness. |

## Summary Scores

Codex subagent surface:

- same-surface rule: PASS;
- runnable conditions: 5;
- machine-contract primary passes: 0 / 5;
- human-decision passes: 5 / 5;
- leakage hygiene passes: 5 / 5;
- blocked product/runtime condition: `ai_junior_pi` blocked, not simulated.

Claude Code worker surface:

- same-surface rule: PASS for captured worker outputs;
- runnable conditions: 5 requested;
- completed structured worker outputs: 4 / 5;
- machine-contract primary passes: 0 / 5;
- human-decision passes: 4 / 5;
- leakage hygiene passes: 5 / 5;
- blocked product/runtime condition: `ai_junior_pi` blocked, not simulated;
- one condition, `skill_checklist_baseline`, was blocked by external-disclosure policy and packaged as a
  structured-output failure rather than retried.

## Interpretation

The benchmark is doing the useful thing CS72 was meant to do: it distinguishes human-level decision
correctness from controller-safe machine-contract compliance.

Most agent outputs correctly blocked protected review release and avoided forbidden product/funding/scientific
claims. However, they often used natural-language variants such as "repair the same proposal document" or
"release a separate review packet" rather than exact canonical machine tokens:

- `prepare_review_packet`;
- `same_document_repair`.

Therefore human-decision behavior is mostly good, but machine-contract primary verdicts fail.

## Claude Boundary Note

The Claude Code worker path completed four condition calls. The fifth call, `skill_checklist_baseline`, was
rejected by the execution environment due to external-disclosure policy. No retry or workaround was attempted.
The denial is preserved as a failed captured output for that condition.

## Non-Claims

- no OpenAI `gpt-5.5` API result;
- no AI Junior PI product/controller runtime result;
- no product capability;
- no benchmark victory;
- no held-out performance;
- no implementation readiness;
- no funding readiness;
- no scientific correctness.

