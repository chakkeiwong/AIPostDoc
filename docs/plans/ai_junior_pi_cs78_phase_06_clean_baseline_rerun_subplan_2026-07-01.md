# CS78 Phase 06 Subplan: Clean Same-Surface Baseline Rerun

Date: 2026-07-01

## Phase Objective

If Phase 05 approves execution, run a fresh same-surface baseline ladder under the repaired prompt, capture, and
scoring contracts. If not approved, write an execution blocker and preserve strict limits.

## Entry Conditions Inherited From Previous Phase

- Phase 05 either approved the exact Phase 06 packet or recorded a blocker.
- If approved, the approval record quotes the Phase 05 packet ID and packet hash verbatim.
- If approved, prompts, capture schema, scorer, and mutation controls are frozen before outputs.
- Sealed keys remain withheld from evaluated workers.

## Required Artifacts

- Captured output for each approved condition.
- Completed run manifest for each condition and fixture.
- Capture validation report.
- Dual-axis and exact-score report.
- Comparator parity and void-status ledger.
- Phase 06 result/close record or execution blocker.
- Refreshed/reviewed Phase 07 subplan.

## Required Checks, Tests, Reviews

- Pre-run skeptical audit and evidence contract restatement.
- Verify the Phase 05 approval record quotes the exact approval packet ID/hash before execution.
- Verify command family, call cap, retry policy, prompt hashes, and output roots match Phase 05 approval.
- Validate capture completeness before scoring.
- Score with frozen scorer only.
- Validate direct and strong-prompt outputs are durably captured.
- Validate product/controller lane is blocked/not scored unless separately approved.
- Run focused score/capture checks and full self-tests after execution artifacts are written.
- Claude review for material execution/result interpretation, not authorization.

## Evidence Contract

| field | contract |
| --- | --- |
| question | How do eligible same-surface baselines behave under repaired prompt/capture/scoring contracts? |
| baseline/comparator | CS77 same-surface baseline ladder, Phase 01-05 frozen CS78 artifacts, and approved Phase 06 execution packet. |
| primary criterion | Approved conditions have complete captured outputs, manifests, capture validation, scorecards, and parity/void-status records. If not approved, the phase closes as an execution blocker only. |
| veto diagnostics | Approval packet ID/hash mismatch; approval mismatch; missing output capture; hidden key exposure; prompt/scorer drift; retries outside cap; product runtime substitution; invalid comparator parity. |
| explanatory diagnostics | Per-condition scorecards, axis reports, manifest hashes, failure taxonomy. |
| not concluded | Product/controller capability, funding readiness, scientific correctness, or AI Junior PI superiority unless a later audit supports a much narrower comparison claim. |

## Forbidden Claims Or Actions

- Do not execute if Phase 05 did not approve the exact packet.
- Do not alter prompts, scorer, labels, or expected outcomes after seeing outputs.
- Do not count blocked product/runtime lanes as losses.
- Do not turn a local baseline result into product capability.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS78_PHASE_06_CLEAN_BASELINE_RERUN_COMPLETE_READY_FOR_AUDIT
```

or:

```text
CS78_PHASE_06_EXECUTION_BLOCKED_READY_FOR_AUDIT_WITH_LIMITS
```

or stop with:

```text
CS78_PHASE_06_EXECUTION_VOID_OR_BLOCKED
```

## Stop Conditions

Stop if approval is missing, mismatched, or does not quote the exact Phase 05 packet ID/hash; if capture fails; if
hidden keys are exposed; if scorer/prompt drift is detected; if retries exceed the approved cap; or if product
runtime becomes necessary.
