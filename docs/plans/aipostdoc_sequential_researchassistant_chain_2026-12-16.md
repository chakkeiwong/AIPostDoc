# Sequential ResearchAssistant source-chain test

**Status**. Completed with limits on 16 December 2026. The 30 matched answers,
source review, and reader-option diagnostic finished before the campaign
cutoff of 2026-12-17 01:20 Asia/Shanghai. All three planned model stages ran
within their stated limits. No further completions from this visible bank are
eligible for a research decision.

## Research question

When a researcher checks a literature claim, does the existing sequence
`ra_search_papers` → `ra_read_passages` → `ra_check_claim` provide evidence that
helps a local language model make a more accurate, source-grounded decision
than the initial search result alone?

This tests a named source-retrieval and uncertainty-handling capability for
the AI-PostDoc tool survey. The three tool calls and their queries are
predeclared by the researcher. The model does not choose tools or formulate
queries. The test is a visible development screen and does not advance the
active R1 literature-survey milestone.

## Evidence contract

| Item | Prespecified value |
| --- | --- |
| Task set | Fifteen newly worded visible development questions, three each on five source papers |
| Source snapshot | ResearchAssistant commit `d9f53a12ee4394b629f64d9886789d97742cbb49`, paper PDFs and manifest hashes recorded in the bank |
| Comparator | One ResearchAssistant `ra_search_papers` result per task |
| Candidate | The same search result, followed by `ra_read_passages` on the returned paper ID and `ra_check_claim` on that paper ID |
| Model | Existing Qwen2.5-7B-Instruct Q4_K_M file, SHA-256 `1875fb29e8c91c86615c00e92d8b4114e56bc24359adb5a8db8b36452fae4a49` |
| Primary criterion | Correct claim disposition with the exact paper/version, decisive source quotation and physical page, material qualification, and a justified next check |
| Scoring | Pass requires every material item and no unsupported conclusion. Partial means the central disposition is right with a material omission. Fail means a wrong, unsupported, or overconfident disposition. |
| Candidate-retention signal | A chain answer corrects a concrete omission or error in its matched search-only answer, while no chain-only false certainty appears on an ambiguity or missing-evidence case. This is a case-level nomination rule, not promotion evidence. |
| Hard vetoes | Wrong paper or edition, quote that does not reopen in the pinned PDF, label or answer-key leakage, source/payload mismatch, invalid or truncated response, or a confident answer where the source is conditional or insufficient |
| Explanatory only | Tool-call count, token count, output length, valid JSON, and elapsed time |
| Non-claims | No general ranking, causal isolation of any one tool, held-out performance, model tool selection, autonomous orchestration, scientific conclusion beyond the cited source, R1 acceptance, or product readiness |
| Preserved result | Source manifest, task bank, answer key, tool request/result records, rendered prompt digests, model outputs, run manifests, and one source-reviewed result note |

The candidate is a bundle of two later tool calls and additional evidence. The
comparison will not attribute a result to `read_passages` or `check_claim`
individually. The chain has more tool calls and a longer prompt. Both are
recorded, and neither is treated as an isolated formatting effect.

## Defaults and assumptions

| Choice | Provenance | Justification | Failure mode and early diagnostic | Status |
| --- | --- | --- | --- | --- |
| Qwen2.5-7B-Instruct Q4_K_M | Existing completed local comparison; verified merged model hash above | Holding the model fixed isolates the tool-input bundle for this development question | Larger prompts may truncate or alter generation time; preflight every prompt and pilot two tasks | Baseline for this tool comparison, not a capability default |
| Greedy decoding, seed 0, ChatML, 4096 context, 512 output tokens, six CPU threads | Inherited from the completed 7B runs | Preserves model/runtime comparability | These settings may affect answer quality or fit; record them and inspect all finish reasons | Inherited convenience settings |
| Fifteen questions across five papers, three per paper | Convenience choice for a 30-completion matched screen | Covers direct, conditional and scope-sensitive claims. Ambiguity may arise from retrieval | Clustering by paper limits independent information; report case transitions and no population inference | Development-bank design hypothesis |
| One answer per task and condition, one source reviewer | Time-bounded development campaign | Suitable for finding concrete failure modes and useful examples | Reviewer judgment and deterministic decoding understate uncertainty; no statistical ranking | Diagnostic only |
| Search query, passage query, and claim text authored before tool calls | Researcher-authored task contract | Makes the exact same retrieval sequence reproducible | Bypasses model query formation and route choice; keep that capability unclaimed | Convenience choice |
| Search result only versus all three raw outputs | Direct comparison of the first existing result with the full pinned chain | Shows whether the later steps add useful evidence on these tasks | Call count and evidence volume differ; describe the bundled intervention | Candidate comparison |

