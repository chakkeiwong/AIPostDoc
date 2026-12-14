# CS72 Phase 07 Subplan: Authorized Execution Or Boundary Blocker

Date: 2026-06-29

Status:

```text
PHASE_07_COMPLETED_BLOCKED_NO_EXECUTION_HANDOFF_TO_PHASE_08
```

## Phase Objective

Either execute the CS72 benchmark under the frozen approved profile or write a boundary blocker that preserves
why execution cannot proceed.

## Entry Conditions Inherited From Previous Phase

- CS72 execution protocol is frozen.
- Scorer and packet validators are frozen.
- Model/API and product/runtime approval status is explicit.
- Thin wrapper remains a fair eligible baseline.

## Required Artifacts

- executed run trees under a CS72-specific execution root if approved.
- per-condition outputs, scorecards, run manifests, and aggregate report if approved.
- blocker result if execution is not approved.
- `phase_07_local_checks.md`
- `phase_07_result.md`
- refreshed Phase 08 subplan.

## Required Checks, Tests, And Reviews

- Before execution: rerun frozen local tests and preflight validators.
- During execution: enforce one call per condition unless protocol says otherwise.
- After execution: run scorer, aggregate report, forbidden-artifact scan, same-model rule check, non-claim scan.
- If AI Junior PI runtime lacks exact approval, record it as blocked, not simulated.
- Claude read-only result review if bounded disclosure and call budget permit.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What does CS72 show under the frozen approved execution profile, or what exact boundary prevents execution? |
| baseline/comparator | CS72 same-model execution protocol. |
| primary criterion | Approved run produces complete scored run trees, or blocker result accurately records missing authorization without simulation. |
| veto diagnostics | Hidden retries; criteria changed after outputs; product runtime invoked without approval; blocked condition simulated; missing scorecards; non-claims violated. |
| explanatory diagnostics | Per-condition output, scorecards, aggregate report, Claude review. |
| not concluded | Product capability, benchmark victory, held-out performance, funding readiness, implementation readiness, or scientific correctness. CS72 may report benchmark-instrument behavior and execution results only under the frozen contract. |
| preserving artifact | Phase 07 result or blocker. |

## Forbidden Claims And Actions

- Do not exceed approved call budget.
- Do not retry unless explicitly approved.
- Do not simulate product/controller runtime.
- Do not treat blocked AI Junior PI as a loss or a win.
- Do not change scorer criteria after observing outputs.

## Exact Next-Phase Handoff Conditions

Advance to Phase 08 only if:

- execution result or blocker result exists;
- local checks pass;
- aggregate interpretation preserves machine/human/wrapper distinctions and non-claims.

## Stop Conditions

Stop with a blocker result if approval is incomplete, if a command fails due credentials/package/network setup
outside approval, or if Claude/Codex do not converge after five material review rounds.

If scorer criteria appear defective after outputs, do not repair the scorer inside the same execution result.
Write an invalidation/blocker record that preserves the observed outputs as non-promotional evidence and
handoff to a new versioned repair cycle. Do not rank the affected execution as a valid benchmark result.
