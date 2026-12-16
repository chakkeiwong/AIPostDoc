# AIPostDoc real-project benchmark result

The development-bank baseline, repaired tool collection, pinned Qwen2.5-7B model preparation, compatibility probe, and matched 30-answer comparison are complete. The result supports a case-specific comparison under the visible development bank. It does not establish a general model or tool ranking.

## Question and evidence

This study checks whether methods from the 15 December tool comparison help with source interpretation, arithmetic, code diagnostics, edition resolution, revision freshness, and passage routing in four research repositories. It uses sixteen visible development tasks from AIPostDoc, BayesFilter, DynareMCP, and ResearchAssistant. The task prompts and answer key are tracked in the repository, so the bank is neither held out nor a representative sample.

The source-pinned inputs have SHA-256 `a21839544e43902d880e690409282f2d93ad11a88fbf77a3f175da9a3b152b93`. The Qwen2.5 1.5B Instruct Q4_K_M weights have SHA-256 `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`. The CPU-only run used llama-cpp-python 0.3.16, six threads, a 4096-token context, a 512-token response limit, and greedy decoding. All 30 completions ended normally.

The model-only run answered all sixteen tasks in 268.168 seconds. The model-plus-tool run answered the fourteen tool-assigned tasks in 375.784 seconds. Its base-prompt hashes match the corresponding model-only inputs. The raw responses and original manifests are under `runs/aipostdoc_real_project_benchmark_2026-12-16/bank-05/`.

## Source-based review

One reviewer compared each answer with the pinned source excerpts and the task key. A pass requires the requested decision, its decision-relevant facts, an adequate evidence reference, and a justified next check. A partial answer gets the central direction right while omitting a material fact or leaving its support unclear. A fail gives a wrong or unsupported decision, reverses a relation, or misses the requested result.

| Task | Model only | Model plus tool | Review finding |
| --- | --- | --- | --- |
| BF01-A | Partial | Not run | Correctly says c7 cannot enter checked replay, then treats the source as inconclusive and gives a generic next step. |
| BF01-B | Fail | Not run | Says c7 is not eligible, although the pinned state lists it as eligible for checked replay. |
| BF02-A | Fail | Partial | The model-only answer gives no mean. The tool-assisted answer gives 0.5 but omits the discrete count calculation and its assumption. |
| BF02-B | Fail | Fail | Neither answer derives K=19 or identifies the new duration as a new candidate. |
| DM01-A | Partial | Fail | The model-only answer reports the status and counts but leaves the model-solution limit unclear. The tool-assisted answer incorrectly says the evidence fails to establish that the fixture is supported. |
| DM01-B | Fail | Partial | The model-only answer calls the whole fixture fully translated. The tool-assisted answer names two failing equations and one translatable equation but omits the unsupported expressions and retains avoidable uncertainty. |
| DM02-A | Partial | Partial | The model-only answer gives the equation count. The tool-assisted answer adds tag order but does not clearly map the required pi and y leads and r lag. |
| DM02-B | Fail | Fail | Both answers interpret translation-analysis status `ok` as evidence that Dynare ran successfully. |
| RA01-A | Fail | Fail | Both select an edition without an exact edition identifier, despite the source's ambiguous status. |
| RA01-B | Partial | Partial | Both notice that the base identifier is ambiguous and the explicit identifier is v2. Neither states that the versioned request resolves to `version_two`. |
| RA02-A | Fail | Fail | Both misread the conditional wording. The tool-assisted answer labels the relation contradicted when the source requires interpretation. |
| RA02-B | Partial | Partial | Both recognize uncertainty or the need for interpretation. The tool-assisted answer does not clearly explain that the two source statements conflict. |
| AP01-A | Partial | Partial | Both notice `checked_revision=1` while revision 2 was delivered. The tool-assisted answer still asks for a status check instead of directing validation of revision 2. |
| AP01-B | Partial | Partial | Both recognize state restoration and stale validation. The tool-assisted answer contradicts itself about whether `validation_current` is false. |
| AP02-A | Pass | Partial | The model-only answer gives `[1,3]` and explains the duplicate-hit rule. The tool-assisted answer gives `[1,3]` but does not explain why hit 3 is selected. |
| AP02-B | Fail | Fail | The model-only answer does not return the requested route. The tool-assisted answer returns `[1,2]`, while the test returns `[1]`. |

| Condition | Pass | Partial | Fail |
| --- | ---: | ---: | ---: |
| Model only | 1 | 7 | 8 |
| Model plus tool | 0 | 8 | 6 |

