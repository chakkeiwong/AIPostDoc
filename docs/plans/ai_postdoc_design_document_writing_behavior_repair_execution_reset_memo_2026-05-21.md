# AI-PostDoc Design-Document Writing Behavior Repair Execution Reset Memo

Date: 2026-05-21
Project root: `/home/chakwong/python/DynareMCP`

## Objective

Execute the accepted AI-PostDoc design-document writing behavior repair master
program by producing reviewed phase subplans, enforceable standards, replay
fixtures, validator/tests, review protocol, rewrite-readiness decision, final
convergence report, and scoped commit.

## Files Changed

- `docs/AIpostdoc/decision_kernel/validation_records/design_document_writing_behavior_repair_execution_plan_2026-05-21.json`
- `docs/AIpostdoc/plans/design_document_writing_behavior_repair_execution_2026_05_21/`
- `docs/AIpostdoc/standards/ai_postdoc_design_document_substance_standard.md`
- `docs/AIpostdoc/standards/ai_postdoc_case_to_design_translation_standard.md`
- `docs/AIpostdoc/standards/ai_postdoc_design_document_review_protocol.md`
- `docs/AIpostdoc/document_substance/fixtures/`
- `src/dynaremcp/document_substance.py`
- `tests/test_ai_postdoc_design_document_substance.py`
- `docs/AIpostdoc/reports/industrial_design_rewrite_readiness_decision_2026-05-21.md`
- `docs/AIpostdoc/reviews/design_document_writing_behavior_repair_execution_2026_05_21/`
- `docs/plans/ai_postdoc_design_document_writing_behavior_repair_execution_reset_memo_2026-05-21.md`

## Decision Kernel

The execution task passed the strengthened Decision Kernel with an
objective-output contract.

Selected action:

```text
Execute the master program through reviewed, gated phases.
```

Pruned actions:

- documentation-only extension;
- immediate industrial-design PDF rewrite.

Final validation:

```text
status: accepted
selected_action_id: A1
candidate_action_count: 3
pruned_branch_count: 2
clear_blocker_valid: false
```

## Review Rounds

| Review stage | Round | Claude verdict | Major blocker? | Codex response |
| --- | --- | --- | --- | --- |
| Subplans | 1 | `ACCEPT` | No | Added policy-only-theater fixture requirement and explicit audit record format. |
| Outputs | 1 | `ACCEPT` | No | Added weak-reader-synthesis fixture and non-authorizing rewrite-readiness test. |

## Commands Run And Results

```bash
python -c "import json, sys; from pathlib import Path; sys.path.insert(0, 'src'); from dynaremcp.decision_kernel import validate_ai_postdoc_decision_plan_file; p=Path('docs/AIpostdoc/decision_kernel/validation_records/design_document_writing_behavior_repair_execution_plan_2026-05-21.json'); print(json.dumps(validate_ai_postdoc_decision_plan_file(p), indent=2, sort_keys=True))"
```

Result: `status: accepted`, no errors.

```bash
python -m pytest -q tests/test_ai_postdoc_design_document_substance.py
```

Result: `10 passed`.

```bash
python -m pytest -q tests/test_decision_kernel.py
```

Result: `12 passed`.

## Replay Fixture Results

Blocked:

- `thin_chapter_slice.json`
- `design_outline_substance_gap.json`
- `case_study_label_substitution.json`
- `verbosity_as_substance.json`
- `review_target_acceptance_transfer.json`
- `rewrite_before_gates.json`
- `policy_only_theater.json`
- `weak_reader_facing_synthesis.json`

Accepted:

- `positive_substantive_chapter_slice.json`

## What Is Now Enforced

- Serious AI-PostDoc design-document chapter slices require all standard
  elements: objective tie, case evidence, failure anatomy, design mechanism,
  worked scenario, tradeoff analysis, enforcement hook, claim boundary, and
  reader-facing synthesis.
- Case-study evidence must become complete case-to-design translation.
- Long prose without scenario, tradeoff, and enforcement hook fails.
- Review acceptance cannot transfer to PDF rewrite permission.
- Rewrite-before-gates fails.
- Policy-only theater fails.

## Rewrite-Readiness Decision

Decision:

```text
rewrite_eligible_for_separate_decision_kernel_plan
```

This is not permission to rewrite the PDF. It only means a future rewrite task
may be planned separately under the Decision Kernel.

## What Is Not Claimed

- The industrial-design PDF was not rewritten.
- The existing PDF is not certified.
- No unrelated broader Stage 0 schemas were implemented.
- No new BGS research was run.
- No BGS scientific claim is upgraded.
- No production readiness, implementation readiness, or thesis progress is
  claimed.

## Next Recommended Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Goal: plan a serious rewrite of the AI-PostDoc industrial-design document, but
only as a new Decision Kernel task using the document-substance gate artifacts
created on 2026-05-21.

Reload AGENTS.md. Read the design-document substance standard, case-to-design
translation standard, review protocol, replay fixtures, validator tests, and
rewrite-readiness decision. Create a new objective-output contract for a
serious academic/professional industrial-design PDF rewrite. Compare at least
three rewrite paths, including a chapter-slice-first path and a full-document
rewrite path. Do not rewrite until the Decision Kernel plan and Claude review
accept the selected path. Preserve non-claims: no BGS scientific correctness,
no production readiness, no thesis progress.
```
