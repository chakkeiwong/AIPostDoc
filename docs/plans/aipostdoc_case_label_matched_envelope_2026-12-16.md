# Case-label-sanitized tool-evidence comparison

**Plan amendment** prepared after the offline replay found case labels in
the earlier model inputs. The previous raw-tool versus envelope counts remain
diagnostic only. This run will compare both conditions after the same label
sanitization at the final model-input boundary.

## Objective and output

Determine whether the saved evidence-envelope presentation changes the
source-supported decisions on the same fourteen tool-assigned development
cases after task IDs and fixture-directory labels are removed from both model
inputs. The intended reader is the AIPostDoc PI choosing which surveyed tools
and evidence formats to test further. The output is a fresh paired model run,
case-level source review, and a result note that states the limits. This phase
does not advance the active R1 literature-survey milestone or authorize a new
tool, model, or product component.

## Research question and evidence contract

| Element | Predeclared choice |
| --- | --- |
| Question | Does the existing evidence envelope change source-supported decisions when case labels are removed from both conditions? |
| Baseline | Raw tool JSON from `bank-05/tool-outputs.jsonl`, rendered with the repaired runner |
| Candidate | The saved envelope built from those same bank-05 records, rendered with the repaired runner |
| Matched inputs | The same fourteen task prompts, source excerpts, and exact source-pinned input hash `a21839544e43902d880e690409282f2d93ad11a88fbf77a3f175da9a3b152b93` |
| Model and decoding | Qwen2.5-7B-Instruct Q4_K_M, model SHA-256 `1875fb29e8c91c86615c00e92d8b4114e56bc24359adb5a8db8b36452fae4a49`, ChatML, greedy decoding, seed 0 |
| Runtime | CPU only, six threads, 4096-token context, 512-token output limit, with CUDA hidden before model import |
| Primary criterion | The existing source-based pass, partial, and fail rubric, applied task by task against `answer_key.jsonl` and the pinned excerpts |
| Hard vetoes | Missing or changed evidence, a case ID in either rendered prompt, mismatched task or source hashes, invalid JSON, length stop, unsupported certainty, or a new wrong decision in the envelope condition |
| Explanatory diagnostics | Task-level score changes, source citation coverage, envelope field-pointer validity, prompt and completion token counts, and elapsed time |
| Evidence limits | Fourteen visible development cases, one deterministic completion per condition and case, one reviewer, and no statistical uncertainty analysis |
| Compute ceiling | Twenty-eight completions across both conditions, capped at 41 minutes including both preflights and the existing campaign cutoff of 17 December 2026 at 01:20 Asia/Shanghai |
| Preserved evidence | Fresh ignored run directory with both output files and manifests, preflight records, input and tool hashes, and this result's task table |
| Non-claims | No general model or tool ranking, causal claim about formatting alone, held-out performance, tool correctness, product readiness, or AI-PostDoc capability acceptance |

The intervention is the complete envelope package. It adds source references,
tool provenance, and a field index, and restores three Dynare fields omitted
from the original compact projection. A difference cannot be attributed to
formatting alone. The envelope's `tool_result` preserves the saved raw output.
The saved raw output, envelope, request, and input hashes must be checked before
inference.

## Research intent ledger

| Element | Declaration |
| --- | --- |
| Mechanism under test | Present each saved tool result either as its raw JSON or inside the existing source-linked evidence envelope |
| Expected failure | The model may ignore the field index, overstate tool certainty, retain incorrect decisions, or provide extra metadata without using it |
| Promotion criterion | None. A task-level correction without a new hard failure may nominate a later development test |
| Promotion veto | Altered tool evidence, unsupported certainty, a source contradiction, or a new wrong task decision attributable to the envelope condition |
| Continuation veto | Input, model, source, or tool-result mismatch; label leakage after repair; invalid response contract; or the shared 41-minute deadline |
| Repair trigger | A reproducible renderer, path, or manifest defect found before the deadline |
| Explanatory diagnostics | Source lines cited, indexed pointers used and whether they support the claim, response length, prompt size, and runtime |
| Must not conclude | A single visible-bank run cannot establish general benefit, superiority, or research autonomy |

