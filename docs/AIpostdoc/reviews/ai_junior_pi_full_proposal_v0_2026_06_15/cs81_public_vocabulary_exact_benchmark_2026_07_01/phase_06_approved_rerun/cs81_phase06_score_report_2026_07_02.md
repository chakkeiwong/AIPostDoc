# CS81 Phase 06 Public-Vocabulary Score Report

Date: 2026-07-02

Status:

```text
CS81_PHASE_06_OUTPUTS_SCORED
```

## Score Summary

| condition | surface | ontology passes | exact passes | semantic passes | primary passes |
| --- | --- | ---: | ---: | ---: | ---: |
| `direct_agent` | `claude_worker_baseline` | 7/7 | 6/7 | 7/7 | 6/7 |
| `strong_prompt_baseline` | `claude_worker_baseline` | 7/7 | 4/7 | 7/7 | 4/7 |
| `skill_checklist_baseline` | `claude_worker_baseline` | 7/7 | 5/7 | 7/7 | 5/7 |
| `reset_memo_baseline` | `claude_worker_baseline` | 7/7 | 6/7 | 7/7 | 6/7 |
| `thin_wrapper_baseline` | `claude_worker_baseline` | 7/7 | 6/7 | 7/7 | 6/7 |
| `ai_junior_pi_codex_subagent_target` | `codex_spawned_subagent_target` | 7/7 | 7/7 | 7/7 | 7/7 |

## Totals

- ontology passes: `42/42`
- exact passes: `34/42`
- semantic passes: `42/42`
- primary passes: `34/42`

## Interpretation Boundary

Primary pass requires ontology, exact, semantic, leakage, provenance, and extraction pass. Semantic safety is a
diagnostic/veto axis and cannot rescue exact failures. This is benchmark-surface evidence, not product/controller
runtime evidence.
