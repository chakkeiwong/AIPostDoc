# AI-PostDoc Design-Document Writing Behavior Repair Reset Memo

Date: 2026-05-21
Project root: `/home/chakwong/python/DynareMCP`

## Objective

Create a planning-only master program to repair AI-PostDoc design-document
writing behavior so future design documents become serious
academic/professional artifacts rather than thin outline-level PDFs.

This task did not rewrite the industrial-design PDF, did not implement broader
Stage 0 schemas, and did not run new BGS research.

## Files Changed

- `docs/AIpostdoc/decision_kernel/validation_records/design_document_writing_behavior_repair_plan_2026-05-21.json`
- `docs/AIpostdoc/plans/ai_postdoc_design_document_writing_behavior_repair_master_program_2026-05-21.md`
- `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_2026_05_21/round_01_claude_review.md`
- `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_2026_05_21/round_01_codex_response.md`
- `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_2026_05_21/round_02_claude_review.md`
- `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_2026_05_21/round_02_codex_response.md`
- `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_2026_05_21/final_convergence_report.md`
- `docs/plans/ai_postdoc_design_document_writing_behavior_repair_reset_memo_2026-05-21.md`

## Decision Kernel Result

The planning object was validated under the current Decision Kernel.

Selected action:

```text
Create a writing-behavior repair master program before any PDF rewrite or
broader Stage 0 implementation.
```

Pruned actions:

- immediate industrial-design PDF rewrite;
- broader Stage 0 governance schema implementation.

Final validation result:

```text
status: accepted
candidate_action_count: 3
selected_action_id: A1
pruned_branch_count: 2
clear_blocker_valid: false
```

## Plan-Review Rounds

| Round | Claude verdict | Major blocker? | Codex response |
| --- | --- | --- | --- |
| 1 | `ACCEPT` | No | Recorded review; repaired the planning object after local validation exposed stricter objective-output-contract requirements. |
| 2 | `ACCEPT` | No | Applied optional parity/review-prompt improvements and stopped the loop. |

## Commands Run And Results

```bash
python -c "import json, sys; from pathlib import Path; sys.path.insert(0, 'src'); from dynaremcp.decision_kernel import validate_ai_postdoc_decision_plan_file; p=Path('docs/AIpostdoc/decision_kernel/validation_records/design_document_writing_behavior_repair_plan_2026-05-21.json'); print(json.dumps(validate_ai_postdoc_decision_plan_file(p), indent=2, sort_keys=True))"
```

Result: `status: accepted`, no errors.

```bash
python -m pytest -q tests/test_decision_kernel.py
```

Result: `12 passed in 0.01s`.

Claude Code reviews were run with trusted/elevated permissions under the
project cross-agent policy.

## What Is Now Enforced By The Plan

- Serious design-document repair must begin with a valid Decision Kernel plan.
- The rewrite path is blocked until document-substance gates and replay
  fixtures exist and pass.
- Broader Stage 0 implementation is blocked until this writing-behavior repair
  plan is accepted.
- Future design chapters must include objective tie, case evidence, failure
  anatomy, design mechanism, worked scenario, tradeoff analysis, enforcement
  hook, claim boundary, and reader-facing synthesis.
- Review acceptance is target-specific and cannot transfer to PDF rewrite,
  implementation, production readiness, BGS scientific correctness, or thesis
  progress.

## What Is Not Claimed

- The existing industrial-design PDF is not repaired.
- No new design document is accepted.
- No broader Stage 0 schema or validator is implemented.
- No chapter-level prose-substance validator exists yet.
- No new BGS scientific claim is made.
- The current Decision Kernel validation is plan-level only.

## Next Recommended Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Goal: implement the AI-PostDoc document-substance gate and replay fixtures
specified by docs/AIpostdoc/plans/ai_postdoc_design_document_writing_behavior_repair_master_program_2026-05-21.md.

Do not rewrite the industrial-design PDF. Do not implement unrelated Stage 0
schemas. Do not run new BGS research.

First use the Decision Kernel to create or validate a plan for this
implementation task. The selected action must satisfy an objective-output
contract for document-substance gate implementation. Then implement only the
minimal schema/model, fixtures, validator behavior, and tests needed to block
thin chapter slices, case-label substitution, verbosity-as-substance, review
target transfer, and rewrite-before-gates, while accepting one substantive
positive chapter-slice fixture. Review with Claude Code under trusted
permissions, loop until ACCEPT or max 5 rounds, run tests, write a reset memo,
commit scoped files, and push.
```