## Defaults and assumption audit

| Choice | Provenance and reason | Failure mode | Early check | Status |
| --- | --- | --- | --- | --- |
| Fourteen tool-assigned cases | Inherited from the source-pinned bank-05 design and existing tool routes | The visible cases are selected and small | Verify all task IDs, source lines, and input hash | Development fixture |
| Six CPU threads | Measured configuration from the completed 7B runs and user-approved scope | Contention can affect runtime | Record CPU model and per-task time | Inherited convenience setting |
| 4096-token context and 512-token response cap | Same values as the completed 7B comparisons | A longer envelope can exceed the prompt budget or truncate the answer | Preflight all fourteen prompts in both conditions | Inherited development settings |
| Greedy decoding and seed 0 | Same values as the completed 7B comparisons | Repeatability does not establish sampling stability | Record runtime and exact parameters | Inherited comparison settings |
| Raw then envelope order | Reuses the saved task order and avoids interleaving model startup | Runtime may vary with machine load or temperature | Treat runtime as descriptive and do not rank on it | Convenience choice |
| One answer per case and condition | Repair of the same fourteen paired inputs within the existing campaign | No estimate of run-to-run variation | Keep score differences descriptive | Bounded development screen |
| 41 minutes of wall time | Derived below from observed times and remaining CPU allowance | A slow condition may finish partially | One shared `timeout` wrapper and one absolute runner deadline | Authorized maximum |
| One source reviewer | Existing answer key and pinned excerpts support a focused manual review | Reviewer can share an interpretation error | Preserve source anchors and report one-reviewer limitation | Development-only |

## Skeptical preflight

The previous comparison is not a valid clean baseline because task IDs appeared
in the envelope `task_id` field and ResearchAssistant fixture paths. The saved
answers remain useful for diagnosing errors, while this matched run is required
before any raw-versus-envelope comparison is interpreted. Both arms will use
the repaired `render_prompt` function, the same bank-05 inputs, the same
fourteen tool requests, the same original output records, the same model, and
the same decoding settings. The answer key stays outside the model inputs.

The envelope adds metadata and restores native Dynare fields. The experiment
therefore tests the complete envelope package rather than display formatting
alone. A valid JSON response, pointer count, prompt size, or elapsed time cannot
pass the primary criterion. One completion per task permits case-level
observations only. No default will change on these results.

Before inference, verify the bank-05 input digest, each raw request and output
hash, the envelope manifest's source-output digest, the exact task set, both
model and shard digests, and every rendered prompt. Preflight both arms under
CUDA-hidden CPU execution. The runner must reject a task ID in any final
prompt. If a preflight or hash check fails, repair the harness and repeat the
preflight within the declared budget. Do not generate answers until both arms
pass.

This audit checks the baseline, intervention, proxy-metric risk, stop rule,
input equality, model and environment, and whether the output can answer the
research question. It passes because the earlier flawed result is explicitly
excluded from comparative inference, both arms are rebuilt at the final input
boundary, the original result payload is hash-verified, and the full envelope
bundle is named as the intervention. The source-based task rubric remains the
primary measure of answer quality.

## Execution record requirements

Use a new ignored directory under
`runs/aipostdoc_claim_linked_tool_evidence_2026-12-16/matched-02/`. Reuse the
existing verified model and source shards. The raw condition reads
`runs/aipostdoc_real_project_benchmark_2026-12-16/bank-05/tool-outputs.jsonl`.
The envelope condition reads
`runs/aipostdoc_claim_linked_tool_evidence_2026-12-16/replay-01/structured-tool-outputs.jsonl`,
whose normalized output hash matches the first saved envelope and whose source
tool-output hash matches bank-05.

Run both all-task preflights, then run the raw condition followed by the
envelope condition under a single 41-minute wall-clock wrapper. Set
`CUDA_VISIBLE_DEVICES=-1` before starting Python. Use the recorded local Python
environment at
`runs/reuse_2026_12_15/replay-clean-02/envs/local/bin/python`. Keep the runner's
absolute `--until` deadline earlier than the campaign cutoff. Preserve partial
outputs and manifests if the deadline interrupts a condition. Do not extend the
budget to finish a partial run.