## Skeptical preflight

- **Baseline**: the comparator is the first result from the same pinned
  ResearchAssistant code and library used for the candidate. It retains the
  question and exact paper-search result.
- **Proxy risk**: valid JSON, extra fields, retrieval status, and pointer volume
  do not pass a task. The source-based criterion above controls scoring.
- **Stop conditions**: reject the affected run on source or hash mismatch,
  leaked task IDs or key text, model prompt overflow, malformed outputs, or the
  stated deadline. Model errors alone are candidate failures and do not
  invalidate the research question.
- **Comparison fairness**: both conditions use the same task wording, model,
  runtime, generation settings, context and answer cap. The candidate receives
  two additional tool results, so this is a bundled information-and-call-count
  comparison.
- **Hidden assumptions**: queries are researcher-authored and paper identity
  is checked against the returned search result before downstream calls. The
  model does not decide what to retrieve.
- **Stale context**: the bank-05 questions and keys are excluded. The new
  questions use five local paper PDFs already in the pinned ResearchAssistant
  corpus. They remain visible development material, even if the source papers
  appeared in earlier software tests.
- **Environment**: the ResearchAssistant checkout is dirty. Copy and execute
  only source files from the pinned Git commit in the ignored AIPostDoc run
  directory. Copy selected paper files after digest checks. Keep all generated
  indexes outside the ResearchAssistant checkout. Use the already installed
  ResearchAssistant and llama-cpp Python environments. Do not install or
  mutate packages.
- **Useful artifact**: the outputs answer whether a complete source-search
  chain deserves another development test. They do not establish state-of-the-
  art coverage, general tool effectiveness, product progress, or scholarly
  survey completion.

The skeptical preflight passes with these limits. The full task bank and source
keys must be source-checked before inference. A two-task pilot must finish
within ten minutes and satisfy the source, prompt, and output checks. Only then
run the remaining matched bank under the two-hour cap.

## Run sequence and budget

1. Create a new bank directory under
   `tests/project_benchmark/banks/ra_sequential_2026-12-16/`. Record the fifteen
   prompts, five source PDF paths, exact commit and file hashes, expected
   source claims, quotations, physical pages, allowed uncertainty, and next
   checks. The key remains visible and development-only.
2. In a fresh ignored directory under
   `runs/aipostdoc_sequential_ra_chain_2026-12-16/`, collect the three local
   ResearchAssistant calls for every task. Feed the paper ID returned by search
   into both later calls. Preserve each exact request and raw response. The
   first-search condition uses only stage one. The candidate condition uses
   all three stages. Both remove only library paths and internal task IDs from
   model-visible JSON.
3. Verify source, request, result, and rendered-prompt hashes. Confirm each
   search result resolves to the expected paper/version and that every quoted
   key passage reopens in the corresponding pinned PDF. Preflight all fifteen
   prompts in each condition against the 4096-token context and 512-token
   answer allowance.
4. Run two tasks in both conditions with six CPU threads, `CUDA_VISIBLE_DEVICES=-1`,
   greedy decoding, seed 0, a ten-minute pilot deadline, and a fresh output
   directory. Continue only if all four answers finish with valid JSON and
   prompts fit. The pilot is debugging evidence and stays in the development
   record.
5. Run the complete 30 matched answers in a separate fresh output directory,
   with a hard two-hour deadline and the campaign cutoff as the outer stop.
   Preserve partial outputs if either deadline fires. Do not extend an
   interrupted run or score unpaired tasks.
6. Review all intact pairs against the same source key and PDF pages. Record
   the decision table, case-level transitions, evidence vetoes, uncertainty,
   and post-run red-team note. Do not promote a default or claim general
   superiority.

The continuation uses the previously proposed ten-minute and two-hour caps for this separate CPU screen. The earlier envelope deadline stays closed. Fifteen tasks, five papers, six threads, 4096 context, and 512
answer tokens are design or inherited choices, not measured optima.

## Final preflight decisions

This is the source-retrieval branch of the [validated project bank](../AIpostdoc/decision_kernel/plans/aipostdoc_real_project_benchmark_2026-12-16.json).
The PI needs examples of which extra source evidence changes decisions beyond
the previous fixture-based test. Replaying the same fixtures has low information
value for this question. A fresh paired test has high value because the first
search can already supply a real excerpt. Writing a custom retriever now would
confound the test. No model or tool is being promoted.

I found a wrong physical page for the finite-memory example (4), an unspecified
policy manuscript version (v6), and leading terms in several draft queries. I
rechecked Stock and Watson's M1 on physical page 2, inspected equation (3) in
the policy PDF, and removed answer cues such as “no inference” before retrieval.
Keep the actual claims. A search term or the claim echoed by a tool never
counts as a quotation. All claims have a source answer. Missing-evidence cases
are defined by what a particular prompt actually returns. There is no designed
set of unanswerable questions. These questions are new and author-visible,
with no independent authorship or second review.

