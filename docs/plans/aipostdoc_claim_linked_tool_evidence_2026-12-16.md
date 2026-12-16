# Claim-linked tool evidence integration screen

**Completed on 16 December 2026.** The local Qwen2.5-7B run produced one
pass, twelve partial answers and one failure. No answer cited an indexed
tool field. The [citation follow-up](aipostdoc_tool_field_citation_followup_2026-12-16.md)
kept the same evidence to test an explicit citation instruction. Both runs
exposed case IDs in the appended JSON. See the review amendment in that plan.
The observations are useful for diagnosing errors only.

## Research question

Does a common evidence envelope help a local model connect tool findings to
their source passages, preserve each tool's scope and uncertainty, and choose
the warranted next check? The comparison uses the same fourteen tool-assigned
cases and the same source excerpts as the completed 7B run.

The baseline is the existing 7B `model_plus_tool` condition from
`runs/aipostdoc_real_project_benchmark_2026-12-16/7b-full-01/`. It appends each
tool's current JSON output to the task prompt. The candidate condition appends
a deterministic JSON envelope containing the same result fields, source
references, tool revision, request and output hashes, and a field index for
status, evidence, scope, uncertainty, and next-action fields. For DynareMCP,
the envelope also restores `support_level`, `evidence_sources`, and
`suggested_next_tools` from the saved full result. The current projection
omitted those fields from the model prompt.

The bank-05 records are used to keep the candidate matched to the completed
7B baseline. Bank-06 contains a repaired optional Dynare JSON collection that
was not supplied to the baseline, so it is excluded from this comparison.
The answer key remains outside model-visible files. The adapter makes no new
tool calls and does not add human-written conclusions.

## Evidence contract

| Item | Contract |
| --- | --- |
| Question | Whether the common evidence envelope changes source-supported decisions on these fourteen visible development cases |
| Direct baseline | Qwen2.5-7B-Instruct Q4_K_M with the original bank-05 prompt and appended tool JSON |
| Context baseline | Existing 7B model-only outputs on the same fourteen tasks |
| Candidate | Same model, prompt, task data, tool results, and settings with the tool block replaced by the evidence envelope |
| Primary criterion | The existing source-based pass, partial, and fail rubric applied task by task |
| Hard vetoes | Changed or missing task evidence, hash or source mismatch, invalid response schema, length stop, unsupported certainty, or lost tool limitation |
| Explanatory diagnostics | Prompt tokens, finish reason, elapsed time, tool-field references, source citations, and task-level score changes |
| Evidence limits | One generation per task, one reviewer, a visible development key, and no uncertainty analysis |
| Preserved result | New run directory with normalized tool records, prompts, model outputs, manifest, task score table, and result note |
| Non-claims | No general model or tool ranking, held-out performance, causal attribution to formatting alone, correctness of the underlying tools, or AI-PostDoc capability claim |

## Defaults and assumption audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Qwen2.5-7B-Instruct Q4_K_M | Completed 16 December matched run and verified model digest | Keeps the model fixed while changing the tool evidence block | A single model may respond unusually to this envelope | Reuse the exact model and compare every task with its saved baseline | Development comparator |
| Fourteen tool-assigned bank-05 cases | Existing source-pinned prompts and tool results | Tests the tools already assigned to real project tasks | The visible bank is small and selected | Verify exact task, prompt, request, result, and source hashes | Visible development fixture |
| One completion per task | Prior run protocol and bounded local budget | Sufficient to inspect case-level behavior | No estimate of generation variability | Keep all differences descriptive | Convenience choice |
| Six CPU threads, 4096-token context, 512-token output limit, seed zero | Completed 7B run manifest | Preserves the matched runtime and response budget | Added metadata may increase prompt size or generation variability | Preflight all fourteen prompts and retain token counts | Inherited baseline settings |
| Common envelope and field-role map | Hypothesis from inspected MathDevMCP, DynareMCP, ResearchAssistant, and AIPostDoc outputs | Makes existing source, status, scope, and next-action fields easier to locate | The map may frame a tool field incorrectly or encourage over-trust | Index JSON pointers without changing field values and review every role map | Unproven integration hypothesis |
| One-hour candidate-run cap | Convenience budget, about 3.6 times the prior 1007.431-second run on these fourteen tasks | Allows for prompt growth while staying within the user-approved two-hour maximum | A slow prompt could leave the run incomplete | Record each completion time and stop at the absolute deadline | Bounded run limit |
| One source reviewer | Existing same-key review arrangement | Supports a fast development screen | The reviewer may share the model's error | Read each answer against source lines and label counts descriptive | Development only |

## Research intent ledger

| Element | Current statement |
| --- | --- |
| Mechanism under test | A common envelope places task source references and tool provenance beside the complete tool result, then indexes relevant fields by role |
| Expected failure | The model may ignore the index, over-trust a tool status, or continue to confuse a diagnostic with a completed scientific result |
| Promotion criterion | No default promotion is planned. A concrete task-level correction without a newly introduced hard failure may nominate a later independent development test |
| Promotion veto | Any dropped or altered tool fact, unsupported claim of certainty, or new task-level hard failure attributable to the envelope |
| Continuation veto | Source, request, output, model, or prompt mismatch; invalid bank; corrupted normalized output; or exhausted one-hour candidate-run cap |
| Repair trigger | A deterministic schema or path error, a hash mismatch, or a prompt that exceeds the runner's context check |
| Explanatory diagnostics | Task-level score changes, generated field references, response length, runtime, and completion status |
| Must not be concluded | A single visible-bank comparison cannot establish that the envelope generally improves research performance |

