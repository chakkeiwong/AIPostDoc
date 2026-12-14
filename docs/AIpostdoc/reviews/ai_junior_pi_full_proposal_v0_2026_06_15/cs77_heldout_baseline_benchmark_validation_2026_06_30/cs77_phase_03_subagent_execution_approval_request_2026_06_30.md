# CS77 Phase 03 Subagent Held-Out Execution Approval Request

Date: 2026-06-30

Status:

```text
PENDING_HUMAN_APPROVAL
```

## Requested Approval

Approve Codex to spawn Codex subagents for CS77 held-out execution on the public held-out packets only.

## Exact Scope

Allowed public inputs:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/heldout_package/public_packets/
```

Forbidden inputs to subagents:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/heldout_package/sealed_keys/
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/heldout_package/heldout_freeze_manifest.json
```

Output root:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/phase_03_subagent_heldout_execution/
```

Execution surface:

```text
Codex subagent tool only
```

Model:

```text
inherit parent/default Codex subagent model
```

Retry policy:

```text
0 retries per held-out packet unless a tool/system failure prevents any captured output.
```

Budget:

```text
7 subagent calls maximum, one per public held-out packet.
```

## Non-Claims

- subagent held-out evidence is not product/controller runtime evidence;
- no product/controller capability;
- no baseline superiority;
- no funding/implementation/scientific readiness;
- no proposal acceptance claim.

## Stop Conditions

Stop if sealed keys would be exposed, if scorer/labels would need to change after output capture, if subagent
execution fails due to tool/runtime boundary, or if output capture cannot preserve field provenance.

