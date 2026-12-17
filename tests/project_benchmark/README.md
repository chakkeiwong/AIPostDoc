# AIPostDoc real-project development banks

The original bank has sixteen visible development cases from four committed research
repositories. The answer key is tracked separately and is never read by the
model runner. Task inputs contain each question and the source excerpts needed
to answer it. Generated excerpts, tool fixtures, requests, results, and model
inputs belong under the ignored `runs/` directory.

The [project comparison](../../docs/plans/aipostdoc_real_project_benchmark_2026-12-16.md)
defines the question, tool conditions, evidence contract, compute limits, and
non-claims. No result from this bank estimates held-out performance or overall
AI Junior PI capability.

## Separate finding evidence from using it

The [four-claim bank](banks/ra_source_use_2026-12-16/) asks whether a paper
contradicts a claim or supports it under a specific condition. For example,
does the state-space forecaster have to impute a missing observation?
Read [the claims](banks/ra_source_use_2026-12-16/tasks.jsonl) before
[the key](banks/ra_source_use_2026-12-16/answer_key.jsonl).
The [review](../../docs/AIpostdoc/results/aipostdoc_source_use_2026-12-17_result.md)
compares the same question after search, after two more ResearchAssistant
calls, and with the relevant PDF passages supplied directly.

The first command exercises offline controls on a fresh checkout with
pytest. The second checks a **local saved run** with Poppler. The PDFs,
index, raw prompts and model replies stay under ignored `runs/`.

```bash
CUDA_VISIBLE_DEVICES=-1 python3 -B -m pytest -q tests/project_benchmark/test_ra_source_use.py
python3 -B tests/reuse/program/campaign.py source-use runs/aipostdoc_source_use_2026-12-17
```

See the [campaign instructions](../reuse/program/README.md#check-whether-the-answer-uses-a-paper)
for a fresh repeat and the [experiment plan](../../docs/plans/aipostdoc_source_use_2026-12-16.md)
for the source review and scoring rules. The original runner's `verify`
command can also inspect a saved pilot or a partial final stage. Only the
full run enters the comparison.

## Review a claim against a paper

The [second bank](banks/ra_sequential_2026-12-16/) has 15 visible questions
on five PDFs. It compares the first ResearchAssistant search result with
that same result plus a passage lookup and claim check on the returned
paper ID. The researcher supplied each query. The [master program](../../docs/plans/aipostdoc_reuse_master_2026-12-15.md)
links the studies. See the [source review and commands](../../docs/plans/aipostdoc_sequential_researchassistant_chain_2026-12-16.md)
and [paired results](../../docs/AIpostdoc/results/aipostdoc_sequential_ra_chain_2026-12-16_result.md).

To check the saved comparison locally, use the following commands from the
AIPostDoc root with Poppler and Python 3.11 or later. Verification reads
the saved library, checks the requests, PDF page offsets, key quotations,
prompt digests and answers, and reports how many pairs are intact. It uses
no inference. The ignored run files are required.

```bash
work=runs/aipostdoc_sequential_ra_chain_2026-12-16
CUDA_VISIBLE_DEVICES=-1 python3 tests/project_benchmark/ra_chain.py verify \
  "$work/inputs-02" "$work/full-01"
CUDA_VISIBLE_DEVICES=-1 python3 -m pytest -q tests/project_benchmark
```

For a fresh collection, `ra_chain.py collect` expects the pinned Git
objects in the sibling ResearchAssistant checkout and its existing MCP
environment. It extracts the code, configuration and PDFs into a new run
directory and indexes only those copies. The separate `ra_read_options.py`
diagnostic checks three hits and neighboring text with the original queries.
Its `coverage.json` reports zero-based quote indices, the first tool to
return each quote, and token counts. Read the passages to judge what they
support. Exact matches can miss a decisive equivalent passage.

The recorded generation commands were bounded by the dated campaign.
Use the saved full run for review. The pilot is a separate feasibility check.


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

## Reproduce the reuse closure checks

The [master program](../../docs/plans/aipostdoc_reuse_master_2026-12-15.md)
tracks the current question. The
[closure plan](../../docs/plans/aipostdoc_reuse_closure_2026-12-17.md)
sets the source, inference and time limits. Use the campaign entry point
with the existing cache. Its default is offline archive replay.

    campaign=tests/reuse/program/campaign.py
    work=runs/aipostdoc_reuse_closure_2026-12-17
    cache=runs/reuse_2026_12_15/replay-clean-02
    python3 -B "$campaign" claim-pairs
    python3 -B "$campaign" claim-pairs "$work"
    python3 -B "$campaign" claim-pairs "$work" --stage consistency --cache "$cache"

Only the last command writes a new timestamped diagnostic. The original
generation stages below require a fresh output directory and the dated
study conditions. The completed archive is for replay.

    work=runs/fresh_claim_pairs
    python3 -B "$campaign" claim-pairs "$work" --stage collect
    python3 -B "$campaign" claim-pairs "$work" --stage prepare --study diagnostic
    "$cache/envs/local/bin/python" "$campaign" claim-pairs "$work" --stage generate --study diagnostic
    python3 -B "$campaign" claim-pairs "$work" --stage prepare-isolate
    python3 -B "$campaign" claim-pairs "$work" --stage isolate

The portable example needs no papers or weights. To regenerate the raw
and structured answer comparison, the envelope stage uses the cached Inspect
interpreter. Retrieval and page checks replay saved rankings and local source
text without inference. Final verification checks the seven-paper source
calls, generation records, envelope pointers, both catalogue orders, linked
PDF pages and the reviewed answer table. It also cross-checks nonempty
passage selections with SciFact and opposite decisions with CheckList and
DROP. The empty evidence controls are explicit because SciFact's set-membership
function accepts any prediction against an empty target. These functions do
not grade entailment. The example separates a citation match from a correct
decision.

The `consistency` stage applies the pinned CheckList and DROP pair aggregation
to the two possible opposite orders of binary decisions in the review table.
It flags equal binary decisions and counts nonbinary pairs separately.
The portable command checks both review tables and counts the same warnings
without the scorer cache. Default archive verification prints the scorer
cross-check without writing. A warning does not establish source support or make
an abstention correct.

Verified local PDFs and raw answers live under ignored runs. The example
needs only its tracked constructed fixture. See the [dated review](../../docs/AIpostdoc/results/aipostdoc_reuse_closure_2026-12-17_result.md)
for the scoped findings, limits and hashes.
