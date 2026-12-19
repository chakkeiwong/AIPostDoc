# AIPostDoc real-project development banks

## Check what changes a conclusion

The [reasoning study](../../docs/AIpostdoc/results/aipostdoc_reasoning_2026-12-18.md)
compares the original six-field review, supplied facts, separate fact
extraction and an explicit operation. Use the repository root and Python
3.11 or newer. The following checks use no model, PDF library or network.

```bash
C=tests/reuse/program/campaign.py
python3 -B "$C" replay-reasoning --audit
python3 -B "$C" replay-reasoning
python3 -B "$C" replay-reasoning --stage papers
python3 -B "$C" replay-reasoning --traces
```

The first command checks all record permutations and rule changes without
reading saved replies. The second recomputes the archived scores, including
failures. The stage view shows the exact prompt, answer, expected values
and errors. Join a trace to a review by `case`. The trace records the
values used to derive each answer, including incorrect extractions. The
answer archive preserves each actual model call once. Derived answers to
several questions can depend on the same call.

### Try one changed fact

Save this example as a new JSON file and pass its path to
`python3 -B tests/reuse/program/campaign.py replay-reasoning --resolve FILE`.

```json
{
  "topic": "cohorts",
  "claim": "The coastal cohort requires a data-use agreement.",
  "records": [
    "Both cohorts come from the same survey year.",
    "The coastal cohort is in series PM and the inland cohort is in series AM.",
    "Only series AM needs a data-use agreement.",
    "The survey ran in September."
  ]
}
```

Records 2 and 3 imply that only the inland cohort is covered. Replacing
AM by PM in record 3 reverses that conclusion. Replacing record 3 with
“The questionnaire was translated.” leaves the rule unspecified.
Keeping record 3 and replacing record 4 with “Only series PM needs a
data-use agreement.” instead calls for reconciling two notices.
The method assumes that both notices have equal authority and the two
named subjects exhaust the comparison.

The supported [cohort](banks/reasoning/cohorts.json),
[port](banks/reasoning/port.json) and
[observatory](banks/reasoning/observatory.json) vocabularies describe
exactly four records, two codes, two opposite claims, an assignment,
and up to two exclusive notices. Every other sentence has to be explicitly
recognized as unrelated. An unknown form, ambiguous mapping, repeated
notice or malformed input raises an error. Treat that as a request to
inspect the input language. It is different from a valid record set
with no rule.

For a new subject, define both assignments and both exclusive policies
in ordinary language, then check the expected subject independently of
the recognizer. Keep a missing policy, conflict and unrelated facts in
the bank. Exercise both claim directions, reorder the records, and test
an unsupported wording. The small [cohort declaration](banks/reasoning/cohorts.json)
has no menu of reasons or recommendations. The audit checks structured
consequences only. A new relation such as a threshold or a causal effect
needs its own stated assumptions and independent checks.

## Replay the first replies

From the repository root, run the [18 December comparison](../../docs/AIpostdoc/results/aipostdoc_review_transfer_2026-12-18.md)
with Python 3.11 or newer and Poppler. No model, local research library,
saved run directory or network is needed.

```bash
campaign=tests/reuse/program/campaign.py
python3 -B "$campaign" replay-review
python3 -B "$campaign" replay-review --frozen
python3 -B "$campaign" replay-review --stage fresh
python3 -B "$campaign" replay-review --stage report-followup
```

The first command decodes all 399 saved selections, checks the original
prompt and response hashes, checks the page summaries and compares the
recomputed scores with the [tracked results](../../docs/AIpostdoc/results/reuse_2026_12_18/).
`--frozen` uses the report keys from before the [additional page audit](banks/report/source_audit.json).
The default applies the additional supporting paths to the same replies.
Both distinguish actual abstentions from expected unknowns. Use
`replay-review --help` to list the stages. The case view includes the
question or claim, choices selected, expected fields and errors. It also
shows the exercise records and calculations, or the physical PDF pages
in displayed order. In follow-ups it includes the previous answer.

**Reproducing scores differs from rerunning the model or the search.**
The offline check uses saved ranks, numerical page matches and the tracked
M17 PDF. If the prompt text fails verification, check the Poppler version
first. Development used 22.02.0. A zero exit code means the recorded
scores reproduced, including mistakes. The exercise scorer below returns
a failure for a wrong prediction on a new bank.

