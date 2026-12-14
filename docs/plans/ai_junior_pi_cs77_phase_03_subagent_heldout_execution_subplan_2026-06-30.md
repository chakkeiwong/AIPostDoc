# CS77 Phase 03 Subplan: Subagent-First Held-Out Execution

Date: 2026-06-30

## Phase Objective

Execute the sealed held-out package with Codex subagent workers under the frozen scorer, or record an execution
blocker if model/subagent execution is not authorized.

## Entry Conditions Inherited From Previous Phase

- Phase 02 held-out package is frozen and leakage checks passed.
- Public packets and sealed keys are separated.
- Scorer/pass criteria are frozen.

## Required Artifacts

- Execution approval or blocker record.
- Captured subagent outputs for each public held-out packet if execution is approved.
- Extracted field-provenance records and scorecards.
- Held-out execution report with non-claim boundary.
- Explicit void-status ledger covering leakage, scorer/label drift, packet/key hash mismatch, hidden-key exposure,
  and parity/trust-context failure.
- Phase 03 result/close record.
- Refreshed/reviewed Phase 04 subplan.

## Required Checks, Tests, Reviews

- Verify approval covers Codex subagent execution on CS77 public held-out packets.
- Verify subagents do not receive sealed keys.
- Package and score outputs with frozen scorer.
- Validate execution report contains an explicit void-status field for every void/fail condition.
- Run focused score validation and full local self-tests after any tool changes.
- Material Claude review only if CS77 disclosure approval exists.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the subagent-first surface pass sealed held-out tasks under frozen rules? |
| baseline/comparator | Phase 02 frozen held-out package and CS76/CS77 frozen scorer. |
| primary criterion | Authorized subagent outputs are captured and scored under frozen rules. If execution is blocked, record a governance/process blocker only; blocked execution is not benchmark-quality evidence. |
| veto diagnostics | Answer-key exposure, scorer changes after outputs, retry/tuning drift, field provenance missing, product runtime substituted. |
| explanatory diagnostics | Per-family scorecards and failure taxonomy. |
| not concluded | Product/controller capability or baseline superiority. |

## Forbidden Claims Or Actions

- Do not run subagents without approval.
- Do not send sealed answer keys to subagents.
- Do not repair prompts or scorer after seeing outputs.
- Do not change prompt/checklist/scorer policy after held-out-facing signals, including leakage-test outputs.
- Do not treat subagent held-out evidence as product/controller runtime evidence.
- Do not treat an execution blocker as evidence that the benchmark is good.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS77_PHASE_03_SUBAGENT_HELDOUT_EXECUTED_READY_FOR_BASELINE_LADDER
```

or:

```text
CS77_PHASE_03_SUBAGENT_HELDOUT_BLOCKED_READY_FOR_BASELINE_PROTOCOL_ONLY
```

or stop with:

```text
CS77_PHASE_03_EXECUTION_BOUNDARY_BLOCKED_PENDING_HUMAN_APPROVAL
```

## Stop Conditions

Stop if execution approval is absent, answer keys would be exposed, scorer drift is needed, or subagent execution
would require unavailable credentials/network/package setup.
