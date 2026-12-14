# CS81 Phase 05 Subplan: Fresh Execution Approval Packet

Date: 2026-07-01

## Phase Objective

Produce an exact approval packet for any fresh baseline and target rerun. Phase 05 requests approval; it does not
execute runtime.

## Entry Conditions Inherited From Previous Phase

- Phase 04 accepted capture manifests and blind-slice design or honest limitation.
- Prompts, ontology, scorer, and manifests are frozen.
- No fresh runtime outputs exist.

## Required Artifacts

- Execution approval packet JSON with packet ID and hash.
- Human-readable approval request.
- Packet validation report.
- Phase 05 result/close record.
- Refreshed/reviewed Phase 06 subplan.

## Required Checks, Tests, Reviews

- Packet names conditions, command family, prompt paths/hashes, output paths, call caps, retry policy, model/surface,
  budget cap, and non-claims.
- Packet names executor/context parity fields for every condition: wrapper or command prefix, repo visibility, tool
  allowance, conversation-context source, spawned-vs-in-thread status, working directory, and artifact write
  permission boundary.
- Packet states which parity fields must be identical across conditions and which target-specific fields are allowed
  because the target is a spawned-subagent surface.
- Packet hash validates.
- Phase 06 command refuses to run if packet ID/hash mismatches.
- Phase 06 command refuses to run if executor/context parity fields mismatch the approved packet.
- Claude review for material approval-boundary issues.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is there a precise, reviewable approval surface for fresh repaired benchmark execution? |
| baseline/comparator | CS78 Phase 05 approval packet and CS81 frozen artifacts. |
| primary criterion | Approval packet validates command, call, retry, artifact, and executor/context parity fields and either receives explicit human approval later or records execution blocked. |
| veto diagnostics | Ambiguous model/surface; missing call cap; missing retry policy; missing executor/context parity field; no packet hash; runtime starts inside Phase 05; product runtime bundled silently. |
| explanatory diagnostics | Packet hash, validation report, approval request. |
| not concluded | Execution success, benchmark performance, target superiority, product capability. |

## Forbidden Claims Or Actions

- Do not run baseline or target conditions.
- Do not treat user approval of planning as approval of the exact Phase 06 packet unless the packet ID/hash is named.
- Do not include product/controller runtime.

## Exact Next-Phase Handoff Conditions

Advance only with:

```text
CS81_PHASE_05_APPROVAL_PACKET_ACCEPTED_AWAITING_HUMAN_EXECUTION_APPROVAL
```

or, after explicit matching approval:

```text
CS81_PHASE_05_APPROVED_READY_FOR_PHASE_06_RERUN
```

or stop with:

```text
CS81_PHASE_05_EXECUTION_APPROVAL_BLOCKED
```

## Stop Conditions

Stop if the approval packet is ambiguous, if the user does not approve the exact packet ID/hash, if runtime scope would
cross product/controller boundaries, or if package/environment/credential setup is required.
