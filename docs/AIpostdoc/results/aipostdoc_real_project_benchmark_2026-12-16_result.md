# AIPostDoc real-project benchmark result

The development-bank baseline and repaired tool collection are complete. The larger-model download and CPU probe are approved. They are paused at the required GGUF merge step because no merge utility is installed.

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

## Decision

| Decision | Primary criterion status | Veto diagnostic status | Main uncertainty | Next justified action | What this does not establish |
| --- | --- | --- | --- | --- | --- |
| Keep Qwen2.5 1.5B as a development baseline | Reproducible across all 30 assigned completions | Eight model-only answers and six tool-assisted answers fail the decision check | One visible bank and one reviewer | Resolve the 7B merge-tool path or select the single-file 3B fallback, then run the matched probe | General model capability, tool superiority, or held-out performance |
| Keep deterministic tools as evidence producers | The fresh collection returns all fourteen assigned results | The model still makes unsupported or reversed decisions after tool output is added | Whether structured, claim-linked tool results change decisions | Resolve the model-selection question, run the approved matched probe, then decide if integration redesign is justified | Scientific correctness of the tools or benefit from concatenating their output |
| Accept the Dynare fixture-name repair | Fresh `bank-06` collection passes with JSON evidence available | No Dynare solve or simulation was run | None for the fixture-name defect; broader parser behavior is untested | Preserve the repaired collector and use it for later tasks | Model solution, steady state, or successful simulation |

The larger-model candidate is Qwen2.5-7B-Instruct Q4_K_M at pinned revision `bb5d59e06d9551d752d08b292a50eb208b07ab1f`. The user approved the 4.68 GB public download and bounded CPU probe. The official model card says its two shards must be merged before loading. Local inspection found no `llama-gguf-split` utility or GGUF Python package. The 7B weights have not been downloaded while the merge method is unresolved. A single-file fallback is Qwen2.5-3B-Instruct Q4_K_M at pinned revision `7dabda4d13d513e3e842b20f0d435c732f172cbe`. It uses the Qwen2.5/ChatML family and has a 2.105 GB file. Its official Qwen Research License Agreement permits non-commercial research and evaluation. The license and pinned repository metadata are captured beside the 7B candidate record. This fallback has not been selected or downloaded. The pending choice is to build the upstream merge utility in an ignored run directory for the 7B candidate, or proceed with the 3B single-file candidate. After resolving the choice, verify the selected model digest, load the complete model, and run `RA01-B` once in each condition. A full 30-completion comparison proceeds only if the probe finishes normally and measured timing fits the two-hour cap. The selected model will receive the exact `bank-05` inputs and tool outputs to preserve the matched comparison.

The comparison remains a development screen. No result from this bank will certify state-of-the-art coverage, general AI-PostDoc capability, product readiness, or a ranking across models and tools.
