# Tool-field citation follow-up

**Completed on 16 December 2026.** All fourteen answers finished normally.
No task moved to a pass. The explicit request for field citations introduced
new errors in edition selection and passage routing. Close this prompt
experiment and preserve the saved outputs for diagnosis.

## Research question

Does requiring a model to cite the exact tool-result field used for each
tool-supported claim improve source-based decisions when the tool output is
already presented in the common evidence envelope?

The first envelope condition completed all fourteen tasks, with one pass,
twelve partial answers, and one failure. It corrected the recommended next
operation on `DM02-B`, while the raw-output condition had three passes, ten
partials, and one failure. None of the fourteen answers cited a tool-field
JSON Pointer. The candidate also increased prompt tokens by 7,654 across the
fourteen tasks and took 1,244.781 seconds compared with 1,007.431 seconds for
raw tool JSON. The first result is descriptive because it has one completion
per task and one reviewer.

## Evidence contract

| Item | Contract |
| --- | --- |
| Question | Whether explicit field citations help the model use existing tool results accurately |
| Direct comparator | First evidence-envelope run with the original task instructions |
| Context controls | Saved model-only and raw-tool answers from the same bank and model |
| Candidate | Same evidence envelope, model, tool data, source passages, decoding, and output schema with one added citation instruction |
| Primary criterion | Existing source-based pass, partial, and fail rubric, scored task by task |
| Mechanism diagnostic | Whether every material tool-supported answer cites a JSON Pointer present in that task's `field_index` |
| Hard vetoes | New wrong decisions, invalid pointers, unsupported certainty, omitted source lines, invalid JSON, length stop, or changed tool evidence |
| Explanatory diagnostics | Prompt and completion tokens, elapsed time, source citations, tool pointers, and per-task score changes |
| Run cap | One hour, set at launch, within the user's approved two-hour maximum |
| Non-claims | No general ranking, held-out performance, statistical superiority, correctness of the tools, or AI-PostDoc capability claim |

## Research intent ledger

| Element | Current statement |
| --- | --- |
| Mechanism | The model must cite both the source passage and the exact JSON Pointer for each tool-supported material claim |
| Expected failure | The model may cite unrelated pointers, repeat unsupported conclusions, or shift attention away from source lines |
| Promotion criterion | No default promotion. One corrected task without a new hard failure may justify a new-bank development test |
| Promotion veto | A new source contradiction, wrong decision, or tool-field citation that does not support the associated claim |
| Continuation veto | Input, model, tool-result, or source mismatch; invalid output schema; or expiration of the one-hour run cap |
| Repair trigger | A deterministic prompt, pointer-list, or hash mismatch found before generation |
| Explanatory diagnostics | Pointer validity, source-line coverage, task score changes, response length, and runtime |
| Must not be concluded | Requiring citations in this visible bank cannot establish general reasoning improvement |

## Skeptical preflight

This phase changes only the task instruction. It keeps the structured envelope
from the first run and the exact bank-05 tool records used by the original 7B
comparison. The first envelope remains the direct comparator. The saved
model-only and raw-tool conditions provide context. The answer key remains
outside the model input.

The prior experiment is a weak baseline for a general tool-use claim because
the task bank is visible, covers only four repositories, and receives one
reviewer. Its prompt and tool records are still the appropriate development
control for this specific change. A positive result can only nominate a later
test with a new task bank.

The intervention may cause verbosity or pointer copying without better
decisions. Therefore pointer validity is a mechanism diagnostic, not the
primary success criterion. The exact source-based answer rubric remains
primary. One generation per task is descriptive. No default is being changed.

The largest measured candidate prompt was 2,983 tokens before this instruction.
The added text is short and the runner's 4096-token context check includes a
512-token answer budget and 128-token reserve. Run a fresh preflight before
generation. The model remains on six CPU threads with accelerators hidden.
The one-hour deadline is a convenience cap based on the previous 20.7-minute
fourteen-answer run. The campaign cutoff remains 17 December at 01:20
Asia/Shanghai.

The skeptical audit finds no flaw in the comparator, use of diagnostic
metrics, or resource fairness for this prompt-level development question.
The direct comparator is the completed envelope run using the same model,
task evidence, and field index.
The source-based rubric remains primary, and pointer presence remains a
mechanism diagnostic. The visible bank, single completion, one reviewer, and
possible verbosity effects limit interpretation to task-level observations.
The preflight must also verify the parent input hash, unchanged source IDs and
line ranges, unchanged non-prompt task fields, exact model and shard hashes,
tool request and output hashes, and the context budget.

