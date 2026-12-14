# Reboot Handoff Reset Memo: Audit-Replicate V38 Scheduler Slice

Date: 2026-07-10
Branch observed before reboot: `main`

## Start Here

Read these first after reboot:

1. `AGENTS.md`
2. `docs/AIpostdoc/mission_control.md`
3. `docs/AIpostdoc/mission_control_state.json`
4. `docs/plans/audit_replicate_v38_live_supervised_scheduler_goal_plan_2026_07_10.md`
5. `docs/AIpostdoc/results/audit_replicate_v38_phase0_1_scheduler_loop_result_2026_07_10.md`

Then run:

```text
python3 docs/AIpostdoc/validate_mission_control.py
python3 -m pytest tests/test_audit_replicate_cli.py -q
```

Last observed results before this memo:

```text
mission-control validation: accepted
tests/test_audit_replicate_cli.py: 49 passed
PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate scheduler-run --help: rendered
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py: passed
```

## Completed In V38 Phase 0-1

The bounded local goal was completed:

```text
Pursue Audit-Replicate V38 Phases 0-1 as a bounded local implementation goal:
freeze V37 baseline into a gap ledger, implement the local deterministic
scheduler-run loop around the V37 frontier ledger, add focused tests for
continue/close/budget-stop behavior, run checks, and write a phase result.
```

Implemented local controller behavior:

- run directories now require and validate `scheduler_progress_ledger.jsonl`;
- run directories now require and validate `scheduler_heartbeat.jsonl`;
- `audit-replicate scheduler-run` exists;
- `scheduler-run --mode continue_once` records continued safe-local work;
- `scheduler-run --mode close_selected_node` closes a selected safe-local node;
- `scheduler-run --mode attempt_stop` routes through the existing
  ledger-derived stop-check;
- `local_scheduler_run` is listed in the safe-local protected-action scope.

Important source locations:

- `src/dynaremcp/audit_replicate.py`
  - `run_audit_replicate_scheduler_once`
  - scheduler progress/heartbeat payload helpers
  - scheduler progress/heartbeat validators
  - `local_scheduler_run` safe-local scope
- `src/dynaremcp/cli.py`
  - `audit-replicate scheduler-run` parser and dispatcher
- `tests/test_audit_replicate_cli.py`
  - scheduler-run tests around the V37 frontier-ledger tests

## Evidence Artifacts

Phase result:

```text
docs/AIpostdoc/results/audit_replicate_v38_phase0_1_scheduler_loop_result_2026_07_10.md
```

Gap ledger:

```text
docs/AIpostdoc/results/audit_replicate_v38_goal_gap_ledger_2026_07_10.md
docs/AIpostdoc/results/audit_replicate_v38_gap_ledger.json
```

Earlier focused reset memo:

```text
docs/AIpostdoc/reset_memos/audit_replicate_v38_phase0_1_scheduler_loop_reset_memo_2026_07_10.md
```

This reboot handoff memo:

```text
docs/AIpostdoc/reset_memos/audit_replicate_v38_reboot_handoff_reset_memo_2026_07_10.md
```

## Current Git/Worktree Warning

The worktree was already dirty before this V38 scheduler slice. Do not revert
unrelated changes.

Observed focused status before reboot:

```text
 M src/dynaremcp/cli.py
?? docs/AIpostdoc/reset_memos/audit_replicate_v38_phase0_1_scheduler_loop_reset_memo_2026_07_10.md
?? docs/AIpostdoc/results/audit_replicate_v38_gap_ledger.json
?? docs/AIpostdoc/results/audit_replicate_v38_goal_gap_ledger_2026_07_10.md
?? docs/AIpostdoc/results/audit_replicate_v38_phase0_1_scheduler_loop_result_2026_07_10.md
?? src/dynaremcp/audit_replicate.py
?? tests/test_audit_replicate_cli.py
```

`src/dynaremcp/audit_replicate.py` and
`tests/test_audit_replicate_cli.py` appear as untracked in this checkout even
though they contain substantial V37/V38 work. Treat them as live work products,
not disposable scratch files.

## Remaining V38 Gaps

Closed:

- G1: local deterministic scheduler loop, with limits.

Still open:

- G2: worker-output ingestion into typed frontier-node proposals;
- G3: forced stop-check before final-response packet generation;
- G4: protected-boundary safe-adjacent-work continuation;
- G5: real worker integration behind explicit authorization;
- G6: fresh small-paper pilot;
- G7: product-readiness and benchmark evaluation.

## Next Legitimate Frontier

The next implementation frontier under the V38 plan is Phase 2:

```text
audit-replicate ingest-worker-output RUN_DIR --worker-output FILE
```

Purpose: convert bounded worker output into typed, validated frontier-node
proposals without trusting free prose as truth.

Before executing Phase 2:

- perform a skeptical plan audit;
- state the evidence contract;
- add/update a focused subplan or result note under `docs/plans` or
  `docs/AIpostdoc/results`;
- keep the command local and deterministic;
- add tests showing vague worker output cannot create untyped or promoted
  nodes.

## Forbidden Without Fresh Authorization

Do not launch or imply authorization for:

- real Claude/Codex worker execution;
- web retrieval;
- Dynare runtime;
- pydsge runtime;
- broad MCMC or posterior sampling;
- source YAML/data/model edits;
- external disclosure;
- product-readiness, benchmark-victory, funding, scientific-correctness, or
  unsupervised-autonomy claims.

## Nonclaims To Preserve

This V38 scheduler slice does not claim:

- product readiness;
- funding readiness;
- benchmark victory;
- scientific correctness;
- live real-agent autonomy;
- universal paper replication;
- unsupervised safety beyond local deterministic fixtures.

## Reboot Instruction For Next Agent

After reboot, do not restart from the old BGS final-report/debugging thread.
The immediate context is AI Junior PI audit-replicate controller productization.
V38 Phase 0-1 is complete. Continue only from the open V38 gaps, starting with
Phase 2 worker-output ingestion unless the user redirects.