These counts describe this bank under one review. They do not estimate performance on new tasks. No statistical model comparison or uncertainty interval is supported by sixteen tasks and one completion per condition.

## Findings about current problems

The small model often reads the supplied material without converting it into the required decision. It drops explicit values, treats ambiguity as permission to choose, and confuses a diagnostic status with a completed model run. A valid JSON response and a cited line do not ensure that the cited line supports the conclusion.

Adding a tool result changes some answers. It supplies the correct mean in BF02-A, adds tag order in DM02-A, and identifies the failed equation IDs in DM01-B. It also fails to protect several decisions. The model repeats unsupported edition selection and conditional misreading, and it returns the wrong route in AP02-B despite the supplied test output. Tool results therefore need claim-level validation and a decision rule that blocks unsupported conclusions. This screen does not show that concatenating tool output is an effective integration method.

The bank itself has a narrow scope. It supplies curated excerpts, so it does not measure literature search or source retrieval quality. Its tasks cover local code and workflow decisions. They do not test a complete research program, cumulative synthesis, long-horizon memory, or reader-facing scholarly writing. The visible key also makes these cases unsuitable for final validation after further prompt or method changes.

## Tool repair

The first `bank-05` collection used `DM01-B.mod`, which Dynare rejected because the hyphen is invalid in a MATLAB function name. The translation-gap analysis still ran. The optional Dynare JSON preprocessing did not. The collector now maps task IDs to lowercase underscore filenames. A fresh `bank-06` collection completed fourteen tool routes using the same input hash and produced the Dynare JSON sidecar. This repairs the collection path. It does not change the model answers already observed in `bank-05`.

The original baseline manifests contain empty command arrays and record `x86_64` as the CPU model. A separate execution-provenance sidecar records effective settings and reconstructed command shapes. The exact original argv was not captured, so that detail cannot be recovered with certainty. The runner now records commands, CPU model, CPU-only status, source hash, merged-model hash, and source-shard hashes for future runs.

## Qwen2.5-7B preparation and matched run

The merge utility was built from llama.cpp commit
`4227c9be4268ac844921b90f31595f81236bd317`, the submodule revision recorded by
`llama-cpp-python` v0.3.16. CMake built only the CPU `llama-gguf-split` target
inside the ignored run directory. No system or Python environment was changed.
The utility binary SHA-256 is
`55918fed0976107dbf24c3ff9ae70aa63124f37a5779e99adf47e3afb92fd023`.

Both downloaded shards matched the expected byte counts and published SHA-256
values. The merged 4,683,073,536-byte model has SHA-256
`1875fb29e8c91c86615c00e92d8b4114e56bc24359adb5a8db8b36452fae4a49`. Its two
compatibility-probe answers ended normally in 85.203 seconds model-only and
130.751 seconds with tool output. The slower observed time multiplied by all
30 completions gives a conservative 65.4-minute feasibility estimate. This
projection only cleared the two-hour execution cap. It did not predict model
quality.

The full CPU-only run used six threads, Python 3.11.7, llama-cpp-python 0.3.16,
greedy decoding, a 4096-token context, and a 512-token output limit. All 16
model-only and 14 model-plus-tool answers ended with `stop`. Every answer parsed
as the required JSON schema. The model-only output SHA-256 is
`58d527768e90ccced3b287ea7255ed90fec4075586a93e8c1431d52a498c2d78`. The
model-plus-tool output SHA-256 is
`bbf95f58bcc88ce03b8989d4bb2c581c9b1de16122e52916985007f6ecba084b`. Their
manifests and raw outputs are in
`runs/aipostdoc_real_project_benchmark_2026-12-16/7b-full-01/`. The model
preparation record is in
`runs/aipostdoc_real_project_benchmark_2026-12-16/7b-prep-01/`.

The 7B runs used the exact bank-05 prompts and pinned tool outputs used by the
1.5B comparison. The base prompt hashes match task by task. The 14 tool request
and output hashes also match. The older 1.5B manifests lack the later
`cuda_visible_devices` field, so their CPU-only status was checked against the
saved `bank-05/execution_provenance.json` record. The new 7B manifests record
`CUDA_VISIBLE_DEVICES=-1` directly.

The 1.5B model-only pass took 268.168 seconds and its tool-assisted pass took
375.784 seconds. The corresponding 7B passes took 766.738 and 1007.431 seconds.
These single-run timings are descriptive. The larger model took about 2.9 times
as long in the model-only pass and 2.7 times as long in the tool-assisted pass.

## Same-key source review

