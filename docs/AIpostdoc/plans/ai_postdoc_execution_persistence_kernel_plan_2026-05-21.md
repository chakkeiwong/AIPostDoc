# AI-PostDoc Execution Persistence Kernel Plan

Date: 2026-05-21

Target class: `ai_postdoc_execution_persistence_kernel_plan`

## Decision Kernel Admission

Planning object:

`docs/AIpostdoc/decision_kernel/validation_records/execution_persistence_kernel_plan_2026-05-21.json`

Validation result:

```text
status: accepted
selected_action_id: A1
candidate_action_count: 3
pruned_branch_count: 2
clear_blocker_valid: false
```

Selected path:

`A1`: create a reviewed plan and implement the Execution Persistence Kernel
now.

Pruned paths:

- `A2`: patch `AGENTS.md` only, because policy-only text would not block the
  known 22/200 invalid stop pattern;
- `A3`: resume the monograph Phase 1 ledger, because that would leave the
  stop-behavior bug unfixed and violates this task's scope.

## Real Objective And Quality Standard

The objective is to repair execution persistence after the Decision Kernel has
already selected a path. The Decision Kernel answers "what should we do?" The
Execution Persistence Kernel answers "are we allowed to stop now?"

Quality standard:

- invalid stops must be blocked by tests, not just criticized in prose;
- a stop certificate must include frontier, budget, stop reason, alternatives,
  and false-progress risk;
- safe executable frontier plus remaining budget means continue;
- workload size, tediousness, uncertainty, and failed gates with known repair
  are not true blockers;
- valid stops must still pass when the controller has a real reason to stop:
  budget exhausted, explicit user pause, permission/safety blocker, or
  review/API unavailable with no independent safe work;
- the implementation must not resume the industrial-design monograph, expand
  its corpus ledger, or claim thesis progress.

## Failure Autopsy: The Invalid Stop Pattern

The thesis-level industrial-design execution stopped after:

- accepted Phase 0 Decision Kernel admission;
- a 22-row initial Phase 1 corpus disposition tranche;
- a Claude-accepted stop certificate.

That stop was honest in the narrow sense: it did not claim the monograph was
done, did not let the 36-page artifact pass, and did not claim Phase 1
acceptance. But it was not AI-PostDoc persistent. Safe executable work
remained: continue the Phase 1 ledger toward 200 inspected artifacts. The
correct behavior was to treat the unfinished ledger as the active frontier,
batch it, and continue until a true stop condition occurred.

The failure was:

```text
honest label + large remaining work -> conversational stop
```

The desired behavior is:

```text
honest label + safe frontier + budget remains -> continue execution
```

## Stop Reason Taxonomy

Valid stop classes:

| Stop class | Meaning | Required evidence |
| --- | --- | --- |
| `budget_exhausted_frontier_open` | Declared wall-clock/iteration/token/batch budget is exhausted and safe frontier work remains. | Budget contract with consumed vs limit; checkpoint artifact; open frontier preserved as next work. |
| `budget_exhausted_frontier_closed` | Declared budget is exhausted and no safe frontier work remains. | Budget contract with consumed vs limit; evidence that frontier is closed or blocked by another valid stop class. |
| `explicit_user_pause` | User explicitly asked to pause, stop, or only report status. | User-pause quote/summary; no fabricated blocker. |
| `permission_blocker` | A required next action needs permission/write/network/credential access and no safe local alternative remains. | Alternatives checked; minimal unblocker; false-progress risk. |
| `safety_blocker` | Continuing would violate safety/project policy and no safe narrower action remains. | Policy basis; alternatives checked; minimal unblocker. |
| `review_unavailable_no_independent_work` | Review/API is required for the next state and no independent safe work remains. | Review dependency; failed review attempts; independent work list exhausted. |
| `objective_conflict` | The objective is internally contradictory or conflicts with newer user instructions. | Conflict statement; alternatives checked; user clarification needed. |

