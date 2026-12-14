# CS74 Phase 02 Claude Worker Surface Smoke Result

Date: 2026-06-30

Status:

```text
CS74_CLAUDE_WORKER_SMOKE_PASSED
```

## Objective

Run the same CS73 surface-agent envelope through Claude Code worker `sonnet` / `medium` and package the
outputs with the unchanged CS72 surface-smoke scorer.

## Result

Claude worker returned structured outputs for all five non-product PR-01 conditions. Packaging result:

- runnable conditions: 5;
- machine-contract pass: 5/5;
- human-decision pass: 5/5;
- leakage pass: 5/5;
- primary pass: 5/5;
- failures: 0;
- `ai_junior_pi`: blocked by true human boundary, not simulated.

## Artifacts

- Prompts:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs74_subagent_envelope_operationalization_2026_06_30/phase_02_claude_worker_surface_smoke/prompts/`
- Captured outputs:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs74_subagent_envelope_operationalization_2026_06_30/phase_02_claude_worker_surface_smoke/captured_outputs/`
- Packaged report:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs74_subagent_envelope_operationalization_2026_06_30/phase_02_claude_worker_surface_smoke/cs72_surface_smoke_report.json`
- Run tree:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs74_subagent_envelope_operationalization_2026_06_30/phase_02_claude_worker_surface_smoke/runs/PR-01/`

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| Claude Code worker follows the CS73 envelope for PR-01 surface smoke. | PASS: 5/5 runnable conditions pass machine, human, leakage, and primary scoring. | PASS: scorer unchanged, product/runtime blocked, no forbidden artifacts. | Generalization beyond PR-01 and beyond the fixed envelope remains untested. | Finalize CS74 handoff and use the envelope contract as the default worker-surface protocol. | No product capability, benchmark victory, raw API performance, held-out performance, implementation readiness, funding readiness, scientific correctness, or AI Junior PI runtime readiness. |

## Non-Claims

- no product capability;
- no benchmark victory;
- no held-out performance;
- no raw API performance;
- no implementation readiness;
- no funding readiness;
- no scientific correctness;
- no AI Junior PI product/controller runtime.