## Skeptical preflight and assumption audit

The 7B model-plus-tool run is the direct comparator because it used the same
model, tool condition, and sixteen-task bank. The candidate uses the same
fourteen tool-assigned prompts and their exact bank-05 source and tool records.
The saved model-only answers provide context for the contribution of tool
outputs.
It does not use bank-06's repaired Dynare output, since that would change the
tool result as well as its presentation.

The candidate is a bundled intervention. It adds source and tool provenance,
indexes the existing fields, and restores three native Dynare fields that the
old prompt projection omitted. Any observed difference cannot identify the
effect of formatting separately from those added metadata fields. The content
will be checked against the saved source records before inference.

Decision correctness is the primary criterion. JSON validity and completion
are engineering checks. Runtime and token use are descriptive. One answer per
case permits only case-level observations. The tracked answer key is visible to
the reviewer but will not be copied into the model input or run directory.

The main implementation risk is an incomplete field map that silently drops a
tool result. The normalizer will retain the complete model-visible result,
record the additional Dynare fields separately, verify source references from
the original prompt, and hash each generated record. A prompt-size increase
could cause a context failure. Run the existing model preflight on all fourteen
inputs before generation. The baseline and candidate use the same local
llama.cpp environment, model digest, CPU-only setting, six threads, context,
output limit, seed, and decoding settings.

The candidate-run cap is one hour. This is a convenience budget set at about
3.6 times the observed 1007.431-second 7B tool-assisted run on the same
fourteen tasks, allowing time for the larger prompt envelope and runner
preflight. The user-approved two-hour maximum remains an upper bound. The
campaign cutoff is 17 December at 01:20 Asia/Shanghai. No GPU, package
installation, paid service, external upload, or new tool execution is part of
this screen.

## Normalized record

Each candidate tool block will contain:

- the task identifier and exact source IDs, line ranges, and paths already
  present in the original prompt;
- the tool name, source repository and revision, request hash, and original
  output hash;
- the complete parsed result already shown to the baseline model;
- the three omitted native Dynare fields for Dynare tasks, copied from that
  same saved response;
- JSON pointers that index, without reinterpreting, fields named as status,
  evidence, scope, limitation, uncertainty, or next action.

The field index is a navigation aid. It does not assert that a tool result is
mathematically, scientifically, or economically correct. The model receives
the same task prompt and source passages. Only the appended tool block changes.

## Execution and review

1. Generate the envelope from bank-05 tool records in a new ignored run
   directory. Verify all fourteen task IDs, request hashes, source commits,
   source anchors, and original output payloads.
2. Run the existing Qwen2.5-7B model preflight for all fourteen candidate
   prompts. Stop before inference if a source, hash, or context check fails.
3. Run one CPU-only `model_plus_tool` completion for each task using the same
   model digest, six threads, 4096-token context, 512-token output limit,
   greedy decoding, and seed zero as the baseline. Set the runner's absolute
   `--until` deadline to one hour after generation starts. Stop at the earlier
   of that deadline or the campaign cutoff.
4. Score every task against the existing answer key and pinned source excerpts.
   Report changed cases individually and separate hard failures from partial
   answers. Preserve the one-reviewer and visible-key limitations.
5. Record whether the envelope changes the next justified action or retains
   uncertainty on the named failure cases. Do not promote a new default from
   this screen.

The result determines whether a follow-up development test is warranted. Any
later confirmatory comparison requires a separate task bank that was not used
to choose the evidence format.

## Commands and environment

Run from the repository root with the cached local inference environment and
`CUDA_VISIBLE_DEVICES=-1` set before Python imports the model runtime.

```bash
runs/reuse_2026_12_15/replay-clean-02/envs/local/bin/python \
  tests/project_benchmark/structure_tool_outputs.py \
  --source-work runs/aipostdoc_real_project_benchmark_2026-12-16/bank-05 \
  --output runs/aipostdoc_claim_linked_tool_evidence_2026-12-16/envelope-01/structured-tool-outputs.jsonl
```

Use the same `tests/project_benchmark/run_model.py` command recorded in the
16 December 7B manifest. Point `--work` at bank-05, `--tool-outputs` at the
new structured JSONL, and `--output` at
`runs/aipostdoc_claim_linked_tool_evidence_2026-12-16/envelope-01/qwen-model-plus-envelope.jsonl`.
Pass `--model runs/aipostdoc_real_project_benchmark_2026-12-16/7b-prep-01/model/qwen2.5-7b-instruct-q4_k_m.gguf`, model SHA-256
`1875fb29e8c91c86615c00e92d8b4114e56bc24359adb5a8db8b36452fae4a49`, and
both source-shard paths and digests from the 16 December 7B manifest. Select
`BF02-A`, `BF02-B`, `DM01-A`, `DM01-B`, `DM02-A`, `DM02-B`, `RA01-A`,
`RA01-B`, `RA02-A`, `RA02-B`, `AP01-A`, `AP01-B`, `AP02-A`, and `AP02-B`
with repeated `--task-id` arguments. Run first with `--preflight-only`, then
run once with the absolute one-hour deadline set at launch. The model runner
records the exact command, environment, token counts, model and shard digests,
output hash, and elapsed time in its manifest.
