# CS77 Phase 02 Subplan: Sealed Held-Out Variant Construction

Date: 2026-06-30

## Phase Objective

Construct sealed held-out variants for the tracked benchmark families without leaking answer keys. Public packets
and sealed keys must be separated before any evaluated worker sees the tasks.

## Entry Conditions Inherited From Previous Phase

- Phase 01 state freeze accepted.
- Scorer/test state is frozen and self-tests passed.
- No CS77 held-out outputs have been generated.

## Required Artifacts

- Public held-out packet directory.
- Sealed answer-key directory or sealed-key placeholder with restricted custody notes inside the CS77 artifact
  root.
- Held-out freeze manifest with packet hashes, answer-key hashes, origin provenance, scorer hash, and custody row.
- Leakage/invalidation validation report.
- Phase 02 result/close record.
- Refreshed/reviewed Phase 03 subplan.

## Required Checks, Tests, Reviews

- Validate every tracked family has at least one public packet and sealed answer-key row.
- Validate public packets do not contain exact sealed answer fields or scaffold terms.
- Validate origin provenance fields are present and answer-key hashes are frozen.
- Run full benchmark self-tests if scorer/test files change.
- Material Claude review only if CS77 disclosure approval exists; otherwise local audit/blocker.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can sealed held-out tasks be frozen without leakage before execution? |
| baseline/comparator | CS76 held-out design package and Phase 01 frozen state manifest. |
| primary criterion | All held-out rows pass packet/key/provenance/custody/leakage checks before any output exists. |
| veto diagnostics | Seed fixture relabeled as held-out; public packet reveals exact answer; missing provenance; scorer hash mismatch; outputs exist before key freeze. |
| explanatory diagnostics | Packet/key hashes and leakage report. |
| not concluded | Held-out performance or benchmark victory. |

## Forbidden Claims Or Actions

- Do not run subagents or baselines in Phase 02.
- Do not expose sealed answer keys in public prompts.
- Do not derive sealed answers from Phase 02/05 scored outputs.
- Do not call the package a held-out result.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS77_PHASE_02_HELDOUT_PACKAGE_FROZEN_READY_FOR_SUBAGENT_EXECUTION_APPROVAL
```

or stop with:

```text
CS77_PHASE_02_HELDOUT_CONSTRUCTION_BLOCKED
```

## Stop Conditions

Stop if leakage, missing provenance, hash mismatch, seed relabeling, or answer-key custody failure is found and
cannot be fixed before execution.

