# Autonomous Review Loop Template

Review loop ID:

Target class:

Exact command:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Maximum rounds:

Artifacts to inspect:

Stop conditions:

Handoff contract under review, if applicable:

```text
entry conditions
required artifacts
decision inputs
required checks/tests/reviews
next-phase handoff conditions
forbidden claims/actions
stop conditions
```

## Authorization Boundary

This review loop is an internal validation step and does not require fresh PI approval when the
fields above are specified by the task, plan, or master program.

Claude or any other reviewer is a review witness, not an execution authority. A review verdict may
identify a fixable blocker or accept a bounded handoff, but it cannot authorize crossing human,
runtime, model-file, funding, product-capability, thesis, scientific-claim, privacy, destructive
action, or permission boundaries.

This loop does not authorize:

```text
commit
tag
push
install
clone
destructive command
private or unusually large download
long compute job
pydsge
MCMC/HMC/posterior/long likelihood work
explicit PI judgment gate
```

## Round Ledger

| round | prompt path | Claude verdict | Codex response | close status |
| --- | --- | --- | --- | --- |
| | | | | |

## Automatic Handling

| event | required action |
| --- | --- |
| `ACCEPT` | close loop and record scope of certification |
| valid `REJECT` | patch valid gap and rerun within budget |
| invalid/no-verdict output | rerun, tighten prompt, or embed inspection transcript within budget |
| API/network/auth failure | record infrastructure state and retry when safe |
| budget exhausted with unresolved veto | stop with precise blocker |

## Same-Subplan Repair Rule

For subplan or phase-handoff review, fixable problems must be patched in the same subplan or in an
explicitly superseding subplan that closes the old one. Do not create parallel plans that leave two
live next frontiers.

Stop after five review rounds for the same blocker. If unresolved, write a blocker result and stop
for clarification or human direction.

## Failure Label

Use when the agent asks for redundant PI approval to run this pre-authorized review loop:

```text
prompt_fatigue_due_to_redundant_review_permission_request
claude_review_treated_as_execution_authority
parallel_subplan_created_instead_of_repair
phase_handoff_review_exceeded_five_rounds_without_stop
```