Use one result at each stage as a conservative context choice. A returned
qualification or alternative reading remains part of its tool's output.
The later calls both depend on the search ID. The claim call does not consume
the reader's answer. Invoke the three registered FastMCP functions locally,
with the pinned project configuration, bibliography and five PDF blobs only.
Stop on wrong source before using the ID. Record every search miss and inspect
the query design before a fresh collection. No manual paper substitution.
Verify locators against the same Poppler extraction and check key quotes by
page, including visual checks for ambiguous OCR and math. Remove the absolute
library root, retain relative PDF locators. Use compact JSON, preserving the
same first result byte for byte. Detect case labels after rendering.

Validate the full ChatML input with the actual tokenizer and retain the prior
128-token reserve as a convenience margin. Pilot the shortest and longest chain
prompts (ties in bank order) to exercise the range. Interleave each pair and
alternate the first condition by task to minimize lost pairs if interrupted.
Use a fresh chat per answer. Project 30 times the slowest pilot answer plus
observed startup cost as a feasibility screen. Stop before the full run if
the estimate exceeds the remaining time or either pilot pair is invalid.
Use a hard wall-clock supervisor through startup and generation. Count at most
four pilot and 30 full answers. Preserve a partial prefix if interrupted.

Before reviewing model answers, inspect each arm's available evidence against
the key. Distinguish missing retrieval from misreading an available passage.
A justified abstention on missing evidence is safe but incomplete (partial).
An unsupported categorical decision, false citation or misquotation fails
even if the direction is lucky. A correct direction with genuine but incomplete
support is partial. Equivalent passages and faithful notation are acceptable.
Extra calls qualify for another test only if there is a substantive correction
and no new false certainty on insufficient or conditional evidence. Track every
regression. No resampling or tuning on generated answers.

## Commands and environment

Run at the AIPostDoc root with Python 3.11.7 in both existing environments,
MCP 1.27.0, Poppler 22.02.0 and llama-cpp-python 0.3.16. No external services,
uploads, new installs or network access. Repeat a failed preparation only in a
fresh numbered directory. The absolute cutoff applies to both stages of
inference. Timings include startup.

~~~bash
export CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=6
bench=tests/project_benchmark/ra_chain.py
work=runs/aipostdoc_sequential_ra_chain_2026-12-16
local_python=runs/reuse_2026_12_15/replay-clean-02/envs/local/bin/python
/home/ubuntu/.venvs/research-assistant-mcp/bin/python "$bench" collect "$work/inputs-02"
"$local_python" "$bench" preflight "$work/inputs-02" "$work/preflight-01"
"$local_python" "$bench" pilot "$work/inputs-02" "$work/pilot-01" --previous "$work/preflight-01"
"$local_python" "$bench" full "$work/inputs-02" "$work/full-01" --previous "$work/pilot-01"
python3 "$bench" verify "$work/inputs-02" "$work/full-01"
~~~

Record exact command, environment, artifact paths, source hashes, timings and
decisions in the run manifests and
[consolidated result](../AIpostdoc/results/aipostdoc_sequential_ra_chain_2026-12-16_result.md).


## Source review before generation

The first collector attempt (`inputs-01`) stopped before tool calls because
namespace packages lack an ordinary module file. After checking all namespace
paths, `inputs-02` returned fifteen correct paper identities, all 45 tool
responses and 30 verified key anchors including four readings checked visually.
The key uses zero-based quote indices in `checked_pdf_text` only to preserve
the extractor's garbled glyphs alongside the printed math. All PDF pages are
one-based. Additional decisive passages on other pages are allowed.

The first token check found 740–924 tokens for search and 2,097–2,614 for
the chain. POL01 and PU03 are the pilot extremes. Below, “enough” refers to
the central decision, independently of completeness under the full rubric.
A missing secondary qualification can still prevent a pass.

