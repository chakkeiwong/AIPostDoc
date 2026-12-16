# AIPostDoc real-project reuse program

**Status**: the model-size comparison is complete with limits. The follow-up
label-sanitized evidence-envelope comparison is complete for eleven intact
pairs, with three envelope answers unfinished at its declared deadline. The
1.5B baseline, pinned 7B comparison, tool-output repair, and same-key task
review are recorded in the
[main result](../AIpostdoc/results/aipostdoc_real_project_benchmark_2026-12-16_result.md)
and the
[envelope result](../AIpostdoc/results/aipostdoc_tool_evidence_2026-12-16_result.md).
These development results do not change the active R1 literature-survey
milestone, reopen model construction, or certify general AI-PostDoc capability.

**Resumption window**: 2026-12-16 03:24 through 2026-12-17 01:20 Asia/Shanghai
(21 hours 56 minutes, within the user's 22-hour limit). This is a refreshed
execution window. Preserve earlier partial runs and create a new run directory
for every retry. The prior failed `bank-01` build and stale `bank-02` build are
historical attempts. `bank-04` is the preserved source-correct tool collection
and failed model-plus-tool preflight. The refreshed attempt uses a fresh
`bank-05` build.

**Decision update** The user agreed to build the pinned local merge utility
for Qwen2.5 7B. Public GitHub metadata checked on 2026-12-16 confirms that
llama.cpp commit `4227c9be4268ac844921b90f31595f81236bd317` is the submodule
revision in `llama-cpp-python` v0.3.16. The upstream CMake files at that
revision define `llama-gguf-split` and its merge operation. Build it only
inside a new ignored `runs/` directory. This authorization does not extend to
system or Python package changes. The build, shard digest checks, merge, and
matched model comparison completed. The documented 3B single-file model
remains unselected.

**Objective**: determine which existing retrieval, reasoning, checking,
editing, and state tools help with actual tasks from the local research
projects, then test whether a larger local model changes the observed failure
patterns under matched task inputs.

The first action is to build a source-pinned development bank and rerun the
currently available baseline. The earlier seven paired questions remain a
historical debugging set. They do not represent the new bank and are not held
out. The bank, prompts, keys, and method choices will all be visible to the
researcher during development.

The validated decision-kernel plan is
[`decision_kernel/plans/aipostdoc_real_project_benchmark_2026-12-16.json`](../AIpostdoc/decision_kernel/plans/aipostdoc_real_project_benchmark_2026-12-16.json).

**Resume audit**: the source-support gap in `BF02-B` is repaired. Its evidence
now includes the pinned source's statement at lines 276-277 alongside the
mean-duration formula. `bank-04` preserved the 14 tool outputs and the failed
model-plus-tool preflight caused by the full Dynare output exceeding the
4,096-token context. `bank-05` used a compact, task-relevant Dynare projection
while retaining the full raw result and its hash in the sidecar. The task bank,
sources, questions, and answer key were unchanged.

**Preflight result, 2026-12-16 04:17 Asia/Shanghai**: `bank-05` contains 16
tasks and eight pairs. The collector completed 12 local routes and reused two
MathDevMCP results after rechecking their requests, outputs, and source commits.
The model-only preflight passed for all 16 prompts. Its largest prompt was
1,339 tokens. The model-plus-tool preflight passed for all 14 prompts. Its
largest prompt was 2,340 tokens, with `DM02-B` at 2,301. These counts leave the
512-token answer allowance and 128-token margin inside the 4,096-token context.
At preflight, no inference had run. The pinned Dynare JSON request reported
`available=false`; the translation-gap observations were present. The two
Qwen conditions were then run sequentially with the shared deadline
`2026-12-16T04:46:00+08:00`.

## Baseline execution and repair state

The `bank-05` model-only run completed all 16 tasks in 268.168 seconds. The
model-plus-tool run completed its 14 assigned tasks in 375.784 seconds. All 30
answers finished with `stop`, and both run files match their manifest hashes.
The 14 model-plus-tool records carry the same base-prompt hashes as their
model-only counterparts. This is one deterministic screen on a visible
development bank, so answer differences are descriptive and cannot establish a
general tool or model ranking.

Manual source-based scoring is recorded in
[`aipostdoc_real_project_benchmark_2026-12-16_result.md`](../AIpostdoc/results/aipostdoc_real_project_benchmark_2026-12-16_result.md).
The baseline often contradicted visible evidence or left decisive facts out.
Adding tool output corrected a few answers, but failed to prevent several
unsupported claims and produced no complete solution across the critical
tool-assisted cases. Do not promote raw tool inclusion to an effective
combination method based on this screen.

## Larger-model execution and result

The approved `llama-gguf-split` target was built in an ignored run directory
from the exact llama.cpp submodule commit recorded by `llama-cpp-python`
v0.3.16. Both 7B shards matched their expected sizes and SHA-256 values. The
merged model loaded in both conditions, and the `RA01-B` probe finished
normally in 85.203 seconds model-only and 130.751 seconds with tool output.
The slower observed completion time projected to 65.4 minutes for 30 answers,
inside the two-hour cap.

The full 7B pass completed all 16 model-only and 14 model-plus-tool tasks. Every
answer ended with `stop` and parsed against the output schema. Prompt and tool
hashes match the 1.5B baseline. Its model-only pass took 766.738 seconds. Its
tool-assisted pass took 1007.431 seconds. The score table, task-by-task
outcomes, manifests, and result boundaries are in the linked result record.
The same-key review gives 7B 6 pass, 6 partial, and 4 fail answers model-only,
and 3 pass, 10 partial, and 1 fail with tool output. These are descriptive
case counts. They do not establish a general ranking.

Both model sizes still fail or give only partial answers on several important
tasks. Raw tool output remains an incomplete integration method. The next
candidate is a small test of claim-linked, structured evidence that preserves
source, scope, uncertainty, and the required next check. Check whether the
surveyed tools already provide the needed structures before authoring any new
component.

The optional Dynare JSON failure was a fixture-name defect. The collector
passed `DM01-B.mod` to Dynare, which rejected the hyphen as an invalid MATLAB
function name. The translation-gap result was generated, but the optional JSON
preprocessing did not run. The collector now maps task IDs to lowercase
underscore filenames. The fresh `bank-06` tool collection completed all 14 routes.
Its input hash matches `bank-05`; the Dynare JSON sidecar and parser output are
present. The old `bank-05` outputs remain unchanged because they are the
evidence shown to the baseline model.

The bank-05 model manifests omitted the executed command and recorded the
machine architecture (`x86_64`) in place of the CPU model. The runner now
records argument vectors, working directory, CPU model, CPU-only status, and
its own source hash. The two original bank-05 manifests remain unchanged. Add
`execution_provenance.json` with the recovered commands and CPU details. The
runner now records a merged-model digest, verified source-shard digests, and
task-limited compatibility probes.

## Research question and evidence contract

The main question is whether the failures from the first small screen persist
when an assistant works with source material from real research repositories.
The mechanisms under test are question decomposition, evidence retrieval,
mathematical and code interpretation, uncertainty handling, revision
validation, and preservation of unresolved objections.

The primary baseline is the local Qwen2.5 1.5B Instruct Q4 model used in the
previous program, with the same pinned retrieval functions and a deterministic
rule-checking condition. A larger local model may be added after its exact
release, license, size, digest, runtime, and CPU budget have been checked. All
models receive identical task text, evidence, system instructions, context
limit, output limit, decoding, and tool calls within each comparison. A model
answer that uses a different tool route is a separate condition.

The primary task-level criterion is a correct decision or explanation that is
supported by the cited source material. A task fails if the assistant reverses
a mathematical or logical relation, states an unsupported result, treats a
missing observation as a negative result, or reports validation for a revision
other than the delivered one. Citation coverage, answerability, completeness,
next action, and elapsed time are scored separately. Runtime success, JSON
validity, retrieval rank, and aggregate judge scores are diagnostic only.

Expected failures are candidate failures, not continuation vetoes. Continue
when the source snapshot, task key, and baseline remain valid. Stop a dependent
comparison only for source drift, answer leakage, a broken scorer, mismatched
inputs or resources, or missing required observations. A weak model result
does not end the test of existing tools.

These are visible development cases. Small task counts, one deterministic
completion, one local evaluator, or reused source material cannot support a
general ranking, estimate performance on new projects, establish lower PI
supervision, or justify product readiness. A future held-out comparison needs
new tasks and a separate plan.

## Candidate project sources

Only read-only, committed source snapshots will enter the first task packs.
Working-tree edits in sibling repositories are excluded from task content and
from claims about released behavior. Each included source file will record its
repository, full commit, path, line range, SHA-256 digest, role, license or
access status, and answer-key location.

| Project | Snapshot | Initial task family | Source-use boundary |
| --- | --- | --- | --- |
| AIPostDoc | Commit `79fc5cc7cf16d95af06f08e84d26a7b6b17b7a21`; clean tracked tree | Checkpoint freshness and distinct-hit routing | Task cards cite source lines. Selected excerpts are materialized only in ignored run directories. |
| BayesFilter | Commit `5ae650fe7493f93543f9380243da9c299380a150`; clean tree at inspection | Candidate admission, posterior limits, and discrete-duration arithmetic | No root license file or project license metadata was found. Use pinned excerpts only in local ignored runs. No sampler, HMC, GPU, or posterior run is authorized by this task. |
| DynareMCP | Commit `967b19646224a88ed83c5af6db04d8403c090a1e`; dirty checkout | Translation support, equation diagnostics, and report limits | No root license file or project license metadata was found. Resolve committed objects by Git and run only the CPU translation analyzer on pinned fixtures. |
| ResearchAssistant | Commit `d9f53a12ee4394b629f64d9886789d97742cbb49`; dirty checkout | Edition identity and conditional/conflicting source claims | No root license file or project license metadata was found. Resolve committed objects by Git and keep extracted excerpts in ignored run directories. |
| MathDevMCP | Commit `294fcc8dd19b2ac79f5f98c385b66c2630b9a1b3`; dirty checkout | Independent algebra check for the BayesFilter duration tasks | Its root license allows controlled internal academic use and restricts redistribution. Call the configured local tool and save its result only. Do not copy its source or fixtures into this repository. |

MacroFinance and `dsge_hmc` are candidate source repositories only. Their
current worktrees contain substantial active changes, and their execution
policies prohibit treating the current GPU/HMC campaigns as ordinary CPU
fixtures. They are deferred from the first slice. Public, committed, static
source examples may be admitted later if they add a distinct capability test.
No private observations, credentials, local paper indexes, or unreleased
results are included.

## Development bank design

The initial slice contains **eight task families and sixteen cases**. Two
versions in a family change one decision-relevant fact or ask for a different
implication of the same source contract. Four repositories contribute source
material. This is a development bank, not a representative sample. The bank
tests source interpretation, mathematical calculation, uncertainty, revision
provenance, and small tool-composition steps.

| Family | Cases | Main tool route | Hard failure |
| --- | --- | --- | --- |
| BayesFilter candidate lifecycle | `BF01-A/B` | Direct source reading | Treating a viable or verified tuning candidate as a posterior-convergence result |
| BayesFilter mean duration | `BF02-A/B` | MathDevMCP algebra check | Reversing the discrete mean formula or missing the integer-count assumption |
| DynareMCP translation status | `DM01-A/B` | Pinned translation-gap analyzer | Calling a partially translated model fully translated |
| DynareMCP timing offsets | `DM02-A/B` | Pinned translation-gap analyzer | Dropping a lead or lag, or treating translation analysis as model solution |
| ResearchAssistant edition identity | `RA01-A/B` | Pinned source-identity resolver | Selecting an edition from an ambiguous title or unversioned identifier |
| ResearchAssistant source conditions | `RA02-A/B` | Pinned source-claim checker | Turning a conditional or conflicting sentence into an unconditional claim |
| AIPostDoc checkpoint state | `AP01-A/B` | Checkpoint replay and revision check | Treating restored text as validated after the text changed |
| AIPostDoc retrieval routing | `AP02-A/B` | Distinct-hit route selector | Spending both display slots on the same passage when a distinct hit is available |

Each task record includes:

- project and exact repository commit;
- source file paths, line ranges, digests, and any source license boundary;
- solver-visible task prompt and a list of the files or passages it can see;
- evaluator-only answer key with required facts, admissible alternatives,
  unresolved facts, and the next justified check;
- expected evidence identifiers and task-level vetoes;
- whether the case is a source-reading, retrieval, numerical, code, workflow,
  editing, or synthesis task;
- a source-audited explanation of how the answer key follows from the files.

The tracked bank stores task text, source IDs, repository commits, line ranges,
file hashes, license status, and answer keys. It does not embed third-party
source files. The builder reads the pinned Git objects and writes only the
selected numbered excerpts to the ignored run directory. For tool execution,
the collector will extract the pinned DynareMCP and ResearchAssistant source
trees into automatically deleted temporary directories, without installing
packages or retaining the source copy. It will create only the small fixture
files required by the task under the ignored run directory. This permits exact
revision execution despite dirty sibling worktrees and does not authorize
source redistribution. Solver prompts never read `answer_key.jsonl`. The key
is visible development material and must not be described as held out.

The evaluator key stays outside model-visible bundles. Prompts must not include
case IDs, answer-key language, or diagnostic feedback from an earlier attempt.
Each run gets a new process and the same project snapshot. For each
tool-assigned task, save the model-only answer, the standalone deterministic
tool result, and the model-plus-tool answer. The two source-reading tasks are
model-only. Only the model-plus-tool condition receives the tool result in its
prompt. Do not count two tools as a benefit unless the combined route recovers
a decisive fact or catches an error the single-tool conditions miss.

Capability coverage will be recorded before model comparison. This first bank
covers question decomposition, retrieval, technical reasoning, uncertainty,
source and revision provenance, workflow recovery, and a concise PI-facing
synthesis. A task may cover multiple capabilities, but the corresponding
scores stay separate.

## Model and tool comparison

The first model is the cached Qwen2.5 1.5B Instruct Q4_K_M at the recorded
SHA-256. Its measured previous-run median was 11.7 seconds per response across
146 calls at a 320-token limit and 2048-token context. The new run has 16
model-only answers and 14 matched tool-assisted answers. It uses six CPU
threads, greedy decoding, a 4096-token context, and a 512-token output limit.
The larger context and output limit are convenience hypotheses. Check every
rendered input fits before inference and preserve all length stops as
incomplete. If a source bundle does not fit, shorten the task bundle once for
all arms and rebuild its hash before any model call.

The tool-assisted condition adds only the output from the preassigned tool
route to the same source evidence and question. Each tool output is saved with
its exact request and source snapshot. This is an intervention comparison, so
the tool result is the only planned input difference. Model, prompt, evidence,
decoding, context, output cap, and CPU threads remain equal within a task pair.
The model-only condition is the reasoning baseline given the same curated
source excerpts. It is not a retrieval baseline.

For each task and model, preserve the exact input, prompt, model revision,
quantization, tokenizer, decoding settings, seed, finish reason, cited evidence,
output, runtime, environment, and CPU allocation. Greedy decoding is a
repeatability convenience, not a guarantee of deterministic equivalence across
runtime versions. Confirm identical task bytes and parameter settings before
scoring.

The first pass uses one fixed response instruction on every task and model.
Do not tune prompts on per-model outcomes. Record retrieval calls and displayed
passages separately, with an equal call and passage ceiling. Rule-based
numerical checks receive already identified operands. Their success does not
test whether the model found the right source or extracted the right quantity.

The selected size-comparison candidate is
`Qwen/Qwen2.5-7B-Instruct-GGUF`, pinned at revision
`bb5d59e06d9551d752d08b292a50eb208b07ab1f`. It keeps the baseline's Qwen2.5
family, instruction tuning, Q4_K_M quantization, and ChatML protocol while
changing model scale. This reduces model-family and prompt-format differences,
although parameter count is not the only changed model characteristic. Its
Apache-2.0 license, model card, pinned tree, two shard sizes, and remote LFS
SHA-256 values are recorded in
[`model_candidate.json`](../AIpostdoc/results/aipostdoc_real_project_benchmark_2026-12-16/model_candidate.json).
The two files total 4,683,073,632 bytes (4.361 GiB). Their expected SHA-256
values are `dfce12e3862a5283ccfb88221b48480e58745165de856439950d0f22590580db`
and `539cf93f78e887edea1c04e2d7d8cdaca9d01dae9c9025bcb8accbe29df3d72a`.
The user approved the public download and bounded CPU comparison on
2026-12-16. The model card requires merging the two source shards with
`llama-gguf-split` before model loading. At preflight, no merge utility was
installed. The user previously authorized tool downloads and installations
for this 22-hour program. Build only the `llama-gguf-split` target in an
ignored run-directory checkout, without installing it system-wide or changing
the Python environment. Pin it to llama.cpp commit
`4227c9be4268ac844921b90f31595f81236bd317`, the submodule revision recorded by
the installed `llama-cpp-python` 0.3.16 release. Preserve the release tag,
submodule pointer, utility CMake target, build command, merge command, and
merged-file digest in local source and model-preparation records. Do not pass
the first shard to the runtime as if it were a complete model.

The source check used the public submodule record at
`https://api.github.com/repos/abetlen/llama-cpp-python/contents/vendor/llama.cpp?ref=v0.3.16`,
the pinned upstream `tools/CMakeLists.txt`, and
`tools/gguf-split/CMakeLists.txt`. The latter defines the target as
`llama-gguf-split`. This verifies the planned utility and revision before any
build.

The comparison uses the same source-pinned inputs, tool outputs, ChatML format,
JSON response schema, greedy decoding, 4096-token context, 512-token output
limit, six CPU threads, and hidden GPU devices as the 1.5B baseline. The main
planned change is model weights and scale. After a permitted merge step, the
runner will verify the merged model digest and each original shard digest.
First run `RA01-B` once in each condition as a two-completion compatibility
and timing probe. If the merged model loads, both outputs finish normally, and
measured time supports all 30 completions within the two-hour cap, run the full
comparison with the same `bank-05` tool outputs. The probe task is a visible
development case and will be rerun in the full pass. The result remains
descriptive and does not establish a general model ranking or state-of-the-art
coverage.

The inspected `Qwen3-4B-GGUF` source captures remain an alternative. It is not
selected because its model card recommends its embedded Jinja template and
discusses non-greedy decoding in thinking mode, adding protocol changes to this
comparison. Do not use paid endpoints, credentials, uploads, or GPU execution.

A single-file fallback is `Qwen/Qwen2.5-3B-Instruct-GGUF` at pinned revision
`7dabda4d13d513e3e842b20f0d435c732f172cbe`. Its Q4_K_M file is 2,104,932,768
bytes, carries remote SHA-256
`626b4a6678b86442240e33df819e00132d3ba7dddfe1cdc4fbb18e0a9615c62d`, and uses
the same Qwen2.5/ChatML family as the baseline. The captured Qwen Research
License Agreement permits non-commercial research and evaluation and allows
redistribution subject to its notice and license-copy terms. Its single-file
format avoids a merge-tool build and reduces the download to about 2.1 GB. It
is a smaller scale step than the selected 7B model. The model has not been
selected or downloaded. If the user chooses this fallback, verify its exact
file digest and run the same `RA01-B` compatibility probe before the full
comparison.

## Defaults and assumption audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Existing Qwen2.5 1.5B Q4_K_M | Prior measured model and digest | Continuity with the earlier screen | Capacity or quantization may dominate errors | Preserve the old seven-pair result as historical control; check model digest | Baseline only |
| Sixteen source-grounded cases | Eight families across four local repositories | Small enough for source audit and matched tool conditions | Difficulty and source-domain imbalance | Report family and project results separately | Development design, not statistical sample |
| One plain prompt plus one tool-assisted prompt on each tool-assigned case | Planned paired intervention | Isolates the added output from a named tool | Tool output may add answer content directly | Compare exact prompt bytes and score contribution by required source fact | Development comparison |
| 512 generated tokens | Hypothesis prompted by 8/38 checklist truncations at 320 tokens | Adds output margin for short explanations | May still truncate or reward verbosity | Record finish reason and audit every truncated task | Unreviewed candidate limit |
| 4096-token context | Twice the earlier 2048-token setting | Intended to fit source evidence and one tool record | Increased context may change generation behavior | Record exact input tokens and run one longest-task smoke first | Unreviewed comparison setting |
| One generation per task and condition | Bounded deterministic screen | Keeps the first comparison small | No estimate of run-to-run variability | Treat differences as descriptive | Convenience choice |
| Six CPU threads | Existing local machine configuration | Matches the available runner and avoids GPU | Contention changes runtime | Record CPU model, allocated threads, and elapsed time | Convenience setting |
| One source reviewer initially | Available authoring arrangement | Supports focused construction and repair | Reviewer may share a source interpretation error | Preserve exact source anchors; no generalized claim without independent reader | Development-only |
| Qwen2.5-7B Q4_K_M as a larger candidate | Official Qwen GGUF repository pinned at the recorded revision | Keeps baseline model family, instruction tuning, quantization, and ChatML format while increasing model size | A matching merge utility needs a local CMake build; runtime, memory, or model behavior may invalidate comparison or exceed the CPU window | Build the pinned utility in ignored runs, verify both shards, merge, then time one task in each condition | Utility built, model verified and merged, compatibility probe and matched comparison completed |
| Qwen2.5-3B Q4_K_M as a single-file alternative | Official repository metadata and captured Qwen Research License Agreement at the pinned revision | Keeps the baseline family, quantization, and ChatML format without a merge step | Smaller size change provides a narrower capacity contrast; license limits use to non-commercial research and evaluation | Requires a separate model choice if the selected 7B route is blocked | Documented, unselected alternative |

## Skeptical preflight

The previous seven-pair bank is the wrong baseline for broad transfer because
its constructed passages were visible during tool and prompt selection. Keep
it as a historical control and build new tasks from actual committed project
files. A model score is a proxy for the research workflow. It is not a
promotion criterion for scientific correctness or PI-supervision reduction.
The first bank is still small and selected for inspectability, so the result
cannot rank tools generally. Missing required facts, reversed arithmetic,
unsupported source claims, wrong revision attribution, or lost objections are
hard task-level failures. Runtime, response length, and retrieval rank explain
those failures but cannot overrule them.

Repository-state mismatch is a material risk. The selected snapshots are pinned
to Git commits, while three repositories have additional local edits. The task
builder must read the committed objects explicitly, record current commit and
dirty status, and verify source hashes before inference. Licenses must be
checked before task text or third-party source code is copied into this
repository. The user has authorized one pinned 4.68 GB public download, a
bounded CPU probe, and tool installations within this program. The model card
requires merging both shards. Build the matching upstream utility at the pinned
runtime submodule revision under ignored `runs/`, then verify both shard hashes,
the merge command, and merged-file digest before inference. This build adds no
system or Python package. The same bank-05 inputs and tool outputs go to both
model sizes. If the build or two-task probe fails or exceeds its ten-minute
cap, preserve the baseline and stop the larger-model branch as technically
blocked.

**Skeptical audit.** The prior synthetic bank is not the baseline for transfer.
Use four committed source snapshots and keep the task key outside inference.
The source tests are implementation evidence, not proof that the scientific
method is correct. The BayesFilter task is interpretive and arithmetic only.
The DynareMCP task exercises translation diagnostics only. No HMC posterior,
Dynare solve, or GPU experiment is part of this study. The optional
`include_dynare_json` call uses the pinned source's `onlyjson json=compute`
mode for a small fixture. It requests preprocessing evidence and does not call
the DynareMCP `run_model` operation or launch a solve or simulation command. If
that external parser is unavailable, the translation result remains recorded
with the parser limitation. The
MathDevMCP route
checks the stated algebra only and cannot certify the BayesFilter implementation.
The ResearchAssistant source-claim checker identifies source wording, while a
human still checks the inference. Checkpoint restoration shows state recovery,
not editorial validity. One reviewer can make the same error as the model, so
all answer keys retain source anchors and remain development material.

**Refresh audit** The 1.5B model on the same bank-05 prompts and tool outputs
is the comparator for the 7B candidate. This tests scale within one Qwen2.5
family and fixed local runtime. It is not the strongest available model or a
retrieval baseline. The answer criterion remains source-supported decisions,
while prompt fit, JSON validity, and speed are diagnostics. The 7B probe checks
loading and whether the full run fits its declared two-hour cap. One visible
bank, one generation per task, and one reviewer permit case-level observations
only. The main execution risk is that the merged model may not load or may run
too slowly. The two-answer probe checks both before the full comparison. The
utility commit and CMake target have been checked against the v0.3.16 submodule
pointer. On 2026-12-16, the probe finished normally on `RA01-B` in 85.203
seconds model-only and 130.751 seconds with the tool output. A deliberately
conservative projection applying the slower completion time to all 30 answers
is 65.4 minutes, within the two-hour cap. This projection is a runtime
feasibility check, not a prediction guarantee. The full run keeps one shared
two-hour deadline and records incomplete outputs if it expires. These checks
support execution of the bounded comparison and do not support a model
ranking.

The execution preflight found that DynareMCP and ResearchAssistant have local
changes in the package code, so their current imports would not represent the
pinned tasks. The collector must use their exact Git commits in temporary
source trees. It must verify the built input hash and every task prompt hash,
and the model-plus-tool prompt must append only the tool output. Tool names,
request hashes, and source commit metadata remain in sidecar records and model
run outputs, outside the prompt. The 128-token context reserve is a
convenience-chosen margin for chat formatting and must be reported as such.

The baseline Qwen comparison is capped at 30 completions and 30 wall-clock
minutes across both conditions. Use one shared absolute stop time for the two
model invocations so they consume a single budget.
The larger-model probe uses two completions and has a 10-minute cap. A full
larger-model run uses the same 30 inputs and has a two-hour cap. The local tool
calls and scoring have a 30-minute cap. The campaign has a 22-hour wall-clock
stop. These are convenience budgets chosen to bound this first screen. Stop
when a cap is reached and preserve incomplete runs. The sequential wall-clock
caps sum to three hours and ten minutes, with one model size beyond the cached
baseline. No Python package environment or system installation is changed.
Build only the pinned merge utility under ignored `runs/` if needed. Download
one selected pinned candidate, capped at the 4.68 GB 7B release. The larger-model probe uses
`RA01-B` in both conditions. The full 30-completion run is contingent on the
probe and must fit its two-hour cap. The user-authorized window ends at
2026-12-17 01:20 Asia/Shanghai.

## Execution phases

1. **Source triage.** Verify every full Git commit, source hash, current dirty
   status, project instructions, and license status. Read task sources from
   the pinned Git objects, never from dirty checkouts.
2. **Task construction.** Build eight pairs and sixteen cases. Keep keys in a
   separate file. Generate source excerpts only under a new ignored run path.
3. **Bank audit.** Verify each source line range and hash, task/key separation,
   pair differences, expected answers, source citations, and maximum prompt
   length. Reject any case whose answer depends on facts outside its visible
   evidence.
4. **Tool evidence.** Run the named CPU-only tool for each task family and
   save requests and outputs. Verify that each tool output corresponds to the
   pinned source. Do not run HMC, posterior, GPU, or Dynare solver campaigns.
5. **Cached-model baseline.** Run one model-only answer for all sixteen cases
   and one tool-assisted answer for each of the fourteen tool-assigned cases.
   Check the longest prompt first, then execute within the 30-minute model cap.
6. **Larger-model gate.** Build `llama-gguf-split` from pinned llama.cpp
   revision `4227c9be4268ac844921b90f31595f81236bd317` into an ignored run
   directory. Download both pinned Qwen2.5-7B shards there and verify their
   sizes and SHA-256 values against the captured official metadata. Merge them
   with the built utility and hash the complete model. Probe `RA01-B` once in
   each condition with CUDA hidden. Proceed to the full 30-completion
   comparison only if the model loads, both replies finish normally, and the
   measured runtime supports completion within two hours. Keep the exact
   `bank-05` inputs and tool outputs used by the 1.5B baseline. If the 7B
   route fails technically, record the blocker and stop this model branch. Do
   not switch to the unselected 3B model inside this campaign.
7. **Review and decision.** Score every critical answer against source lines,
   classify hard failures separately from descriptive differences, report by
   project and tool route, and state what remains untested.

## Result requirements and next decision

The result record includes a task-level decision table with primary criterion,
veto status, uncertainty, next justified action, and what is not being
concluded. A stochastic ranking was not planned. Each task received one
completion and was reviewed once, so model outcomes remain descriptive. Do not
call a larger model better from aggregate counts alone.

The planned claim-linked evidence test compared the existing envelope with raw
tool JSON after repairing case-label leakage. It yielded eleven intact pairs,
one corrected next action, and no statistically supported ranking. Its detailed
review is in the envelope result below. This work does not establish
AI-PostDoc capability or product acceptance.

## Claim-linked evidence follow-up

The repaired comparison used the same fourteen bank-05 tasks and tool results
in both arms. The final prompt renderer removed case labels from both arms.
The raw arm completed fourteen tasks. The envelope arm stopped after eleven at
its 2,460-second cap. Only the eleven intact pairs were scored. The envelope
corrected one next-action error on `DM02-B`, while both conditions retained the
same incorrect file-match conclusion on `AP01-A`. The results remain
descriptive, with no statistically supported method ranking. The complete
task table and pointer audit are in
`docs/AIpostdoc/results/aipostdoc_tool_evidence_2026-12-16_result.md`.

The next discriminating development test needs a new task bank built from
source cases not used in this comparison. It should test actual sequential or
complementary tool use, since the current envelope only reorganizes one
preassigned tool result per task. Keep the current envelope as a candidate
baseline, include raw tool output as its comparator, and preserve source-based
review. No custom integration should be promoted from the current eleven pairs.
