# AI Junior PI Work-Block State Writer

Date: 2026-07-05

Status:

```text
WORK_BLOCK_STATE_WRITER_EXECUTED
```

## Objective

Build the next mission-control-governed product slice: a durable work-block state writer that
records proposal mapping, gate status, close record, restart state, next frontier, and non-claims
before downstream AI Junior PI action.

This slice tests local state durability only. It does not claim product readiness, benchmark
victory, funding readiness, scientific correctness, live-loop readiness, or safe unsupervised
autonomy.

## Skeptical Plan Audit

This plan could fail by treating a generated directory as product capability. Repair: validate only
local state artifacts and keep all product and benchmark non-claims explicit.

This plan could fail by writing state from a stale mission-control snapshot. Repair: the writer must
read and require an accepted mission-control snapshot before writing.

This plan could fail by rerunning already-completed live-worker smoke work. Repair: use the existing
wrapper/live-worker results as context and leave the next frontier as an integration plan unless a
new evidence question is stated.

Audit verdict:

```text
AUDIT_PASS_SMALL_WORK_BLOCK_STATE_SLICE
```

## Evidence Contract

Question:

```text
Can the CLI write and validate a mission-control-aware work-block state directory that preserves
proposal mapping, gate status, close record, restart state, next frontier, and non-claim boundaries?
```

Comparator:

- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- existing `dynaremcp.ai_junior_pi_cli` command surface

Primary pass criterion:

- `work-block-state` writes the required work-block state artifacts;
- validation fails closed if mission control is malformed;
- focused tests cover the happy path and malformed mission-control refusal;
- direct smoke shows an accepted package and writes validation output;
- live mission-control state and milestones are refreshed after validation.

Veto diagnostics:

- state writer accepts a malformed mission-control snapshot;
- generated state lacks proposal mapping, gate status, close record, restart state, or next frontier;
- output claims product readiness, benchmark victory, scientific correctness, funding readiness, or
  safe unsupervised autonomy;
- old live-worker smoke work is rerun without a new evidence question.

Non-claims:

- product readiness
- benchmark victory
- funding readiness
- scientific correctness
- live-loop readiness
- safe unsupervised autonomy beyond local evidence

## Planned Work

1. Add `work-block-state` to `src/dynaremcp/ai_junior_pi_cli.py`.
2. Add validation for the generated work-block state directory.
3. Add focused tests for accepted output and malformed mission-control refusal.
4. Run focused pytest and a direct command smoke.
5. Write result/reset notes and refresh mission-control state/milestones.

## Stop Conditions

- mission-control validation fails and cannot be repaired locally;
- the slice would need external model/API/subagent execution, installs, network, destructive action,
  or runtime/model-file/YAML authorization;
- the next action would require product, benchmark, funding, or scientific claims.

