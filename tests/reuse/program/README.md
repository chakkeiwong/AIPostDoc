# Reuse comparison program

Run `python3 -B tests/reuse/program/campaign.py replay-review` from the
repository root to verify the [18 December study](../../../docs/AIpostdoc/results/aipostdoc_review_transfer_2026-12-18.md).
This uses tracked files, the Python standard library and Poppler.
The [case guide](../../project_benchmark/README.md#replay-the-first-replies)
explains how to inspect a specific reply and compare the original report
keys with the additional source checks. No generation is needed.

Run `python3 -B tests/reuse/program/campaign.py review` for offline review
exercises. The [instructions](../../project_benchmark/README.md#reusable-review-tests)
explain how to score another subject, check a rendered report or replay the
original model replies. The [results](../../../docs/AIpostdoc/results/aipostdoc_review_protocols_2026-12-17.md)
distinguish scorer controls from model behavior.

## Original campaign

This program stages the dated public source registry, installs compatible packages in separate CPU environments, runs small deterministic component checks, compares retrieval and local model responses on the development bank, and scores saved answers without an LLM judge. The [first registry](../../../docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14/implementation_registry.jsonl) and [extension](../../../docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14/extension/implementation_registry.jsonl) give the source revisions and digests. The [locks](locks/) record package versions. Package environments use Python 3.11.7, except the development-bank environment, which uses Python 3.13.13 to match the recorded bank comparison.

Use a new ignored work directory for each full campaign. The model weights, ONNX tokenizer, Terrier JARs, package caches and run logs stay under that directory. Setup downloads and installs public dependencies. Smoke checks fixtures, the baseline, arithmetic, screening, component functions and restart serialization. Full also generates the two prompt conditions, runs the 160 and 320 token comparisons, tests clarified open advice and routes retrieved passages through the answer step. Score reproduces the metrics and review worksheets from saved predictions.

For a full replay, run from the repository root with Git, Java for PyTerrier, SQLite FTS5 and the two CPython interpreters available. The [passage reader](../compare.py) needs a local ResearchAssistant checkout containing commit `d9f53a12ee4394b629f64d9886789d97742cbb49`. It defaults to `../ResearchAssistant`. Set `RA_REPO` to its absolute path for any other location. Setup stores the comparison scripts in `$work/pinned_bank` through `AIPOSTDOC_REUSE_CACHE`.

    export CUDA_VISIBLE_DEVICES=-1
    work=runs/reuse_2026_12_15/reproduction-01
    deadline="$(python3 -c 'from datetime import datetime, timedelta, timezone
    print((datetime.now(timezone.utc) + timedelta(hours=22)).isoformat())')"
    python3 tests/reuse/program/campaign.py setup "$work" \
      --until "$deadline" \
      --python311 /path/to/python3.11 --python313 /path/to/python3.13
    python3 tests/reuse/program/campaign.py smoke "$work" \
      --until "$deadline"
    python3 tests/reuse/program/campaign.py full "$work" \
      --until "$deadline"
    python3 tests/reuse/program/campaign.py score "$work" \
      --until "$deadline"

Use the same work directory and deadline for these four phases, and a new directory for a new campaign. The example calculates one timezone-aware deadline 22 hours after launch. Every phase checks that it remains in the future and within the 22-hour cap. Full runs the local model comparison and can take hours on CPU. The recorded per-call times sum to about 78 minutes across the 160-token, 320-token, open-advice and routed-answer sets. Use score after full has saved predictions. No API key, paid endpoint, CUDA device or model-generated code execution is required.

To verify the archived outcome without reinstalling tools or rerunning model inference:

    CUDA_VISIBLE_DEVICES=-1 python3 -B tests/reuse/program/verify_results.py

This verifies registry and license digests, 17 package locks, frozen model prompts, source fixtures, answer scores, route selections, review worksheets and restart observations. Its labels are part of the public development bank. They are not independent evaluation data.

## Check whether the answer uses a paper

The [four-claim comparison](../../../docs/plans/aipostdoc_source_use_2026-12-16.md)
holds the model and answer instruction fixed across search, the same search
plus a passage lookup and claim check, and short passages selected from each
PDF. Start with the [bank and offline tests](../../project_benchmark/README.md)
on a new checkout. If the saved run is available, verify all four triples
with Python 3.11 or later and Poppler's `pdftotext`.

```bash
campaign=tests/reuse/program/campaign.py
python3 -B "$campaign" source-use runs/aipostdoc_source_use_2026-12-17
```

This command reads the local archive without installing packages or loading
a model. It checks the PDFs, calls, prompts, completed stages and answers,
then reports reference matches in source text, page numbers and phrases
in the answer citations, token counts and timings.
Read the [case review](../../../docs/AIpostdoc/results/aipostdoc_source_use_2026-12-17_result.md)
for the judgments. The verifier rejects a pilot or unfinished run as a
substitute for the full comparison.

### Repeat the comparison with cached dependencies

Use a fresh directory under `runs/`. Collection needs the sibling
ResearchAssistant Git snapshot above and its MCP environment. Preflight
and inference need the local llama-cpp-python 0.3.16 interpreter, both
verified Qwen2.5-7B-Instruct Q4_K_M shards and the merged model in
`runs/aipostdoc_real_project_benchmark_2026-12-16/7b-prep-01/model/`.
The original survey setup stages a smaller model. See the
[7B preparation record](../../../docs/AIpostdoc/results/aipostdoc_real_project_benchmark_2026-12-16_result.md)
for the separate comparison. No source-use stage downloads weights.

Run only the stages needed for an authorized repeat. Set `deadline` to
the agreed absolute ISO time with timezone, at most two hours ahead.
Collection records it once. The remaining stages inherit it.

```bash
campaign=tests/reuse/program/campaign.py
work=runs/source-use-replay-01
ra="$HOME/.venvs/research-assistant-mcp/bin/python"
model=runs/reuse_2026_12_15/replay-clean-02/envs/local/bin/python
"$ra" "$campaign" source-use "$work" --stage collect --until "${deadline:?Set the agreed deadline}"
"$model" "$campaign" source-use "$work" --stage preflight
# Inspect inputs-01/prompts.json against the PDFs before generating answers.
"$model" "$campaign" source-use "$work" --stage pilot
"$model" "$campaign" source-use "$work" --stage full
python3 -B "$campaign" source-use "$work"
```

Each command starts one stage. The pilot checks feasibility only. The full
run checks its projection against the remaining time before inference.
The campaign uses the original `-01` layout and refuses to overwrite it.
For a repair in a separately numbered directory, use
[`ra_source_use.py`](../../project_benchmark/ra_source_use.py) with explicit
paths and preserve the original budget.

## Evidence boundaries

The later seven-paper paired checks use the same cache and have a dedicated
offline-by-default entry point.

    python3 -B tests/reuse/program/campaign.py claim-pairs
    python3 -B tests/reuse/program/campaign.py claim-pairs runs/aipostdoc_reuse_closure_2026-12-17

The first command checks a constructed example, the tracked grades for
the four single-passage answers, the 112 paired answers and the warning
counts using Python's standard library. The second reopens the source and
answer archives and invokes the pinned scorers. It requires the local run
directory and cache. Both commands leave the evidence untouched and run
without inference. Select a new stage with
`--stage collect`, `prepare`, `generate`, `prepare-isolate`, `isolate`,
`envelope`, `retrieval`, `pages`, `verify`, or `consistency`. Preparation
and generation of the 32 or 80 answer studies require `--study diagnostic`
or `--study transfer`. The fixed isolate pair uses the single passage from
the short direct control on Rangapuram et al. p. 6. Generation uses the
existing local interpreter and model. There is no implicit generation or dependency installation. The dated
plan and result identify the source revision, report, evidence ceilings and
remaining human-review limits.

To save a fresh diagnostic, explicitly select the consistency stage.
The bank interpreter verifies the two scorer files before checking the
two possible opposite orders of binary decisions. Pairs with any nonbinary
decision are reported separately. Each invocation creates a new timestamped
JSON file under the ignored work directory.

```bash
campaign=tests/reuse/program/campaign.py
cache=runs/reuse_2026_12_15/replay-clean-02
python3 -B "$campaign" claim-pairs runs/aipostdoc_reuse_closure_2026-12-17 \
  --stage consistency --cache "$cache"
```

The consistency result is a review aid. It does not grade entailment or
justify an abstention, and it must not be promoted as a source-decision rule.

The local Qwen model and its quantization are convenience baselines. Query text and prompt selection were viewed during development. The seven public case families support finding concrete failures, not estimating a ranking, new-project success or human-supervision reduction. ASReview reproduces agreement with previous title triage. Five seeds are descriptive. The DeepScientist compaction input tests two fields, not an agent's complete research session. The Open Deep Research probe checks a message helper, not its full writing workflow. GROBID resolves a local path without running a server. The Ragas check aggregates supplied labels, and the Inspect AI probe aggregates known scores. Neither validates an LLM judge.

## Program review

The initial pilot joined retrieval and prompt conditions incorrectly and used an underspecified sufficiency label. Both failures are preserved under runs as debugging records. The amended program gives each query its own retrieval slot, repeats the frozen model tasks at two token limits, defines sufficiency explicitly, and scores routed answers separately from excerpt coverage. The first dependency-free route selector could miss a later distinct hit when the leaders duplicated. The tested selector now continues through each ranking. The tool environments and local assets were rebuilt under new paths from pinned releases and checked against captured locks.

The executable program was reviewed with its recorded Linux x86_64 environment. It makes no lock portability claim for another operating system or Python ABI. See the [results](../../../docs/AIpostdoc/results/reuse_2026_12_15/README.md), [manual reading](../../../docs/AIpostdoc/results/reuse_2026_12_15/reader_review.md) and [tool decisions](../../../docs/AIpostdoc/results/reuse_2026_12_15/tool_decisions.md) for which functions ran and which require additional services.
