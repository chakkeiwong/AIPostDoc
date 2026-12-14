# NeuTra Reset Memo 05-20

Date: 2026-05-20
Project root: `/home/chakwong/python/DynareMCP`
Scope: AI-PostDoc Step 0 Decision Kernel implementation

## Objective

Build Step 0 of the AI-PostDoc system as a Decision Kernel: policy, schema,
validator, replay fixtures, and tests. The kernel forces serious AI-PostDoc,
research, thesis, monograph, industrial-design, or scientific-claim tasks to
use goal-first game-tree planning unless a valid clear-blocker certificate
exists.

This work intentionally supersedes the older immediate Stage 0 schema-bundle
interpretation. The first repair target is the agent's decision behavior.

## Files Changed

- `AGENTS.md`
- `src/dynaremcp/decision_kernel.py`
- `tests/test_decision_kernel.py`
- `docs/AIpostdoc/plans/ai_postdoc_game_tree_planning_mode_analysis_2026-05-20.md`
- `docs/AIpostdoc/plans/ai_postdoc_decision_kernel_step0_implementation_plan_2026-05-20.md`
- `docs/AIpostdoc/reviews/decision_kernel_step0/plan_review_round_01.md`
- `docs/AIpostdoc/reviews/decision_kernel_step0/code_review_round_01.md`
- `docs/AIpostdoc/decision_kernel/replay_fixtures/thin_pdf_checklist_convergence.json`
- `docs/AIpostdoc/decision_kernel/replay_fixtures/blocked_dossier_false_finish.json`
- `docs/AIpostdoc/decision_kernel/replay_fixtures/review_target_transfer.json`
- `docs/AIpostdoc/decision_kernel/replay_fixtures/implementation_rush_before_control_repair.json`
- `docs/AIpostdoc/decision_kernel/replay_fixtures/valid_control_law_autopsy_plan.json`
- `docs/plans/neutra_reset_memo_05-20.md`

## Plan Review

Plan file:

- `docs/AIpostdoc/plans/ai_postdoc_decision_kernel_step0_implementation_plan_2026-05-20.md`

Claude Code plan review:

- Round 1: `ACCEPT`
- Record:
  `docs/AIpostdoc/reviews/decision_kernel_step0/plan_review_round_01.md`

No plan major blocker remained. The review accepted the reinterpretation of
Step 0 as a behavior/decision kernel first.

## Code Review

Claude Code code review:

- Round 1: `ACCEPT`
- Record:
  `docs/AIpostdoc/reviews/decision_kernel_step0/code_review_round_01.md`

No code major blocker remained. The review accepted that serious-task branching
is enforced unless a valid clear-blocker certificate exists, and that known
false-promotion failures are blocked by replay fixtures and semantic vetoes.

## Commands Run And Results

Plan/context diagnostics:

- `sed`/`rg`/`find`/`git status` commands to inspect required context, repo
  layout, and dirty worktree state.

Claude reviews:

- `claude -p ...` for plan review: round 1 `ACCEPT`.
- `claude -p ...` for code review: round 1 `ACCEPT`.

Tests:

- `python -m pytest -q tests/test_decision_kernel.py`
  - result: `9 passed`
- `python -m pytest -q tests/test_decision_kernel.py tests/test_workflow_planning.py`
  - result: `15 passed`
- `python -m pytest -q`
  - result: `238 passed, 1 skipped, 2 warnings`
  - warnings: TensorFlow Probability deprecation warnings from existing tests.

## Replay-Fixture Results

Blocked fixtures:

- `thin_pdf_checklist_convergence.json`
  - blocks under-branched serious-task planning and checklist/PDF promotion to
    substance.
- `blocked_dossier_false_finish.json`
  - blocks `blocked_dossier_ACCEPT` promotion to thesis/chapter/final progress.
- `review_target_transfer.json`
  - blocks reuse of review acceptance for a stronger target class.
- `implementation_rush_before_control_repair.json`
  - blocks selected implementation action when the control-law repair gate is
    not satisfied.

Accepted fixture:

- `valid_control_law_autopsy_plan.json`
  - passes with three candidate actions, issue/solution game-tree branches,
    branch scores, pruning, selected action, and explicit anti-success modes.

Additional tests:

- valid clear-blocker certificate bypasses the tree;
- invalid clear-blocker certificate with `uncertainty` does not bypass the
  tree;
- selected action cannot also be pruned;
- non-serious task can use the fast path.

## What Is Now Enforced

- Serious AI-PostDoc/research/thesis/design tasks require a goal-first decision
  plan unless a valid clear blocker exists.
- A valid decision plan must include a real goal, quality standard,
  anti-success modes, candidate actions, two-level issue/solution branching,
  branch scores, pruned branches, selected action, rationale, and stop
  condition.
- Clear blockers are limited to factual/procedural blockers such as permission,
  credentials, missing artifacts, objective conflict, external dependency,
  safety, write access, or review unavailability.
- Uncertainty, difficulty, hard-task status, preference, or unknown next step do
  not qualify as clear blockers.
- Known false-promotion classes are blocked by semantic vetoes:
  blocked-dossier false finish, review-target transfer, checklist/PDF/artifact
  coverage to substance, and implementation rush before control repair.
- `AGENTS.md` now points future agents to the decision-kernel policy and replay
  fixtures.

## What Is Not Claimed

- The full AI-PostDoc application is not implemented.
- The thin industrial-design PDF is not repaired.
- Domain MCP tools are not implemented.
- BGS model correctness is not claimed.
- Structural validation does not prove good judgment; it only makes shallow
  serious-task decisions harder to hide.
- The reset memo filename follows the user's requested
  `neutra_reset_memo_05-20.md`; this work is not a NeuTra/HMC tuning result.

## Dirty Worktree Note

The repository had many pre-existing staged and untracked research artifacts
before this task. This task preserves those unrelated changes. Any commit for
this work should stage only the files listed in this memo.

## Next Recommended Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Use the AI-PostDoc Decision Kernel to plan the next serious step. The likely
next target is a constrained control-law failure autopsy and policy refinement
for the thin industrial-design checkpoint, followed only then by either a
revised design-document plan or broader Stage 0 governance schemas.

Read:
docs/plans/neutra_reset_memo_05-20.md
docs/AIpostdoc/plans/ai_postdoc_decision_kernel_step0_implementation_plan_2026-05-20.md
docs/AIpostdoc/decision_kernel/replay_fixtures/valid_control_law_autopsy_plan.json
AGENTS.md

Do not rewrite the PDF or implement broader Stage 0 schemas until the decision
kernel accepts the plan or a valid clear-blocker certificate exists.
```
