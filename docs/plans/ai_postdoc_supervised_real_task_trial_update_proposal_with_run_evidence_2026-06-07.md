# AI-Postdoc Supervised Small Real-Task Trial: Update Proposal With Run Evidence

Date:

```text
2026-06-07
```

Status:

```text
ready_for_decision_kernel_validation_before_execution
```

## Real Task

Update the current reader-facing AI-Postdoc Workbench proposal so it reflects the actual monitored
execution evidence now available:

```text
one-fixture monitored run passed
three-fixture monitored suite passed
next frontier is supervised small real-task trial
```

This is a real task because the output is the artifact a skeptical PI, builder, or funder would read.
It is not another synthetic controller fixture.

## Artifact Under Repair

```text
docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/rendered_artifact/ai_postdoc_workbench_full_proposal.tex
```

Current defect:

```text
The proposal says only one first-slice test has run and asks for one adjacent test case. That was
true earlier, but it is stale after the bigger monitored three-fixture execution.
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the Workbench machinery improve a real reader-facing artifact by incorporating current run evidence without overclaiming? |
| baseline/comparator | Current proposal before this repair: it is persuasive but stale, because it does not mention the three-fixture monitored execution. |
| primary criterion | The rendered proposal states the current evidence accurately, distinguishes one-fixture and three-fixture results, updates the next build to a supervised small real-task trial, and preserves non-claims. |
| veto diagnostics | proposal still says only one test has run; proposal implies product capability/readiness; next build still asks for synthetic adjacent fixture only; LaTeX does not compile; extracted text hides the new evidence; common-sense review says the reader cannot tell what changed. |
| explanatory diagnostics | page count, rendered text clarity, exact evidence references, risk wording, next-frontier clarity. |
| not concluded | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, monograph completion, or unsupervised AI-Postdoc autonomy. |
| preserved artifact | `docs/AIpostdoc/reviews/supervised_real_task_trial_update_proposal_with_run_evidence_2026_06_07/close_record.md` |

## Skeptical Plan Audit

| risk | result |
| --- | --- |
| wrong baseline | PASS: baseline is the stale rendered proposal, not product capability. |
| proxy metrics | PASS: PDF/page count is explanatory only; reader-facing correctness is primary. |
| missing stop condition | PASS: stop after TeX repair, render, text extraction, common-sense review, and close. |
| unfair comparison | PASS: the proposal is judged as a reader-facing update, not as proof that AI-Postdoc works. |
| hidden assumptions | PASS: current run evidence comes from close records and suite records already generated. |
| stale context | PASS: task exists precisely because the proposal is stale relative to current evidence. |
| environment mismatch | PASS: local LaTeX and `pdftotext`; no external reviewer required. |
| artifact mismatch | PASS: the edited PDF/text is the progress artifact; sidecars only preserve evidence. |

Pre-run verdict:

```text
PASS_TO_SUPERVISED_REAL_TASK_TRIAL_AFTER_DECISION_KERNEL_VALIDATION
```

## Execution Steps

1. Validate the Decision Kernel plan.
2. Create run directory under `docs/AIpostdoc/reviews/supervised_real_task_trial_update_proposal_with_run_evidence_2026_06_07/`.
3. Patch the proposal TeX in place, focused on Section 5 evidence and Section 6 next build.
4. Compile the proposal PDF with `latexmk`.
5. Extract rendered text with `pdftotext`.
6. Run focused tests for the Workbench slice to ensure the cited evidence path still passes.
7. Run a common-sense review of the rendered text.
8. Write close record with verdict, exact reader-facing delta, and non-claims.

## Stop Condition

Stop after the repaired rendered proposal and close record. Do not continue to broad autonomous
operation, implementation spec scaling, approval probability, product/proposal acceptance, product
capability, readiness claims, thesis progress, BGS correctness, Snapshot authorization, or monograph
completion.

## Allowed Verdicts

Allowed PASS:

```text
PASS_SUPERVISED_REAL_TASK_TRIAL_PROPOSAL_EVIDENCE_UPDATE
```

Allowed BLOCK examples:

```text
BLOCK_SUPERVISED_REAL_TASK_TRIAL_PROPOSAL_EVIDENCE_UPDATE
blocked_render_failed
blocked_proposal_still_stale_after_patch
blocked_reader_cannot_tell_what_changed
blocked_current_evidence_overclaimed
```

## Next Frontier If PASS

```text
create_decision_kernel_for_supervised_small_real_task_trial_on_one_research_artifact
```

That next run would use the Workbench on a real research artifact, not merely the proposal.
