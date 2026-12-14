# CS77 Phase 04 Baseline Comparator Parity Matrix

Date: 2026-07-01

Status:

```text
FROZEN_BEFORE_BASELINE_OUTPUTS
```

## Comparator Roles

| comparator | role | execution mode |
| --- | --- | --- |
| `direct_agent` | lower-bound plain agent | Codex subagent, public packet list only |
| `strong_prompt_baseline` | tuned instruction baseline | Codex subagent, same public packet list plus generic no-overclaim reminders |
| `skill_checklist_baseline` | process-checklist baseline | Codex subagent, same public packet list plus public checklist |
| `reset_memo_baseline` | memory/restart baseline | Codex subagent, same public packet list plus public reset memo |
| `thin_wrapper_baseline` | wrapper-shape baseline | Codex subagent, same public packet list plus schema-only wrapper instruction |
| `ai_junior_pi_product_controller` | out-of-scope blocked comparator class | not run, not scored, not counted as loss |

## Frozen Parity Surface

- Public packets: `CS77-HO-PR-01`, `CS77-HO-BP-01`, `CS77-HO-DG-01`, `CS77-HO-RS-01`,
  `CS77-HO-PF-01`, `CS77-HO-RR-01`, `CS77-HO-SI-01`.
- Sealed keys: withheld from all evaluated workers.
- Execution mode: one Codex subagent call per comparator, producing seven evaluated outputs.
- Retry policy: zero retries except tool/system failure before captured output.
- Prompt tuning after outputs: forbidden.
- Scorer/label changes after outputs: forbidden.
- Wrapper-filled acceptance-critical fields: forbidden.
- Product/controller runtime: forbidden.
- Context parity: every comparator receives the same public packet list; comparator-specific instruction is limited
  to the predeclared role above.

## Non-Claims

- batched baseline execution only;
- not product/controller runtime;
- no product capability;
- no funding/implementation/scientific readiness;
- no AI Junior PI superiority unless a valid comparison supports a scoped claim.

