# Exact Trial Specificity Self-Review

Date: 2026-06-08
Reviewer: Codex local self-review

## Artifact Under Review

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.pdf
```

PDF-derived text:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.txt
```

## Patch Question

```text
Does the proposal now specify exactly what real problem to trial, rather than asking the meeting to
choose a vague artifact class?
```

## Build Evidence

Build command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_revised_meeting_proposal.tex
```

Run directory:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/
```

Result:

```text
PASS_BUILD
PDF pages: 11
PDF-derived word count: 4166
No Overfull or LaTeX Warning lines in final log scan.
```

## Specificity Checks

| check | verdict | evidence |
| --- | --- | --- |
| Names recommended first trial | PASS | `Recommended Trial A` is the BGS bank-block runtime-readiness evidence memo. |
| Names artifact under review | PASS | `bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md`, in the Snapshot 08 BGS extension derivation package. |
| Names supporting artifact | PASS | `bgs_bank_scaling_and_runtime_readiness_bundle.md`, in the same package. |
| Names reader decision | PASS | Restart at historical predecessor / closest executable baseline selection, or wrongly proceed to pydsge runtime work. |
| Names wrong next action to block | PASS | pydsge install/runtime ladder, OBC validation, likelihood, posterior, counterfactual, thesis-progress, BGS-correctness, product-capability claims. |
| Names correct next action | PASS | Historical predecessor forensics and closest executable baseline selection before runtime/debugging. |
| Gives pass/fail contract | PASS | Weak artifact, expected block, same-artifact repair, human output, machine output, pass criterion, fail criterion. |
| Keeps follow-up ladder bounded | PASS | Trial B and Trial C are named as later artifact-type switches, not substitutes for Trial A. |
| Removes vague chooser language | PASS | Targeted search found no remaining `Choose one real research artifact`, `Candidate artifacts for the meeting`, or `Which real artifact should become` language. |

## Overclaim Checks

| check | verdict |
| --- | --- |
| Does not claim BGS correctness | PASS |
| Does not claim pydsge runtime validation | PASS |
| Does not claim OBC/likelihood/posterior/counterfactual validation | PASS |
| Does not claim thesis progress | PASS |
| Does not claim product capability or implementation readiness | PASS |
| Does not claim panel/funding readiness | PASS |

## Remaining Limitation

This patch specifies the first trial. It does not execute Trial A. The real trial still needs its own
Decision Kernel or execution plan, generated `record.md`, `restart.json`, validator result, repaired
memo, and review.

## Verdict

```text
PASS_EXACT_TRIAL_PROBLEM_SPECIFIED_FOR_MEETING_PROPOSAL
```
