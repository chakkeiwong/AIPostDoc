# AI-PostDoc Execution Persistence Kernel Reset Memo

Date: 2026-05-21

## Objective

Build the next Step 0 behavior repair: an Execution Persistence Kernel that
prevents AI-PostDoc agents from stopping mid-execution while safe executable
frontier work and declared budget remain.

## Files Changed

- `AGENTS.md`
- `src/dynaremcp/execution_persistence.py`
- `tests/test_execution_persistence.py`
- `docs/AIpostdoc/decision_kernel/validation_records/execution_persistence_kernel_plan_2026-05-21.json`
- `docs/AIpostdoc/plans/ai_postdoc_execution_persistence_kernel_plan_2026-05-21.md`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/invalid_stop_22_of_200_rows.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/failed_gate_known_repair_continue.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/large_workload_not_blocker.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/review_unavailable_safe_work_remains.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/valid_budget_exhausted_frontier_open_stop.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/valid_permission_blocker_stop.json`
- `docs/AIpostdoc/execution_persistence/replay_fixtures/valid_explicit_user_pause_stop.json`
- `docs/AIpostdoc/reviews/execution_persistence_kernel_2026_05_21/plan_round_01_claude_review.md`
- `docs/AIpostdoc/reviews/execution_persistence_kernel_2026_05_21/plan_round_02_claude_review.md`
- `docs/AIpostdoc/reviews/execution_persistence_kernel_2026_05_21/code_round_01_claude_review.md`
- `docs/AIpostdoc/reviews/execution_persistence_kernel_2026_05_21/final_convergence_report.md`
- `docs/plans/ai_postdoc_execution_persistence_kernel_reset_memo_2026-05-21.md`

## Plan Review

Plan round 1: `BLOCK`.

Reason: the plan used ambiguous `budget_exhausted` wording where existing
governance uses `budget_exhausted_frontier_open`.

Response: adopted `budget_exhausted_frontier_open` and
`budget_exhausted_frontier_closed`; plain `budget_exhausted` is rejected.

Plan round 2: `ACCEPT`.

Residual risk: implementation must not reintroduce plain `budget_exhausted`.

## Code Review

Code round 1: `ACCEPT`.

Claude accepted the implementation and expected the focused tests plus Decision
Kernel tests to pass.

## Commands Run

Decision Kernel validation:

```bash
python -c "import json, sys; from pathlib import Path; sys.path.insert(0, 'src'); from dynaremcp.decision_kernel import validate_ai_postdoc_decision_plan_file; p=Path('docs/AIpostdoc/decision_kernel/validation_records/execution_persistence_kernel_plan_2026-05-21.json'); print(json.dumps(validate_ai_postdoc_decision_plan_file(p), indent=2, sort_keys=True))"
```

Result: `status: accepted`.

Tests:

```bash
python -m pytest -q tests/test_execution_persistence.py
```

Result: `8 passed`.

```bash
python -m pytest -q tests/test_decision_kernel.py
```

Result: `12 passed`.

## Replay Fixture Results

Blocked:

- `invalid_stop_22_of_200_rows.json`
- `failed_gate_known_repair_continue.json`
- `large_workload_not_blocker.json`
- `review_unavailable_safe_work_remains.json`

Accepted:

- `valid_budget_exhausted_frontier_open_stop.json`
- `valid_permission_blocker_stop.json`
- `valid_explicit_user_pause_stop.json`

Additional test:

- plain `budget_exhausted` with open frontier is blocked as ambiguous.

## What Is Now Enforced

For serious AI-PostDoc execution states:

- safe executable frontier plus remaining budget requires continuing;
- failed gate with known safe repair plus budget remaining requires continuing;
- large workload, tediousness, uncertainty, and honest failure labels are not
  true blockers;
- review/API unavailable does not stop execution when independent safe work
  remains;
- open-frontier budget exhaustion must use
  `budget_exhausted_frontier_open`;
- explicit user pause can stop even when frontier and budget remain;
- permission blockers can stop only when no unrelated safe local work remains.

## What Is Not Claimed

No claim is made of:

- BGS scientific correctness;
- corrected BGS model;
- implementation readiness for the AI-PostDoc application;
- production readiness;
- thesis progress;
- monograph progress;
- resuming or completing the industrial-design monograph.

## Next Recommended Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Goal: run the next overnight Phase 1 corpus-disposition execution for the
AI-PostDoc industrial-design thesis-level monograph, using both the Decision
Kernel and the new Execution Persistence Kernel.

Read first:
- AGENTS.md
- docs/plans/ai_postdoc_execution_persistence_kernel_reset_memo_2026-05-21.md
- src/dynaremcp/execution_persistence.py
- tests/test_execution_persistence.py
- docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_21/corpus_disposition_ledger.md
- docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_21/final_convergence_report.md

Do not write the monograph yet. Do not implement Phase 2 validators yet. Do not
claim thesis progress.

Create an execution persistence state for the overnight run with:
- frontier: expand corpus_disposition_ledger.md from 22 inspected rows to at
  least 200 individually inspected relevant artifacts;
- budget: overnight, artifact-count or wall-time budget, checkpoint interval;
- stop rule: final answer is forbidden while safe frontier and budget remain.

Execute Phase 1 in batches. After each batch, update the ledger and checkpoint
the frontier. Before any stop/final answer, validate the persistence state with
src/dynaremcp/execution_persistence.py. Stop only on Phase 1 acceptance,
explicit user pause, valid permission/safety/objective blocker, review
unavailable with no independent safe work, or
budget_exhausted_frontier_open/closed. Review the completed ledger with Claude
under thesis_level_ai_postdoc_industrial_design_phase1_corpus_disposition_review.
Write reset memo, commit only task files, and push.
```