## Completed preflight record

At 15:22 Asia/Shanghai on 16 December 2026, the prompt preparer created
`runs/aipostdoc_claim_linked_tool_evidence_2026-12-16/pointer-01/bank-07/`.
Its parent input hash is
`a21839544e43902d880e690409282f2d93ad11a88fbf77a3f175da9a3b152b93`, matching
the pinned bank-05 manifest. It changed only the fourteen tool-assigned prompt
instructions. The two model-only tasks remain unchanged, and the answer key
was not copied into the run directory. The resulting input hash is
`a3202dc4322f9a24017c885d73ffe5b75f1aebbe93992cde75e1e7508f320d66`.

The model preflight passed all fourteen selected tasks. The largest prompt is
3,020 tokens. With a 512-token answer limit and 128-token margin, this uses
3,660 of the 4,096-token context. The merged model and both source shards
matched the hashes recorded in the preceding run. The runner also checked the
fourteen task IDs, tool requests, tool output hashes, and source commits.
The context warning says the configured context is below the model's training
context. It does not affect the fixed 4,096-token comparison.

The runner checks its absolute deadline between completions. To make the
one-hour cap cover an in-progress generation as well, wrap the inference
command in `timeout` with a one-hour limit and a five-second interrupt grace.
If the cap interrupts inference, preserve the partial output and mark the run
incomplete. Do not extend the deadline to finish remaining tasks.

## Execution

Prepare a fresh bank-07 input file by adding the tool-pointer instruction to
the fourteen tool-assigned prompts. Keep the two model-only prompts unchanged.
The preparation script must verify all original source IDs, source lines,
task IDs, and the parent input hash. It writes no answer-key data.

Reuse the exact `envelope-01/structured-tool-outputs.jsonl` file prepared
from bank-05 with `tests/project_benchmark/structure_tool_outputs.py`. Run
`tests/project_benchmark/run_model.py` in the cached local environment with
the pinned 7B model and both verified source shards. Use the same fourteen task
IDs, 4096-token context, 512-token output limit, six CPU threads, greedy
decoding, and seed zero. Set `CUDA_VISIBLE_DEVICES=-1` before Python starts.
Set the runner's `--until` deadline to one hour after generation starts and
apply the same wall-clock limit with `timeout`, allowing five seconds for
interruption cleanup. The model runner records the exact command, prompt
tokens, model hashes, completion status, output hash, and elapsed time.

Score all fourteen answers against the existing answer key and source excerpts.
Compare the candidate with both the first envelope and the raw-tool condition.
If the instruction produces no concrete task correction, close this prompt and
envelope branch. Any future method must begin from the errors documented in
the result note and use a new development design.

## Review amendment after launch

The original program excluded case IDs from solver input. Review found
`task_id` in the envelope and fixture paths ending in case IDs in the raw
ResearchAssistant results. These are opaque labels, with no key or evaluator
feedback attached. Both envelope conditions use the same labels. Retain the
observations for error diagnosis only. The raw versus envelope comparison
also changes label exposure. No clean comparison or adoption decision can
follow from those differences.

For the offline review, reconstruct each saved prompt and verify its digest,
the exact tool payload and the single instruction change before interpreting
answers. Use the pinned `jsonpointer` package in the cached Inspect environment
to distinguish an indexed path, a resolvable unlisted path and a missing
field. Count references in `evidence_refs` separately from strings in the
other fields. Check claims and next actions by reading the cited values and
numbered source excerpts. A path can exist and still contradict the claim.
Stop dependent scoring on any changed input, invalid record or missing case.
Keep the original rubric and record earlier review errors explicitly.

Repair case-ID handling at the final prompt boundary for future runs. Reject
duplicate tool records and verify the parent task definitions and source
blocks before preparing a variant. Use focused negative controls and a fresh
offline replay under the same ignored run root. A repair passes only if it
removes case IDs from rendered prompts, preserves the underlying evidence
and reproduces the historical input bytes before rendering. Keep original
files intact. No further generation, package changes or tool calls are
needed. This audit addresses a harness defect and cannot show how the model
would answer on corrected prompts.
