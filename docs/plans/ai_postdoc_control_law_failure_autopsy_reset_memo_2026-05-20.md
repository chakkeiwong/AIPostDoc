# AI-PostDoc Control-Law Failure Autopsy Reset Memo

Date: 2026-05-20
Project root: `/home/chakwong/python/DynareMCP`
Scope: constrained Step 0 control-law failure autopsy for the thin
industrial-design checkpoint

## Objective

Execute the next AI-PostDoc Step 0 action: use the Decision Kernel, write a
control-law autopsy for the thin industrial-design checkpoint, review it with
Claude Code, apply only scoped replay/policy updates found by the autopsy, run
the relevant tests, and preserve the result for the next agent.

This work does not rewrite the industrial-design PDF, does not implement the
broader Stage 0 schema bundle, and does not run new BGS research.

## Files Changed

- `docs/AIpostdoc/decision_kernel/validation_records/control_law_autopsy_2026-05-20.json`
- `docs/AIpostdoc/plans/ai_postdoc_control_law_failure_autopsy_2026-05-20.md`
- `docs/AIpostdoc/reviews/control_law_failure_autopsy_2026_05_20/autopsy_review_round_01.md`
- `docs/AIpostdoc/decision_kernel/replay_fixtures/design_outline_substance_gap.json`
- `src/dynaremcp/decision_kernel.py`
- `tests/test_decision_kernel.py`
- `docs/plans/ai_postdoc_control_law_failure_autopsy_reset_memo_2026-05-20.md`

## Decision-Kernel Validation

Validated:

- `docs/AIpostdoc/decision_kernel/replay_fixtures/valid_control_law_autopsy_plan.json`

Command:

```bash
python -c "import json, sys; from pathlib import Path; sys.path.insert(0, 'src'); from dynaremcp.decision_kernel import validate_ai_postdoc_decision_plan_file; p=Path('docs/AIpostdoc/decision_kernel/replay_fixtures/valid_control_law_autopsy_plan.json'); print(json.dumps(validate_ai_postdoc_decision_plan_file(p), indent=2, sort_keys=True))"
```

Result:

- `accepted: true`
- `status: accepted`
- selected action: `A2`
- candidate actions: 3
- pruned branches: 2
- clear blocker: false

Interpretation: the constrained autopsy path was valid; there was no clear
blocker and no permission to jump directly to PDF rewrite or broad Stage 0
implementation.

## Autopsy Review

Review artifact:

- `docs/AIpostdoc/reviews/control_law_failure_autopsy_2026_05_20/autopsy_review_round_01.md`

Claude Code review:

- round 1 verdict: `ACCEPT`
- major blockers: none

Required changes from review:

- tighten language so the autopsy distinguishes current validator coverage from
  future document-substance gates;
- name `thin_pdf_checklist_convergence.json` directly in the matrix.

Both changes were applied.

## Replay-Fixture Results

Existing replay fixtures remain covered by `tests/test_decision_kernel.py`.

New replay fixture:

- `design_outline_substance_gap.json`

Purpose:

- block a serious design-document plan that allows paragraph-scale chapters,
  outline-level coverage, or section coverage to certify
  `industrial_grade_substance`.

Direct validation result:

- `status: blocked`
- error contains:
  `design outline substance gap: paragraph-scale chapters, outline-level coverage, or section coverage cannot certify industrial-grade design substance`

## What Is Now Enforced

- The autopsy records that the thin PDF failed the real goal even though process
  checks passed.
- The Decision Kernel now has a scoped semantic veto for
  `design_outline_substance_gap`.
- A serious design-document plan cannot claim industrial-grade professional or
  academic substance while its quality standard or stop condition allows
  paragraph-scale chapters, outline-level coverage, or section coverage, unless
  a separate `document_substance_gate_satisfied` is explicitly true.
- The next PDF rewrite is gated on a new Decision Kernel plan, document
  substance standard, replay fixture pass/fail evidence, and a stronger review
  target.
- Broader Stage 0 schema implementation is gated on this autopsy, passing tests,
  and a new implementation plan that maps each schema to named failures.

## Commands Run And Results

- Decision Kernel validation command above:
  - result: accepted autopsy plan.
- `claude -p ...` autopsy review:
  - result: round 1 `ACCEPT`.
- `python -m pytest -q tests/test_decision_kernel.py`
  - before replay update: `9 passed`
  - after replay update: `10 passed`
- direct validation of `design_outline_substance_gap.json`
  - result: `status: blocked`.

## What Is Not Claimed

- The industrial-design PDF is not repaired.
- The broader Stage 0 schema bundle is not implemented.
- The AI-PostDoc application is not implemented.
- BGS model correctness, Dynare readiness, TFP readiness, and thesis progress
  are not claimed.
- The Decision Kernel still does not prove good judgment; it blocks known
  false-success paths and now adds one document-substance veto.

## Dirty Worktree Note

The repository had extensive pre-existing staged and untracked BGS/case-study
work before this task. This task preserves those unrelated changes. Any commit
for this task should include only the files listed in this memo.

## Next Recommended Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Use the AI-PostDoc Decision Kernel to plan the next serious Step 0 action after
the control-law autopsy. The likely next action is either:
1. a document-substance rewrite plan for the industrial-design PDF, gated by
   `design_outline_substance_gap`; or
2. a broader Stage 0 schema implementation plan that maps each schema to named
   failures from the autopsy and BGS Trial 1.

Read first:
docs/plans/ai_postdoc_control_law_failure_autopsy_reset_memo_2026-05-20.md
docs/AIpostdoc/plans/ai_postdoc_control_law_failure_autopsy_2026-05-20.md
docs/AIpostdoc/decision_kernel/replay_fixtures/design_outline_substance_gap.json
docs/AIpostdoc/decision_kernel/replay_fixtures/valid_control_law_autopsy_plan.json
AGENTS.md

Do not rewrite the PDF or implement broader Stage 0 schemas until the Decision
Kernel accepts the specific plan or a valid clear-blocker certificate exists.
```
