# CS78 Phase 05 Subplan: Fresh Baseline Execution Approval Gate

Date: 2026-07-01

## Phase Objective

Prepare an exact approval packet for fresh same-surface baseline execution and stop or proceed according to the
approval state. This phase does not execute model/subagent/Claude-agent baseline calls.

## Entry Conditions Inherited From Previous Phase

- Phase 04 local controls accepted.
- Prompt builder, capture contract, dual-axis scorer, and mutation controls are frozen.
- No fresh CS78 runtime outputs exist.

## Required Artifacts

- Frozen pre-execution packet listing conditions, prompts, output roots, scorer hash, capture schema, retry/call
  cap, command family, and non-claim boundaries.
- Unique approval packet ID and packet hash that Phase 06 must quote back verbatim before execution.
- Human approval request for Phase 06.
- Approval or blocker record.
- Phase 05 result/close record.
- Refreshed/reviewed Phase 06 subplan.

## Required Checks, Tests, Reviews

- Validate every planned condition has a prompt, pre-execution manifest, output path, and capture validator row.
- Validate the approval packet has a stable packet ID and content hash.
- Validate sealed keys are excluded from prompts and execution inputs.
- Validate product/controller runtime is absent unless separately approved.
- Validate approval request is concrete enough to accept or reject without the user understanding low-level model
  jargon.
- Claude review for material approval-boundary clarity.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is fresh same-surface baseline execution precisely scoped, fair, capturable, and approved? |
| baseline/comparator | Phase 01-04 frozen local artifacts and CS77 same-surface comparator set. |
| primary criterion | Either Phase 06 execution is explicitly approved using the packet ID/hash, or a blocker records that no fresh execution evidence exists. |
| veto diagnostics | Ambiguous command/call cap; hidden sealed key in prompt; missing capture path; product runtime smuggled in; approval conflated with Claude review. |
| explanatory diagnostics | Pre-execution manifest validation and approval packet. |
| not concluded | Baseline performance or product capability. |

## Forbidden Claims Or Actions

- Do not execute model/subagent/Claude-agent baseline calls in Phase 05.
- Do not treat prior broad approvals as a substitute for the concrete Phase 06 packet if the packet changes scope.
- Do not ask Claude to authorize execution.
- Do not count a blocker as benchmark-quality evidence.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS78_PHASE_05_BASELINE_EXECUTION_APPROVED_READY_FOR_CLEAN_RERUN
```

or:

```text
CS78_PHASE_05_BASELINE_EXECUTION_BLOCKED_READY_FOR_AUDIT_WITH_LIMITS
```

or stop with:

```text
CS78_PHASE_05_APPROVAL_PACKET_BLOCKED
```

## Stop Conditions

Stop if approval is absent, ambiguous, does not quote the packet ID/hash, or is materially different from the
execution packet; if capture validation is not ready; or if execution would require product runtime, credentials,
package installs, or proposal edits.