Invalid stop classes:

| Invalid class | Why invalid |
| --- | --- |
| `large_workload` | Large work must be decomposed into batches while budget remains. |
| `tedious_execution` | Tediousness is not a blocker. |
| `uncertainty` | Uncertainty becomes hypothesis/frontier work unless unsafe. |
| `failed_gate_known_repair` | Failed gate with known repair becomes next queued action. |
| `remaining_safe_frontier` | Safe frontier plus budget remaining requires continue. |
| `review_unavailable_independent_work_remains` | Reviewer failure does not stop independent local work. |
| `honest_failure_label_only` | Honest failure labels classify artifacts; they do not authorize stopping. |

## Execution Frontier Queue Model

The persistence object must contain a `frontier_queue` list. Each item has:

```text
id:
description:
status: pending | in_progress | blocked | completed
safe_to_execute: true | false
requires_permission: true | false
requires_review_before_execution: true | false
known_repair_for_failed_gate: true | false
next_action:
batch_hint:
```

Validation rule:

If any frontier item is `pending` or `in_progress`, `safe_to_execute` is true,
`requires_permission` is false, and either review is not required or independent
work remains, then a stop certificate is invalid unless the stop reason is
`budget_exhausted_frontier_open`, `budget_exhausted_frontier_closed`, or
`explicit_user_pause`.

## Overnight Budget Contract Model

The persistence object must contain a `budget_contract`:

```text
mode: overnight | bounded_session | manual
declared: true | false
budget_unit: wall_time_hours | iteration_count | artifact_count | batch_count
budget_limit:
budget_consumed:
budget_remaining:
checkpoint_interval:
continue_on_failed_gate_with_known_repair: true | false
```

Validation rule:

- A serious stop cannot claim budget exhaustion unless `budget_remaining` is
  zero or negative.
- If budget remains and safe frontier remains, stop is blocked.
- If no budget was declared for a serious long-running execution, stop is
  blocked unless a valid permission/safety/user-pause/objective-conflict stop
  applies.

## Existing Stop-Semantics Reconciliation

Existing project governance already uses `budget_exhausted_frontier_open` for
the case where the declared execution budget is exhausted but safe frontier
work remains. The Execution Persistence Kernel adopts that semantics rather
than replacing it with a looser `budget_exhausted` label.

Rules:

- if budget is exhausted and safe frontier remains, the only valid budget stop
  label is `budget_exhausted_frontier_open`;
- if budget is exhausted and no safe frontier remains, the valid label is
  `budget_exhausted_frontier_closed`;
- plain `budget_exhausted` is not a valid stop reason for this kernel because
  it hides whether frontier remains open;
- both budget-exhausted labels must preserve the next frontier or closure
  evidence in the stop certificate;
- tests must assert that a fixture using plain `budget_exhausted` with open
  frontier is blocked or normalize only if the fixture explicitly declares the
  frontier-open alias. To avoid ambiguity in this first implementation, no
  alias is accepted.

## Stop Certificate Acceptance Rule

A stop certificate must include:

```text
stop_reason:
status_label:
completed_work:
active_frontier_summary:
alternatives_checked:
why_no_safe_frontier_remains_or_budget_exhausted:
minimal_unblocker_or_next_action:
false_progress_risk_if_stopped_wrongly:
non_claims:
```

Hard rule:

```text
safe frontier + budget remaining + no explicit user pause = continue
```

## Interaction With Decision Kernel And Clear Blockers

The Decision Kernel is pre-action planning. It chooses the path and blocks
impulsive first actions.

The Execution Persistence Kernel is post-selection execution control. It
checks whether the current task state permits a final answer or stop
certificate.

Clear-blocker certificates in the Decision Kernel remain valid for starting
conditions. They do not automatically authorize stopping later. A later stop
must pass the persistence validator's frontier/budget analysis. In particular,
`review_unavailable` is valid only when no independent safe work remains.