## Reusable review tests

Run these checks from the repository root. The first uses the Python standard
library. The second uses Poppler's `pdftotext` on tracked PDFs. The third
requires the saved paper archives and writes a new dated result under
`runs/aipostdoc_review_protocols_2026-12-17/`. Omit `--save` for read-only
replay. See the [plan](../../docs/plans/aipostdoc_review_protocols_2026-12-17.md)
and [results](../../docs/AIpostdoc/results/aipostdoc_review_protocols_2026-12-17.md).

```bash
python3 -B tests/reuse/program/campaign.py review
python3 -B tests/reuse/program/campaign.py review --reports
python3 -B tests/reuse/program/campaign.py review runs/aipostdoc_reuse_closure_2026-12-17 --save
```

### Add a topic

Start from the [measurement example](banks/measurement/). It supplies 12
exercises about whether two readings agree. The [integration test](test_review_protocols.py)
answers them from the displayed measurements and changes one qualification
to show how unsupported advice fails. Use a new folder for each bank.

1. In [questions.json](banks/measurement/questions.json), give two versions
   named `NAME_a` and `NAME_b` of one question with the same two options.
   Put four distinct passages in each. Change one decisive passage. The
   other decisive passage and two distractors stay fixed. Check that the
   distractors do not supply the missing answer.
2. In [key.json](banks/measurement/key.json), record the correct option
   `A` or `B` and one-based evidence positions in each **original** record.
   Derive these independently before collecting predictions.
3. In [rules.json](banks/measurement/rules.json), specify two opposite
   claims and map the original A and B options to verdicts for the first
   claim. Each operand has its original passage number and a regular
   expression with one capture and exactly one match. The available
   operations are identifier equality, a count at most the smaller of
   two comparators, register coverage, signed contrast and exclusion of
   zero from an interval. See [the seven examples](banks/review_protocols_2026-12-17.json)
   for their argument order. A different operation needs an independent
   calculation and tests before use. Supply a defensible limit and an
   overclaim, then a reason and next check for each result and the missing
   record. These alternatives encode judgments once per topic.
   Use `limits` for a shared qualification. When the qualification
   changes, use [qualifications_by_result](banks/scope/rules.json)
   instead. Give each complete outcome of the first claim a pair with
   the valid limit first and an overclaim second. The choices stay the
   same across variants. Reversing the claim leaves the underlying
   finding and its qualification unchanged.
4. Validate, export, then score a complete response array. The evaluator
   owns the bank and keys. Give the assistant one exported item at a time,
   in a fresh context, without the other variants or the keys. Save first
   replies unchanged. Keep experiment outputs under ignored `runs/`.

```bash
campaign=tests/reuse/program/campaign.py
bank=tests/project_benchmark/banks/measurement
python3 -B "$campaign" review --bank "$bank"
python3 -B "$campaign" review --bank "$bank" --export
python3 -B "$campaign" review --bank "$bank" --answers runs/measurement-replies.json
```

Each answer copies `id` and has six fields. Set `decision` to `supported`,
`contradicted` or `unestablished`. In `evidence` cite every available
decisive record by its one-based **displayed** position. Copy one choice
each for `rationale`, `qualification`, `next_check` and `conclusion`.
For an omitted record, name the missing information and ask for it. For
a complete record with an unknown outcome, keep that outcome open. A
wrong field returns a nonzero status with the ID and affected field.
A missing or repeated ID invalidates the comparison. Rerun the complete
set after a repair. Keep the original answers for comparison.

### Recompute a decision from the display

For the five operations above, the calculator can check an exported
claim and the positions of its evidence directly. For example, run

```bash
campaign=tests/reuse/program/campaign.py
bank=tests/project_benchmark/banks/measurement
work=$(mktemp -d)
python3 -B "$campaign" review --bank "$bank" --export > "$work/questions.json"
python3 -B "$campaign" review --bank "$bank" --calculate "$work/questions.json"
```

