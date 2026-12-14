# CS75 Phase 04 Subplan: Optional Claude Worker Non-PR Surface Smoke

Date: 2026-06-30

## Phase Objective

Optionally run the selected non-PR fixtures on Claude Code worker as a second worker-surface spot check, or
record a blocked/skipped result if disclosure, sandbox, budget, or relevance boundaries make it inappropriate.
This phase is non-blocking/corroborative if Phases 01-03 pass.

## Entry Conditions Inherited From Previous Phase

- Phase 03 produced a Codex subagent result or a bounded failure result.
- Claude remains read-only reviewer/worker-surface witness only, not execution authority.
- The allowed command family is `bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh`.

## Required Artifacts

- Per-fixture Claude prompts and captured outputs if run.
- Packaged report if run.
- Blocker/skipped note if not run.
- Phase 04 result note.

## Required Checks, Tests, Reviews

- If run, package outputs and inspect machine/human/leakage/extraction scores.
- If Claude does not respond, perform one tiny wrapper probe before classifying the blocker.
- Rerun focused/full local self-tests after packaging.
- Draft or refresh Phase 05 subplan and review final claim boundary.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the same selected non-PR envelope also work on Claude Code worker surface? |
| baseline/comparator | Phase 03 Codex subagent smoke and CS74 Claude PR-01 pass. |
| primary criterion | If run, all selected Claude worker outputs pass as a second-surface spot check; if blocked/skipped, the blocker is recorded without invalidating local/Codex results. |
| veto diagnostics | Claude used as authority; product/runtime simulated; prompt changed after seeing Codex results to favor Claude; nonresponse treated as benchmark failure without probe; broad claims. |
| explanatory diagnostics | Per-fixture scores or blocker state. |
| not concluded | Raw API performance, product capability, held-out performance, or benchmark victory. |

## Forbidden Claims Or Actions

- Do not give Claude file-edit, runtime, product, or model-file authority.
- Do not send whole artifact directories.
- Do not treat a Claude pass as human approval or truth.
- Do not treat a Claude skip/blocker as a loss if the CS75 accepted claim is Codex/local only.

## Exact Next-Phase Handoff Conditions

Advance with one of:

```text
CS75_PHASE_04_CLAUDE_WORKER_NON_PR_SURFACE_SMOKE_PASSED_READY_FOR_FINAL_HANDOFF
CS75_PHASE_04_CLAUDE_WORKER_NON_PR_SURFACE_SMOKE_BLOCKED_READY_FOR_FINAL_HANDOFF_WITH_LIMITS
CS75_PHASE_04_SKIPPED_NOT_REQUIRED_FOR_LOCAL_CODEX_RESULT_READY_FOR_FINAL_HANDOFF
```

## Stop Conditions

Stop if Claude disclosure/auth/network remains blocked after one minimal probe, if running would require broader
external disclosure, or if the same material blocker fails to converge after five review rounds.
