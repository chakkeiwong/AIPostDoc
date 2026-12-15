# AIPostDoc real-project development bank

This bank has sixteen visible development cases from four committed research
repositories. The answer key is tracked separately and is never read by the
model runner. Task inputs contain each question and the source excerpts needed
to answer it. Generated excerpts, tool fixtures, requests, results, and model
inputs belong under the ignored `runs/` directory.

The [master program](../../docs/plans/aipostdoc_real_project_benchmark_2026-12-16.md)
defines the question, tool conditions, evidence contract, compute limits, and
non-claims. No result from this bank estimates held-out performance or overall
AI Junior PI capability.

## Build the source-pinned bank

Run from the repository root. Choose a new ignored run directory for each
attempt. The builder reads the named Git objects, verifies full-file hashes and
line ranges, records dirty status for each checkout, and refuses to overwrite
an existing run.

```bash
python3 tests/project_benchmark/build_bank.py \
  --work runs/aipostdoc_real_project_benchmark_2026-12-16/bank-05
```

The builder reads the answer key only to validate that all cases have source
anchors. It writes the key path and hash to the manifest, not the key contents
or key file. This bank remains visible development material. `bank-04` is a
preserved preflight attempt. Continue with a new unused run number for later
retries.

## Collect the preassigned tool outputs

The collector executes DynareMCP and ResearchAssistant from temporary source
trees created from their pinned commits. It checks the local AIPostDoc source
files against the pinned revision. The temporary code trees are deleted when
the collector exits. It makes local test fixtures and Dynare analysis files
under the ignored run directory. It installs no packages.

MathDevMCP is called through the configured MCP tool. Save its two successful
responses as JSONL in `mathdev-tool-outputs.jsonl`, including `id`, `tool`,
`request`, `request_sha256`, `source_commits`, `tool_code`, `elapsed_seconds`,
`raw_result`, `output`, and `output_sha256`. The collector verifies both
request and output hashes, then writes the matched fourteen-row
`tool-outputs.jsonl`.

```bash
runs/reuse_2026_12_15/replay-clean-02/envs/local/bin/python \
  tests/project_benchmark/collect_tool_outputs.py \
  --work runs/aipostdoc_real_project_benchmark_2026-12-16/bank-05 \
  --mathdev-results runs/aipostdoc_real_project_benchmark_2026-12-16/bank-05/mathdev-tool-outputs.jsonl
```

The Dynare prompt receives a compact projection of the analyzer result. The
sidecar retains the complete result with its own hash, so prompt size does not
discard the raw diagnostic evidence.

## Run the cached model

The Qwen model and `llama-cpp-python` environment from the 15 December study
are already cached under `runs/reuse_2026_12_15/replay-clean-02/`. The model
SHA-256 is recorded in the master program. The model runner accepts only the
audited sixteen-case input file and does not load the answer key.

```bash
export CUDA_VISIBLE_DEVICES=-1
runs/reuse_2026_12_15/replay-clean-02/envs/local/bin/python \
  tests/project_benchmark/run_model.py \
  --work runs/aipostdoc_real_project_benchmark_2026-12-16/bank-05 \
  --model runs/reuse_2026_12_15/replay-clean-02/models/qwen.gguf \
  --model-name qwen2.5-1.5b-instruct-q4_k_m \
  --model-sha256 6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e \
  --condition model_only \
  --output runs/aipostdoc_real_project_benchmark_2026-12-16/bank-05/qwen-model-only.jsonl \
  --preflight-only \
  --until 2026-12-17T01:20:00+08:00
```

Run this preflight once for `model_only` and again for `model_plus_tool`, adding
`--tool-outputs .../bank-05/tool-outputs.jsonl` to the second command. It loads
the model and checks every complete prompt without generating a reply. If all
prompts fit, run both conditions with their respective output files and one
shared `--until` value no more than 30 minutes after the first model call and
before the campaign deadline. Both conditions receive identical questions and
source excerpts. The only added prompt content in the second condition is the
preassigned tool output. Route names, request hashes, and commit metadata stay
in sidecars.

Every reply is one greedy completion with at most 512 generated tokens. The
runner verifies the bank and prompt hashes, records exact prompt hashes,
context/token settings, finish reasons, token counts, and elapsed time. A
`length` finish reason is an incomplete answer. Review every substantive answer
against `answer_key.jsonl` and the exact pinned source excerpts.

For a split GGUF model, first verify the source shards and merge them with the
upstream utility specified by that model's card. Point `--model` at the merged
file and pass each original shard with `--source-shard PATH SHA256`. The runner
verifies the merged-model digest and every source-shard digest. Use
`--task-id RA01-B` to run the declared probe in each condition. The full bank
run omits `--task-id` and reuses the same pinned inputs and tool outputs for
model-size comparisons.

## Tool and source boundaries

- BayesFilter tasks use documentation and arithmetic. They do not launch HMC,
  GPU, or posterior validation.
- DynareMCP tasks exercise the translation-gap diagnostic. One bounded
  `onlyjson json=compute` call may ask Dynare to emit parser/preprocessing
  evidence. It does not run a Dynare solve or simulation.
- ResearchAssistant tasks exercise edition resolution and source-claim
  handling on local fixtures.
- AIPostDoc tasks exercise checkpoint freshness and hit routing. State recovery
  does not validate a manuscript revision.
- MathDevMCP checks the finite arithmetic stated in the two BayesFilter
  duration tasks. Its source code and fixtures are not copied into this
  repository.

Repository license status is recorded in `sources.json`. Since most selected
repositories have no explicit license in the pinned snapshot, the builder
materializes excerpts only in ignored local runs and the tracked bank retains
paths, line numbers, hashes, and short independently written task text.
