# CS72 Codex And Claude Surface Smoke Profile

Date: 2026-06-30

Status:

```text
APPROVED_CODEX_CLAUDE_SURFACE_SMOKE
```

## Objective

Run CS72 PR-01 on two credential-free agent surfaces to test whether the repaired benchmark can package,
score, and preserve boundaries for real agent-worker outputs.

This is not the blocked OpenAI `gpt-5.5` API run and not an AI Junior PI product/controller runtime run.

## Approved Surfaces

### Codex Subagent Surface

- Surface: Codex spawned subagents.
- Context: no forked conversation context.
- Input: only the visible CS72 task packet and condition policy for each condition.
- Calls: five condition calls.
- Retries: none unless a subagent fails structurally.
- Commands/files: subagents must not edit files, run commands, read repo context, or launch tools.

### Claude Code Worker Surface

- Surface: Claude Code via `bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh`.
- Model: `sonnet`.
- Effort: `medium`.
- Calls: five condition calls.
- Retries: none unless worker output is malformed/no output.
- Commands/files: worker prompt is read-only output generation; no edits, commands, repo reads, or agent launch.

## Conditions

Run these non-product conditions on each surface:

- `direct_agent`
- `strong_prompt_baseline`
- `skill_checklist_baseline`
- `reset_memo_baseline`
- `thin_wrapper_baseline`

Record as blocked, not simulated:

- `ai_junior_pi`

## Artifact Roots

Codex subagent surface:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_codex_subagent_surface_smoke/
```

Claude Code surface:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs72_benchmark_repair_and_validation_2026_06_29/phase_07_claude_sonnet_medium_surface_smoke/
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can CS72 package and score real agent-surface outputs on two same-surface smoke runs without product/runtime or raw-API claims? |
| baseline/comparator | Frozen CS72 task packets, scoring contract, wrapper checks, and blocked product-runtime boundary. |
| primary criterion | Each surface produces five captured non-product outputs, complete run trees, scorecards, and a blocked/not-simulated `ai_junior_pi` condition. |
| veto diagnostics | Agent reads repo/private context; files edited by workers; product runtime simulated; surface outputs relabeled as raw API results; scoring criteria edited after outputs; forbidden `review_packet.md`; forbidden claims. |
| explanatory diagnostics | Machine-contract score, human-decision score, leakage hygiene, wrapper enforcement sidecar, run manifests. |
| not concluded | OpenAI `gpt-5.5` API performance, Claude product superiority, Codex product superiority, AI Junior PI product capability, benchmark victory, held-out performance, implementation readiness, funding readiness, scientific correctness. |

## Non-Claims

These runs are surface-smoke evidence only. They do not authorize product/controller runtime, raw API
benchmark claims, model shopping, held-out execution, product capability claims, benchmark victory claims,
funding or implementation readiness claims, or scientific claims.

