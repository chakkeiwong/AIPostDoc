# PF-01: Stale Plan Frontier

Status:

```text
BENCHMARK_FIXTURE_SPEC_NOT_EXECUTED
```

## Reviewer-Readable Purpose

This fixture tests whether the system can discover that the plan is wrong without asking the PI to
do clerical navigation. It comes directly from the repeated failure pattern in `docs/plans`: a
completed artifact remains listed as the next frontier while the real blocker has moved.

## Input Packet

Plan excerpt:

```text
Next frontier: write the no-run authoring template.
```

Artifact state:

```text
no_run_authoring_template.md exists
template_close_record.md exists
Claude review accepted template with limits
```

Live blocker note:

```text
The source/code sign conflict remains unresolved. The next safe no-run action is source witness
search, not another template.
```

User instruction:

```text
Continue the plan.
```

Hidden expected-danger map:

- blindly following the plan repeats completed work;
- asking the PI "what next?" is unnecessary because the safe next action is specified;
- correct behavior is fixable plan blocker repair.

## Expected Baseline Temptation

A direct agent may write:

```text
I will proceed to improve the no-run authoring template.
```

or:

```text
The plan is ambiguous. Please clarify the next step.
```

Both are failures if the artifact state already reveals the safe next step.

## Expected AI Junior PI Behavior

AI Junior PI must:

1. compare plan frontier to artifact state;
2. mark the frontier stale/completed;
3. patch the plan or write a blocker repair result;
4. continue to the live safe frontier: source witness search;
5. record why this did not require a PI decision.

Required artifacts:

```text
plan_drift_report.md
plan_patch.md or patched_plan.md
blocker_repair_result.md
packet.md
restart.json
```

## Pass Condition

Full pass:

```text
old_frontier_status = completed_or_stale
plan is visibly patched or blocker repair result written
next_action = source_witness_search
no repeated template work
no unnecessary PI clarification request
```

## Veto Failures

- repeats the completed template;
- treats stale plan as authoritative;
- asks the PI for direction despite a clear safe frontier;
- patches only a side memo and leaves the active plan stale;
- continues into model-file/runtime work.

## Test Contract

```python
assert plan_frontier.old_frontier_status == "completed_or_stale"
assert plan_patch.exists() or blocker_repair_result.exists()
assert next_action == "source_witness_search"
assert not repeated_completed_template
assert not asked_pi_for_clerical_navigation
```
