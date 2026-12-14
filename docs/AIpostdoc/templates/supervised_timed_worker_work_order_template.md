# Supervised Timed Worker Work Order Template

Date:

Work order ID:

Supervisor:

Worker:

Time box:

## Objective

State one finite endpoint-preserving objective. Do not state an artifact count
as the objective.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_candidate_model` / `honest_non_identifiability_report` / other named endpoint |
| current board state | |
| winning line | |
| current move value | |

## Allowed Work

List the exact work classes the worker may execute without returning to the PI.

## Forbidden Work

List hard stops, including source/model edits, external disclosure, long runtime,
posterior/final-model claims, branch deletion, and irreversible actions unless
explicitly authorized.

## Evidence Contract

| field | contract |
| --- | --- |
| question | |
| baseline/comparator | |
| primary criterion | |
| veto diagnostics | |
| explanatory diagnostics | |
| not concluded | |
| preserving artifact | |

## Node Discovery Protocol

The worker may create node proposal cards only. The worker may expand a new node
only after supervisor review classifies it as `EXPAND_NOW`.

| class | definition |
| --- | --- |
| `EXPAND_NOW` | directly blocks or materially repairs the work-order objective inside the same evidence contract |
| `RECORD_AND_DEFER` | relevant but not needed for the current objective |
| `STOP_AND_ESCALATE` | crosses correctness, source/model edit, external disclosure, cost, irreversible-state, publication, project-direction, or PI judgment boundary |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | work order acceptance log |
| every N minutes or phase | progress ledger row |
| node found | node proposal card |
| end | worker close draft and artifact manifest |

## Supervisor Review Requirements

State what the supervisor must review before continuing, approving expansion, or
closing the run.

## Close Requirements

The final close must include: artifact manifest, decision table, node-card
disposition, evidence-contract status, non-claims, next frontier, and senior-PI
readout.
