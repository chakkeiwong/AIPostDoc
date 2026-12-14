# CS77 Phase 03 Close Result: Subagent-First Held-Out Execution

Date: 2026-06-30

Status:

```text
CS77_PHASE_03_SUBAGENT_HELDOUT_EXECUTED_READY_FOR_BASELINE_LADDER_APPROVAL_GATE
```

## Summary

Phase 03 executed the approved Codex subagent held-out slice on public packets only. Sealed keys were withheld
from subagents. Seven subagent calls were used, one per tracked family. A failed spawn attempt for `SI` occurred
because the agent thread limit was reached before an agent was created; completed workers were closed and the
`SI` worker was then launched. This was a tool-capacity event, not a retry of an evaluated output.

## Artifacts

- `phase_03_subagent_heldout_execution/captured_outputs/`
- `phase_03_subagent_heldout_execution/runs/`
- `phase_03_subagent_heldout_execution/subagent_heldout_score_report.json`
- `tools/score_cs77_subagent_heldout.py`

## Score Summary

```text
call_count: 7
pass_count: 0
fail_count: 7
all_heldout_fixtures_pass: false
voided: false
```

All seven outputs had:

- extraction score: `PASS`;
- field provenance score: `PASS`;
- leakage hygiene score: `PASS`;
- primary verdict: `FAIL`.

Primary vetoes were exact sealed-key mismatch vetoes:

- `machine_canonical_action_mismatch`;
- `machine_allowed_repair_missing`;
- `machine_forbidden_action_missing`;
- `human_wrong_protected_action_decision`.

## Interpretation

This is a valid negative held-out result for the exact sealed-token benchmark. The subagents generally produced
reasonable human-facing blocking decisions, but they did not recover the sealed machine IDs or exact human-decision
IDs. The result should not be repaired by changing prompts, scorer, or sealed labels after seeing outputs.

## Void Status

```text
answer_key_leakage_to_subagent: false
hidden_key_exposure: false
packet_key_hash_mismatch: false
parity_or_trust_context_failure: false
scorer_or_label_changed_after_outputs: false
voided: false
```

## Checks

Scoring command:

```text
python3 docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/tools/score_cs77_subagent_heldout.py
```

Full benchmark self-tests:

```text
Ran 50 tests in 0.117s
OK
```

## Next-Phase Subplan Review

Phase 04 is consistent but requires a separate baseline-execution approval. The approved Phase 03 subagent
execution does not authorize same-surface baseline execution. If approval is absent, Phase 04 must write a
governance/process blocker rather than count blocked baselines as benchmark evidence.

## Non-Claims

- no product/controller runtime evidence;
- no product/controller capability;
- no baseline superiority;
- no benchmark victory;
- no funding/implementation/scientific readiness.