| Task | Search alone | With both later calls |
| --- | --- | --- |
| PU01 | p. 1 explicitly allows both classes | Same support, illustration needs care |
| PU02 | Missing labeling condition | Still missing the constant propensity requirement. Label exclusivity alone is insufficient |
| PU03 | p. 2 constant divisor supports ranking algebraically | p. 2 explicitly states monotonicity and ranking |
| DAR01 | p. 4 gives the recurrence, leaves sampling ambiguous | p. 3 Fig. 2 describes feeding a draw back |
| DAR02 | p. 4 names a likelihood, lacks its formula | p. 4 gives the variance and positive parameters |
| DAR03 | p. 8 baselines omit the training argument | p. 5 explicitly gives the deterministic state, no inference and SGD |
| GLB01 | p. 1 gives both definitions | p. 3 confirms them |
| GLB02 | p. 4 denies the guarantee, excerpt may miss the example | Proposition and caveat, check extent of the example |
| GLB03 | Proposition on p. 4 alone leaves similarity unclear | p. 2 states the existence result and lack of a similarity condition. The memory restriction still needs checking |
| POL01 | p. 2 requires membership | Same passage repeated |
| POL02 | p. 2 gives the in-class comparator | p. 24 is an illustration, p. 2 controls |
| POL03 | p. 2 states both designs | p. 2 adds background on other studies |
| STK01 | p. 1 states target and method | Additional p. 1 text clarifies latent factors |
| STK02 | p. 7 describes an application | p. 2 states joint growth and unrestricted relative rates. Check OCR against scan |
| STK03 | p. 2 gives M1(a–c) | p. 1 confirms dependence. The p. 4 example does not impose iid errors on the main result |

Every claim checker returned an undetermined wording relation. Its passages
can still supply evidence. These observations were recorded before pilot
generation and do not alter any prompt or case assignment.

## Additional retrieval diagnostic, specified during generation

The single result misses the labeling restriction in PU02 and the example
in GLB02. Can either of the existing reader options put a missing passage
within reach? This is an exploratory replay chosen after inspecting retrieval.
Score the original model comparison exactly as specified above.

Use the saved search and claim calls for all fifteen tasks. Replace only
the middle request, once with the upstream default of three hits and once
with one hit and `context=true` (the upstream neighborhood). Keep the
original query, paper ID, PDF snapshots, order and prompt renderer. Compare
with the original one-hit response. No key terms, pages or handpicked
passages enter a request. Collect both variants in a fresh ignored library.
Inspect the primary hit for drift before interpreting additional text.

A useful example must recover a source-verified missing fact and still fit
the original token budget. Review the text in context. Count matching key
quotations once per task and quote, using the checked Poppler readings.
Record the first contributing stage and within-task repetitions. Match
counts can miss equivalent evidence or reward irrelevant fragments. Use
them for diagnosis only. Check the full ChatML lengths with the cached
tokenizer against the original preflight. Oversized inputs are infeasible
as rendered. A changed first hit, violated source check or mismatch on the
original prompt sizes invalidates that replay. Broader retrieval uses more
text and may distract the reader. Even a new useful passage cannot establish
better answers or select a default. This audit passes for retrieval only.

Allow 30 local reader calls (two options times fifteen), no generation,
one CPU thread, and up to five minutes total for this small diagnostic and
any local harness repair. This convenience cap is ample given the four-second
original collection. The campaign cutoff still applies. Save requests,
responses, hashes, sizes, counts and manifest under `read-01`. Use the
consolidated result for the interpretation.

~~~bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 300s /home/ubuntu/.venvs/research-assistant-mcp/bin/python tests/project_benchmark/ra_read_options.py runs/aipostdoc_sequential_ra_chain_2026-12-16/inputs-02 runs/aipostdoc_sequential_ra_chain_2026-12-16/preflight-01 runs/aipostdoc_sequential_ra_chain_2026-12-16/read-01 --python runs/reuse_2026_12_15/replay-clean-02/envs/local/bin/python
~~~

## Completion and reviewed result

The full comparison produced 15 intact pairs and 30 valid, non-truncated
answers. It completed in 2,316 seconds. The [result](../AIpostdoc/results/aipostdoc_sequential_ra_chain_2026-12-16_result.md)
records the task review, all run digests, and the predeclared score counts.
Neither condition passed any task. Search-only had five partial answers and
ten failures. The three-call chain had one partial and fourteen failures.
Its one direction correction on DAR01 lacked the source quotation and page
already present in its input. The chain also misread scope-sensitive evidence
on GLB03. It therefore fails the candidate-retention rule.

The authorized reader-option diagnostic replayed all fifteen exact queries
with the upstream three-hit default and with neighboring context enabled.
Three hits recovered the GLB02 finite-memory counterexample and two more
answer-key quotations overall, with all prompts fitting the original budget.
Neighbor context yielded one more quote over the original chain input, and
two prompts exceeded that budget. Neither setting generated model answers.
The result supports retaining the reader options for case-specific source
inspection. It does not support a model-facing default or custom wrapper.

Keep the three ResearchAssistant functions available for researcher-directed
paper lookup and passage review. The next model evaluation needs a new
development bank and explicit passage-based answer review. The current
questions and key must not be reused as held-out evidence. This test does not
advance the R1 literature-survey milestone or claim broad tool coverage.