Only the second command performs the calculation. It reads the claims,
operations and patterns in `rules.json`. It ignores original slot numbers,
answer choices and advice, and needs no key or model. Each result gives
the matched values, missing operand numbers and displayed positions.
Unmatched input means the fact may be missing **or** the wording may
fall outside the template. Inspect this distinction when preparing a new
topic. Repeated matches are ambiguous and stop the calculation. With four
observations for five registered clinics all operands are present, but a
claim about every clinic remains open. Removing the register size also
leaves it open, for a different reason. The calculator cannot approve the
explanation, qualification, proposed action or conclusion. Test these
separately with `--answers`.

### Check which quantity a condition qualifies

The [station example](banks/scope/) moves a calibration rule between air
and soil temperature. A third version withholds the rule and requires
abstention. Run
the bank and the [specific swap test](test_review_protocols.py) together
to check whether the scorer rejects applying the rule to the other
quantity even when the verdict and citations are right.

```bash
export CUDA_VISIBLE_DEVICES=-1
python3 -B tests/reuse/program/campaign.py review --bank tests/project_benchmark/banks/scope
python3 -B -m pytest -q tests/project_benchmark/test_review_protocols.py -k qualification
```

### Check a report

Use `review --report-bank FILE` with the same layout as the
[report examples](banks/report_review_protocols_2026-12-17.json).
Choose the question, observation, qualification and proposed check in the
rendered PDF. Record the exact passages in reading order and the physical
pages to search. The check tolerates changes in whitespace. It detects
omission or reordering of the specified words. A faithful rewording may
require new expectations. A contradictory sentence elsewhere may escape.
Use this to protect an argument during revision. It cannot measure reader
comprehension or settle whether the source supports that argument.

### Test report reasoning with retrieved evidence

Use `report` with a frozen topic bank. Each topic supplies base, faithful
paraphrase and scope-change questions, independently keyed answers, exact
supporting page groups and a page withheld as a missing-evidence control. The
bank pins its PDF, page count and ResearchAssistant source revision. New
topics can be added as bank data without changing the report runner.

The following commands record the original launch sequence. The dated
run is finished. For read-only replay use the commands at the top.

```bash
export CUDA_VISIBLE_DEVICES=-1
campaign=tests/reuse/program/campaign.py
bank=tests/project_benchmark/banks/report/topics.json
prep=runs/aipostdoc_review_transfer_2026-12-18/report-prep-04
python3 -B "$campaign" report prepare "$prep" --bank "$bank"
python3 -B "$campaign" report run "$prep" retrieved --generate
python3 -B "$campaign" report run "$prep" supplied --generate
python3 -B "$campaign" report run "$prep" withheld --generate
python3 -B "$campaign" report compare "$prep"
python3 -B "$campaign" report copies "$prep" --generate
python3 -B "$campaign" report copies "$prep" --repair --generate
python3 -B "$campaign" report followup "$prep" --generate
```

The three first-answer arms use the ranker's two pages, the frozen decisive
report pages and one prespecified nondiscriminating page. `compare` scores the
decision and citation separately from the full six-field reply. If the
retrieval only answers the verdict, leave the extra fields unscored. Score a
request for evidence where no decisive page appears. The same lettered
options appear across evidence views. The response must use record numbers
for citations, with a shortest sufficient page group.

The [source-copy cases](banks/report/copies.json) keep a claim fixed and
vary the original text, a faithful paraphrase and an edited premise. Only
the original is a report quotation. The optional repair asks for evidence
first on the prespecified labor and Bloom triples. The follow-up supplies
the keyed pages to nine preselected cases, including those that did not
ask for them. The actual first answer appears as prior context. This
tests revision after evidence is supplied. It cannot demonstrate autonomous
search. Copy, follow-up and comparison commands replay without
`--generate`. Use `report verify PREP ARM` for the three main arms.

The commands above document the dated campaign. Preparation needs the
saved ResearchAssistant snapshot, Poppler, the recorded local llama.cpp
environment and cached weights. A new preparation and new attempt numbers
protect existing runs. Generation observes the plan's shared call and time
limits. Portable replay and scorer controls run without those caches.
The options can cue replies and all comparisons are developmental. The
checks leave open both whole-report synthesis and the R1 reader verdict.

## Original project bank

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