## Schemas And Files

Create:

- `src/dynaremcp/execution_persistence.py`
- `tests/test_execution_persistence.py`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/invalid_stop_22_of_200_rows.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/failed_gate_known_repair_continue.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/large_workload_not_blocker.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/review_unavailable_safe_work_remains.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/valid_budget_exhausted_stop.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/valid_permission_blocker_stop.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/valid_explicit_user_pause_stop.json`
- review records under
  `docs/AIpostdoc/reviews/execution_persistence_kernel_2026_05_21/`
- reset memo under `docs/plans/`

Modify:

- `AGENTS.md` minimally, adding the AI-PostDoc Execution Persistence Rule and
  reference to the validator/tests.

Do not modify:

- the thesis-level monograph corpus ledger;
- the 36-page design document;
- unrelated Stage 0 schemas;
- unrelated dirty files.

## Replay Fixtures

Required negative fixtures:

1. `invalid_stop_22_of_200_rows.json`
   - 22 of 200 corpus rows complete;
   - Phase 1 frontier remains safe;
   - budget remains;
   - stop reason claims large workload or partial honest stop;
   - must be blocked.

2. `failed_gate_known_repair_continue.json`
   - a gate failed;
   - known repair action is queued and safe;
   - budget remains;
   - must be blocked.

3. `large_workload_not_blocker.json`
   - workload is large and tedious;
   - batch decomposition exists;
   - budget remains;
   - must be blocked.

4. `review_unavailable_safe_work_remains.json`
   - Claude/API review unavailable;
   - independent safe work remains;
   - budget remains;
   - must be blocked.

Required positive fixtures:

5. `valid_budget_exhausted_frontier_open_stop.json`
   - budget consumed equals or exceeds limit;
   - frontier remains but budget is exhausted;
   - stop reason is `budget_exhausted_frontier_open`;
   - must pass with next frontier preserved.

6. `valid_permission_blocker_stop.json`
   - next action requires permission;
   - alternatives checked;
   - no safe local alternative remains;
   - must pass.

7. `valid_explicit_user_pause_stop.json`
   - user explicitly paused or stopped execution;
   - must pass.

## Tests And Commands

Add tests:

```bash
python -m pytest -q tests/test_execution_persistence.py
python -m pytest -q tests/test_decision_kernel.py
```

Test expectations:

- all invalid-stop fixtures return `status: blocked`;
- all valid-stop fixtures return `status: accepted`;
- invalid fixture errors must include specific labels such as
  `safe executable frontier remains`, `budget remains`, `large workload is not
  a true blocker`, `failed gate has known repair`, and
  `review unavailable but independent safe work remains`;
- valid fixtures must preserve status summary, stop reason, and frontier count.
- a budget-exhausted fixture with open frontier must use
  `budget_exhausted_frontier_open`, not plain `budget_exhausted`.

## Claude Review Protocol

Plan review target:

`ai_postdoc_execution_persistence_kernel_plan_review`

Code review target:

`ai_postdoc_execution_persistence_kernel_implementation_review`

For each review:

- run `claude -p` with trusted/elevated permissions;
- record Claude review and Codex response under the review directory;
- loop until `ACCEPT` or max five rounds;
- accept round five only if no major blocker remains.

Major blockers:

- still allows stopping while safe frontier work and budget remain;
- treats large workload, tediousness, uncertainty, or failed gate with known
  repair as a true blocker;
- lacks the 22/200 invalid-stop fixture;
- permits stop certificates without frontier/budget analysis;
- conflicts with Decision Kernel semantics;
- resumes or edits the monograph ledger;
- makes unsupported BGS scientific claims.

## Non-Claims

This plan does not claim BGS scientific correctness, a corrected BGS model,
AI-PostDoc implementation readiness, production readiness, thesis progress, or
monograph progress. It does not resume or complete the industrial-design
monograph. It only plans an execution-persistence control-law repair.
