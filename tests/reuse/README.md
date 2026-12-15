# Which existing tools help with a research decision?

Try [one question](questions.json) before reading the [answer key](key.json). A filter setup guide recommends using different random seeds. Two rows show what actually ran. Which passages would let you establish whether the advice was followed?

This small development bank separates finding evidence, choosing an answer, giving a defensible reason and editing a draft. It reuses published implementations with adapters confined to this directory. The [original editing replay](../small/README.md) remains independent.

For a first look from the repository root, use Python with SQLite FTS5. These commands work offline without ResearchAssistant, external packages or the source cache.

```bash
python3 -B tests/reuse/compare.py --advice sqlite
python3 -B tests/reuse/compare.py --advice sufficient
python3 -B tests/reuse/compare.py --advice missing
```

Compare the excerpts that a search returns with two deliberately supplied controls. The first control supplies both decisive passages. The second keeps one and substitutes a distraction for the passage that changes between versions. The same visible facts now fit opposite answers. Hide the bookkeeping ID and present the missing version once per family. A useful reply reports what is known and requests the specific missing fact. For example, the setup guide cannot supply the second seed. The [evidence review](../../docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14/extension/reading_notes.md) explains why removing text sometimes leaves the answer intact.

## What worked on 14 December 2026

Each of seven questions has two versions with one changed fact. Each version includes four passages. Two establish the narrow decision. A pair passes retrieval only if both versions return the two needed passages in two slots. One passage can state the criterion while another gives the observation. Neither suffices by itself.

| Retrieval method | Cases with complete evidence | Complete pairs | Pairs missed |
| --- | ---: | ---: | --- |
| SQLite FTS5 with BM25 ranking | 4/14 | 2/7 | Seeds, clinics, sign, revision, trends |
| ResearchAssistant passage reader | 6/14 | 3/7 | Seeds, clinics, sign, revision |
| Citation Guard lexical helper | 6/14 | 3/7 | Seeds, clinics, sign, revision |
| Alternate the two lists, ResearchAssistant first | 6/14 | 3/7 | Seeds, clinics, sign, revision |
| Alternate the two lists, Citation Guard first | 6/14 | 3/7 | Seeds, clinics, sign, revision |

On the seed case, both systems chose the guide first. ResearchAssistant then found the first row. Citation Guard selected the note on the input series. The combination spent a slot on the guide too. Reversing passage order changed which row ResearchAssistant found, leaving the decision unresolved. The same overall pair counts survived reversal in every condition. These examples were deliberately written with tempting distractions. They give no representative error rate or statistical ranking.

**A useful follow-up** was to search for the first comparison and the second comparison separately. Given [two hand-written queries](assisted_queries.json) per question, all three individual retrievers returned the required evidence on all seven pairs. These queries were written after seeing the passages and the failures. They often echo the source wording. The extra search and access to the passages confound the comparison. This finding motivates a test of whether an assistant can formulate those searches from the question alone.

### How much can the scoring tools detect?

| Scripted response in both option orders | SciPIvot choice accuracy | Pairs passing both choice and evidence |
| --- | ---: | ---: |
| Supply the correct answer and both passage IDs | 100% | 7/7 |
| Always choose the first option and supply correct IDs | 50% | 0/7 |
| Reverse every correct choice and supply correct IDs | 0% | 0/7 |
| Correct choice with one required passage omitted | 100% | 0/7 |
| Correct choice and IDs with the false rounding explanation | 100% | 7/7 |

**The last answer is scientifically wrong.** A sign reversal at different particle counts cannot establish symmetric rounding noise. The score checks selections. A reviewer must check the reasoning and the proposed action. The correct error location also needs a useful repair. These controls supply the choices directly. No live model answered these questions.

[Recorded results](baseline.json) include every returned passage ID, partial-match notices, misses, controls and follow-up checks. The [plan](../../docs/plans/aipostdoc_tool_baselines_2026-12-14.md) distinguishes the initial comparison from the follow-up.