The runner manifests must record the execution Git commit, bank commit, runner
hash, input hash, tool request and output hashes, model and shard hashes,
Python and llama-cpp versions, CPU model and threads, CUDA-hidden status,
context, response cap, seed, task IDs, prompt token counts, command arguments,
per-task times, completion state, and output hash. After inference, score all
fourteen answers in each arm against the same key and exact source lines.
Record pass, partial, fail, and incomplete cases separately. Inspect every
envelope pointer cited in `evidence_refs` and confirm that the referenced value
supports the associated claim. Keep earlier runs unchanged.

## Decision rule and next step

First report hard veto evidence. Then state which cases pass the source-based
rubric, which remain viable, whether any statistically supported ranking
exists, which differences are descriptive, and what further evidence would
make a ranking defensible. No ranking is expected from this design. A corrected
case can justify a later new-bank development test. A failed candidate does
not invalidate the task bank or the broader question of how existing tools
could be combined. The run cannot close the wider tool survey or the AI-PostDoc
master program.

## Budget and launch amendment before inference

Charge all four previous full 7B conditions against the same 7,200 seconds.
Together they used 4,215.422 seconds of recorded generation time, leaving
2,984.578 seconds before startup costs. Reserve 524.578 seconds for earlier
overhead and cap this repair at 2,460 seconds including startup, checks and
both conditions. This convenience allowance exceeds the observed raw and
envelope total of 2,252.212 seconds by about three minutes. The two original
probe completions fall under the separate ten-minute probe cap. The outer
deadline includes a five-second interruption grace. Check elapsed time before
starting each subprocess. Use the earlier of the remaining cap and the
campaign cutoff. Stop after one completion per condition per assigned task.
This is a repair of the original comparison. The field-citation prompt
experiment remains closed.

Execute the two commands described above using the same explicit model, shard,
source, CPU and generation arguments as the original run, omitting task filters
to select the fourteen tool routes. Save the launcher, per-arm preflight,
command logs and paired prompt hashes alongside the run. Reject differences in
the parsed result common to the arms or in any indexed value after rendering.
The four Dynare cases also receive the three declared native fields only in the
structured arm. Score only intact pairs. Preserve any truncated or malformed
answer and mark the comparison incomplete. The result record will be
`docs/AIpostdoc/results/aipostdoc_tool_evidence_2026-12-16_result.md`.

## Completion record

Both preflights passed and all fourteen raw prompts completed. The envelope
condition completed the first eleven tasks before the shared 2,460-second
deadline. The outer launcher recorded `status=partial`, `KeyboardInterrupt`,
and 2,455.182 seconds elapsed. The inner envelope manifest remains at
`status=running` because the deadline terminated its subprocess before it
could write a terminal manifest. The offline verifier accepts this state only
because the outer paired manifest records the interruption and the eleven
answers form a valid task prefix. It checked the raw and envelope inputs,
model and shard hashes, response schemas, finish reasons, all 95 indexed field
paths, prompt hashes, and absence of case labels. The raw and envelope answer
files and their digests remain unchanged.

The paired comparison covers BF02-A/B, DM01-A/B, DM02-A/B, RA01-A/B, RA02-A/B,
and AP01-A. AP01-B and AP02-A/B are unpaired and excluded. The source-based
review found one pass, eight partial answers, and two failures in raw JSON,
compared with two passes, eight partial answers, and one failure in the
envelope. The envelope corrected the `DM02-B` next operation. Both conditions
failed `AP01-A` by asserting that the delivered paragraph did not match the
file, contrary to the recorded `matches_file=true` result. No new wrong answer
appeared in the envelope condition. The three unfinished tasks remain
incomplete under the declared stop rule. The result and limits are recorded in
`docs/AIpostdoc/results/aipostdoc_tool_evidence_2026-12-16_result.md`.

After inference, the field map gained a `paper_id` entry because the `RA01-B`
answer used a resolvable identifier path that the original field index did not
list. A focused test covers this repair. The preserved run was not regenerated,
so this code change does not affect its comparison.
