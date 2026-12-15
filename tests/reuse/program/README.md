# Reuse comparison program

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

## Evidence boundaries

The local Qwen model and its quantization are convenience baselines. Query text and prompt selection were viewed during development. The seven public case families support finding concrete failures, not estimating a ranking, new-project success or human-supervision reduction. ASReview reproduces agreement with previous title triage. Five seeds are descriptive. The DeepScientist compaction input tests two fields, not an agent's complete research session. The Open Deep Research probe checks a message helper, not its full writing workflow. GROBID resolves a local path without running a server. The Ragas check aggregates supplied labels, and the Inspect AI probe aggregates known scores. Neither validates an LLM judge.

## Program review

The initial pilot joined retrieval and prompt conditions incorrectly and used an underspecified sufficiency label. Both failures are preserved under runs as debugging records. The amended program gives each query its own retrieval slot, repeats the frozen model tasks at two token limits, defines sufficiency explicitly, and scores routed answers separately from excerpt coverage. The first dependency-free route selector could miss a later distinct hit when the leaders duplicated. The tested selector now continues through each ranking. The tool environments and local assets were rebuilt under new paths from pinned releases and checked against captured locks.

The executable program was reviewed with its recorded Linux x86_64 environment. It makes no lock portability claim for another operating system or Python ABI. See the [results](../../../docs/AIpostdoc/results/reuse_2026_12_15/README.md), [manual reading](../../../docs/AIpostdoc/results/reuse_2026_12_15/reader_review.md) and [tool decisions](../../../docs/AIpostdoc/results/reuse_2026_12_15/tool_decisions.md) for which functions ran and which require additional services.