The [15 December master program](program/README.md) extended the bank to local inference, additional retrieval methods, screening and restart checks. The [reviewed results](../../docs/AIpostdoc/results/reuse_2026_12_15/README.md) explain which components can be reused and how the model responded when a necessary fact was missing.

## Reproduce the comparison

Run from the AIPostDoc root. The optional comparison uses NumPy, pandas, SQLite with FTS5, Git, and the neighboring ResearchAssistant repository. The recorded run used Python 3.13.13 with NumPy 2.1.3, pandas 3.0.5 and SQLite 3.51.2. ResearchAssistant ran separately under Python 3.11.7. GPU devices were intentionally hidden. The comparison requires no API key or model weights.

```bash
python3 -B tests/reuse/sources.py
export AIPOSTDOC_REUSE_PYTHON="$HOME/anaconda3/envs/tfgpu-full/bin/python"
export CUDA_VISIBLE_DEVICES=-1 OPENBLAS_NUM_THREADS=1
"$AIPOSTDOC_REUSE_PYTHON" -B tests/reuse/compare.py
python3 -B -m pytest -q tests/reuse
```

The first command downloads nine small public files into an ignored local cache only when missing. All nine must match the recorded SHA-256 digests. Replays use that cache offline. ResearchAssistant is read from Git revision `d9f53a12ee4394b629f64d9886789d97742cbb49` in a temporary directory. Set `RA_REPO` if the sibling checkout has a different location and `RA_PYTHON` to override `~/.venvs/research-assistant-mcp/bin/python`. The ordinary test suite checks the fixtures and public prompt export without external files. Setting `AIPOSTDOC_REUSE_PYTHON` enables the integration tests.

### Bring another retriever without installing it in AIPostDoc

Export the records without options or answer keys. Ask the tool to return a JSON object with one property per case ID and an ordered list of up to two different one-based passage numbers. An empty list records no hit. Preserve errors separately and rerun failed calls before comparing results. Do not encode service failure as an empty hit list.

```bash
python3 -B tests/reuse/compare.py --records > records.json
```

To reproduce a complete example with the saved ResearchAssistant and Citation Guard selections, run the following in the prepared environment. Substitute the new tool's JSON file for either input to test a new combination.

```bash
work=$(mktemp -d)
python3 -c 'import json,sys; print(json.dumps(json.load(open("tests/reuse/baseline.json"))["retrieved"][sys.argv[1]]))' ra > "$work/first.json"
python3 -c 'import json,sys; print(json.dumps(json.load(open("tests/reuse/baseline.json"))["retrieved"][sys.argv[1]]))' guard > "$work/second.json"
"$AIPOSTDOC_REUSE_PYTHON" -B tests/reuse/compare.py --selections "$work/first.json" "$work/second.json"
python3 -B tests/reuse/compare.py --advice selected --selections "$work/first.json" "$work/second.json"
```

The scorer shows each input alone and both alternating orders. The final command shows exactly what a reader would receive, starting with the first input and skipping duplicates. Reverse the files to start with the second tool, or use one file to show that tool alone. Showing excerpts requires no external software. Scoring requires the pinned SciFact, CheckList and DROP files and their dependencies. The two-passage limit matches what the reader sees. A combined system queries two tools, so also report call counts and cost.

### Compare fresh searches and answers independently

```bash
python3 -B tests/reuse/compare.py --questions
"$AIPOSTDOC_REUSE_PYTHON" -B tests/reuse/compare.py --queries searches.json
python3 -B tests/reuse/compare.py --prompts
"$AIPOSTDOC_REUSE_PYTHON" -B tests/reuse/compare.py --answers answers.json
```

For search, give an assistant only the output of `--questions`. Ask for a JSON object mapping each family to two short searches. Keep those strings fixed across both versions. The scorer takes the first hit per query. A duplicate spends a slot. For a transparent assisted comparison, use `tests/reuse/assisted_queries.json` in place of `searches.json`.