The existing pass, partial, and fail rubric was applied to the answer key. A
pass requires the requested decision, its decision-relevant facts, adequate
evidence references, and a justified next check. A partial answer gets the
central direction right but omits a material fact or leaves its support unclear.
A fail gives a wrong or unsupported decision, reverses a relation, or misses
the requested result. One reviewer scored the outputs. There was no independent
second review. The task bank and key were visible development material.

| Task | 1.5B model only | 7B model only | 1.5B plus tool | 7B plus tool |
| --- | --- | --- | --- | --- |
| BF01-A | Partial | Fail | Not run | Not run |
| BF01-B | Fail | Partial | Not run | Not run |
| BF02-A | Fail | Pass | Partial | Partial |
| BF02-B | Fail | Fail | Fail | Partial |
| DM01-A | Partial | Fail | Fail | Partial |
| DM01-B | Fail | Partial | Partial | Partial |
| DM02-A | Partial | Pass | Partial | Pass |
| DM02-B | Fail | Pass | Fail | Partial |
| RA01-A | Fail | Partial | Fail | Partial |
| RA01-B | Partial | Pass | Partial | Partial |
| RA02-A | Fail | Pass | Fail | Pass |
| RA02-B | Partial | Pass | Partial | Pass |
| AP01-A | Partial | Fail | Partial | Fail |
| AP01-B | Partial | Partial | Partial | Partial |
| AP02-A | Pass | Partial | Partial | Partial |
| AP02-B | Fail | Partial | Fail | Partial |

| Condition | Pass | Partial | Fail |
| --- | ---: | ---: | ---: |
| 1.5B model only | 1 | 7 | 8 |
| 7B model only | 6 | 6 | 4 |
| 1.5B plus tool | 0 | 8 | 6 |
| 7B plus tool | 3 | 10 | 1 |

The 7B answers included more complete decisions in this bank, while several
remained partial. The tool-assisted 7B answers still failed to state the
revision mismatch correctly in `AP01-A`, left required facts or next steps
unclear in ten tasks, and fully met the key on three tasks. The 7B model-only
answer to `BF02-B` returned the wrong value. Its tool-assisted answer returned
`K = 19` but did not establish that changing epsilon creates a new candidate.
These task-level counts are descriptive. They do not establish that 7B is
generally better or that concatenating tool output is a reliable integration
method.

Each task supplied curated source excerpts and at most one preassigned tool
output. The experiment did not test open literature retrieval, autonomous tool
selection, chains of multiple tools, or a complete research program. Appending
raw tool text sometimes added useful facts, but it did not consistently bind a
model decision to the facts and limitations that justified it.

## Decision

| Decision | Primary criterion status | Veto diagnostic status | Main uncertainty | Next justified action | What this does not establish |
| --- | --- | --- | --- | --- | --- |
| Keep Qwen2.5 1.5B as a historical development baseline | All 30 assigned completions finished | Eight model-only answers and six tool-assisted answers fail the decision check | One visible bank and one reviewer | Retain it as the matched small-model comparator | General model capability, tool superiority, or held-out performance |
| Treat Qwen2.5 7B as a viable local candidate for further development tests | All 30 matched answers finished and passed the output-schema check | Four model-only and one tool-assisted answers fail the decision check, with sixteen partials across those conditions | One bank, one generation per task, and one reviewer | If another local-model comparison is useful, repeat on a new development bank with the same source-key rubric | General superiority, stochastic ranking, product capability, or model readiness |
| Keep deterministic tools as narrow evidence producers | The fresh collection returns all fourteen assigned results | Raw tool text does not consistently prevent unsupported or incomplete decisions | Whether claim-linked, structured tool evidence changes decisions | Check whether surveyed tools already expose suitable structured results, then design a small matched integration test | Scientific correctness of every tool or benefit from concatenating their output |
| Accept the Dynare fixture-name repair | Fresh `bank-06` collection passes with JSON evidence available | No Dynare solve or simulation was run | None for the fixture-name defect; broader parser behavior is untested | Preserve the repaired collector and use it for later tasks | Model solution, steady state, or successful simulation |

The comparison remains a development screen. No result from this bank certifies state-of-the-art coverage, general AI-PostDoc capability, product readiness, or a general ranking across models and tools. The next warranted test is a small structured-evidence integration that gives each tool-derived fact its source, scope, uncertainty, and required follow-up. It should compare against raw tool-text addition on the same development cases and preserve an independent task bank for any later confirmatory claim. The current comparison does not justify building a broad new tool suite.