For decisions, present each object from `--prompts` independently with its four passages. Keep the ID and order with the evaluator. Ask the assistant to select A or B as displayed, cite up to two one-based passage numbers, explain the answer and give the next check. Keep one JSON array per condition with a row of this form for each case and order. The example illustrates the format with a fictitious ID.

```json
{"id":"example_a","order":"ab","response":"B","evidence":[1,3],"explanation":"The two versions differ.","next_action":"Rerun the delivered revision."}
```

The scorer requires all 28 rows, checks both orders and rejects mixed conditions. Compare the explanation and proposed check against the key separately. Record the first substantive correction needed. Keep source access, time, model and permitted actions matched across conditions. A comparison of systems given different hints belongs in a separate result.

### Connect retrieval to a recommendation

```bash
"$AIPOSTDOC_REUSE_PYTHON" -B tests/reuse/compare.py --advice all
"$AIPOSTDOC_REUSE_PYTHON" -B tests/reuse/compare.py --advice ra_guard
"$AIPOSTDOC_REUSE_PYTHON" -B tests/reuse/compare.py --advice ra --queries searches.json
```

These export open questions with the full record, the combined retrieval, or the results of fresh searches. Give each item to a fresh assistant without its counterpart. Preserve the explanation and advice. A reader can then match the shown passage numbers against the key. When the excerpts omit a necessary observation, asking for it is the defensible response. Record a retrieval miss separately from a reasoning error. Use the forced-choice scorer only with full records. A binary choice can penalize justified uncertainty in this open exercise.

## What each tool contributes

| Stage | Components exercised | Limits |
| --- | --- | --- |
| Passage selection | SQLite FTS5, ResearchAssistant `read_passages`, Citation Guard `_bm25_best` | All operate on the same four excerpts. SQLite uses OR over question words. Citation Guard reranks the remaining pool for the second hit. No learned attribution model was loaded. |
| Evidence | SciFact `contains_evidence` | Checks complete ID sets against the key. Cannot infer support for a novel sentence. |
| Decisions | SciPIvot `scripts/score.py` | Grades the chosen option in both orders. The stricter local score requires both correct. |
| Pairs | CheckList `Expect.aggregate` and the Contrast Sets DROP consistency scorer | Independent implementations of the all-correct rule. Both must agree. |
| Diagnostic examples | ARIS identifier normalization, FLAWS span similarity, WhatWorkedBench `grade` | The first detects the changed arXiv ID against a known reference. The second compares a supplied error location with a supplied target. The last distinguishes a choice-only score from a joint rule on a synthetic two-factor table. None of these three decides whether the paragraph is sound. |

The two [code inventories](../../docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14/implementation_registry.jsonl) and [additional inspections](../../docs/AIpostdoc/literature/ai_research_evaluation_2026_12_14/extension/implementation_registry.jsonl) record provenance and license observations. SciFact's adjacent data module is pinned in [sources.py](sources.py). The DROP repository lacked an identified root license. Its script is fetched for local inspection and testing, with no copy distributed here. Check reuse terms before redistribution.

## Where the cases came from

The first three pairs adapt the [BayesFilter, MathDevMCP and fictional clinic cases](../small/README.md). Distractor notes are synthetic. The sign case uses the proposal's illustrative deposit equation. The revision pair borrows the failure described in AutoResearch Arena Appendix A.4. Its versions and scores are invented for this exercise. The citation pair uses the actual Kwa and Liu identifiers from the proposal repair. The trend pair adapts FrontierEcon Appendix E.2 with a hypothetical pause rule. The invented intervals and threshold illustrate rule following and have no role as economic identification criteria.

To add a pair, keep the two options fixed, change a single passage, reverse the correct decision, identify the two decisive passages and record what evidence would change the advice. Add an assisted query pair separately. Save a fresh result snapshot for any changed bank. All current questions are public development material.
