# Closing the local reuse study

**17 December 06:25 to 18 December 09:25, Shanghai, 2026.** The user
allocated 27 hours. Start from AIPostDoc `22743547` and the cached
environments. The [decision](aipostdoc_reuse_closure_decision_2026-12-17.json)
selects the small paired test before expansion. Branch scores are planning
judgments on the repository's five-point scale.

## Question and evidence contract

Can existing software support a researcher checking opposite statements
against the same paper, including when the decisive evidence is absent?
The [last study](../AIpostdoc/results/aipostdoc_source_use_2026-12-17_result.md)
found an incorrect endorsement of mandatory imputation despite supplying
the exact missing-value rule. Every decision was a bare label. This tests
one prerequisite for source-faithful writing. No model construction, new
product runtime, hosted evaluation or R1 acceptance is in scope.

| Role | Decision rule |
| --- | --- |
| Baseline | Keep the previous evidence-first instruction and JSON format exactly. Give both formats the same claim, title, version, identifier and source text. |
| Candidate | Use the installed llama.cpp JSON support with separate identifier, physical page, verbatim quotation, verdict, explanation, uncertainty and next-check fields. The instruction and format change together. Both can abstain. |
| Primary criterion | Within a paper, both opposite claims must receive the correct verdict with supporting words, physical page, title and identifier, sound explanation of the distinction, and useful next check. Without decisive evidence, both must explicitly refrain and identify the missing rule without inventing support. An entire block must pass before recommending even a limited repeat for that use. |
| Promotion veto | A false reference, unsupported direction, missed condition or wrong decision rules out unattended use. Neither passing nor failing changes a default. No ranking from selected visible cases. |
| Continuation veto | Halt the affected stage for provenance or runtime mismatch, leakage, unsuitable control, truncated or invalid generation, wrong assignment or budget exhaustion. An answer error triggers the planned diagnostic. Preserve earlier files. |
| Repair trigger | On copying or page errors test selection from source passages that already carry exact locators. On correct copying with wrong decisions isolate interpretation using an explicitly given passage. Check for false positives with plausible distractors. Keep the frozen format comparison intact. |
| Explanatory only | Citation matches, correct direction alone, JSON validity, timing, tool labels and token counts. Never judge entailment by substring or an automated score. |

One unblinded agent reviews actual displayed evidence against the primary
source. A partial response gives the right direction with specific genuine
support but misses an obligation. An explicit justified abstention counts as
success only in a missing-evidence control. Unsupported guesses and claims
about what a whole paper lacks from a fragment fail. Report full, partial,
justified abstention and failure separately. Document borderline decisions.

## Sequence and budget

* **Format test.** RANG02 and the statement “The Deep State Space model
  can handle missing target observations by omitting their corresponding
  likelihood terms.” The first is contradicted and the second supported
  by Rangapuram et al. p. 6. Targets enter through the likelihood, so a
  missing term can be dropped without imputing a target. Use the identical
  saved `ra_read_passages` text with the physical locator for both claims.
  Use the saved search-only metadata for both controls. Exclude the query,
  checker label and other passages from the reader condition. Two claims
  × two contexts × two formats give eight answers. Interleave formats and
  reverse their order. Inspect all inputs before generation.
* **Complete the interrupted comparison independently.** Reuse the [frozen
  source rubric](aipostdoc_case_label_matched_envelope_2026-12-16.md),
  same 14 bank-05 raw and 14 envelope prompts and 95 indexed fields. Rebuild
  and check every prompt against the sanitized launch, preflight both arms,
  then generate both in the original order under a fresh ceiling. Never
  append to the eleven pairs or select just missing cases. Retain both
  reports. Differences concern the bundle including restored fields.
* **Localize and check transfer.** Freeze the next diagnostic after reviewing
  the first eight and before any new predictions. Use the original pair,
  the Pearl definition and additional library papers. Select at least two
  fresh papers for paired visible development tasks. Record full passages
  and missing or irrelevant controls before generation. Reuse the reader,
  the existing citation checks and, where applicable, the surveyed rationale
  and paired-case checks. Compare direct evidence with a real retrieval
  route. A failed arm does not end the other planned work.
* **Integrate and review.** Check wrong pages, unsupported paraphrases,
  missing conditions and false abstentions. Reconcile the survey dispositions
  and archives, run the small public tests and report exactly which steps
  can be reused. Preserve a compact offline example with no redistributed
  papers or model weights. Leave a source-based verdict and next action in
  the [master](aipostdoc_reuse_master_2026-12-15.md).

The first format test gets one hour. The full envelope repeat gets three.
Those convenience ceilings allow contention over the observed 858 seconds
for twelve short answers and the interrupted 41-minute long-input run.
Reserve up to 16 further hours and 240 completions for targeted diagnostics,
transfer and integration. This is an upper bound, with the remaining seven
hours available for source inspection, engineering, review and reporting.
The global clock takes precedence. Allow one localized infrastructure retry
per stage within its time allocation. Charge failed attempts to that budget.
No retry of weak answers and no generated code execution. Each launch
uses a new directory. No overlapping model processes.

## Skeptical review and defaults

The benchmark could reward copying a formula in a claim, a fixed refusal,
a cue such as a null field, or a change in evidence rather than a change
in use. Opposite claims, a missing-evidence condition and a separate
distractor check expose these shortcuts. The direct passage removes retrieval
uncertainty. It is intentionally ineligible as a search result. A precise
reference can coexist with a reversed inference. Read the explanation.
A single reviewer and one greedy reply per cell limit all comparisons to
case descriptions. The questions and judgments remain visible development
material. The earlier sanitized envelope report had an abbreviated digest.
The two files, launcher and original prompt identities control the repeat.
This design passes the audit for diagnosis, without causal attribution to
format alone or a general model or tool comparison.

Inherit Qwen2.5-7B-Instruct Q4_K_M and both shard hashes, llama-cpp-python
0.3.16, ChatML, greedy seed 0, context 4096, output cap 512, reserve 128
and six CPU threads from the earlier studies. These are convenience baselines.
Verify the weight digests, preflight inputs strictly below 3456 tokens,
compare actual prompt usage, and check each finish reason. GPU devices
are intentionally hidden. No additional installs, downloads, paid service,
uploads or external communication. Use the local CPython 3.11 environments.
The control version of a paper is the file at ResearchAssistant
`d9f53a12ee4394b629f64d9886789d97742cbb49`. Do not rely on its working tree.

## Reproduction

Run from the repository root. The program writes manifests, exact prompts,
timestamps and answers under the ignored run directory. Record the actual
attempts, findings and decisions in [the reviewed result](../AIpostdoc/results/aipostdoc_reuse_closure_2026-12-17_result.md).
Record subsequent commands and preflight judgments here before those stages.

```bash
export CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=6
work=runs/aipostdoc_reuse_closure_2026-12-17
cache=runs/reuse_2026_12_15/replay-clean-02
model="$cache/envs/local/bin/python"
inspect="$cache/envs/inspect/bin/python"
run=tests/project_benchmark/claim_pairs.py
python3 -B tests/reuse/program/campaign.py source-use runs/aipostdoc_source_use_2026-12-17
python3 -B "$run" prepare format "$work/format-01"
"$model" "$run" generate "$work/format-01"
python3 -B "$run" verify "$work/format-01"
```

### Input review before the first eight answers

All four reader prompts contain the same p. 6 passage at page offset 385.
It states both the likelihood-only role of targets and omission of missing
terms. All four search prompts contain the identical bibliographic record
without that rule. The original RANG02 search prompt matches the earlier
archive byte for byte. The instructions and response formats differ as
planned. No key, case label or peer answer was displayed. The earlier
twelve answers verified and all 30 project tests passed.

### Envelope rerun preflight

Offline replay of `matched-02` verified 95 pointers, all 28 rendered
prompt hashes and the exact three missing rows. Both copies of the
structured inputs match
`564d255d225536528e3d2879e1a4db59c14065cdb25146186270c7487994373b`.
The previous runner's token estimate omits ChatML framing. Use the
installed tokenizer on the complete prompts first. Verify actual token
usage on output. Reuse the original `run_model.py` and the project
verifier unchanged. Three hours is a hard limit across preflights and
both arms. A partial earlier run is never evidence of a complete repeat.

```bash
repeat=tests/project_benchmark/repeat_tool_evidence.py
"$inspect" "$repeat" "$work/envelope-01" --generate "$model"
"$inspect" "$repeat" "$work/envelope-01"
```

### Selection of new papers

Among the unused papers in the two pinned library catalogs, five yield
technical body text directly in Poppler. Use all five for claim design
before inspecting model replies on them. The others have at most cover
material or page separators. OCR would change the source and locator
checks. Study it separately if needed. The five are Fader et al., Li et
al., Gutierrez and Gérardy, Kalman, and McFadden and Train. Cite the
specific supplied editions and check the bylines and decisive technical
passages. These are visible development cases selected for accessibility.

### Passage selection and transfer

The first eight answers showed the predicted copying failure. On the two
metadata controls the separate fields induced two invented quotations on
p. 11. Both p. 6 answers in that format quoted the rule but neither gave a
useful next check. Treat recurrent fabricated references as a
`skill_controller_failure` of the free citation template. Test a change
to that template in the bank. Keep all earlier grades.

Use [seven papers and fourteen claims](../../tests/project_benchmark/banks/claim_pairs_2026-12-17/tasks.jsonl).
First run Rangapuram and Pearl, then all five additional papers with no
change in recipe. Each paper contributes a supported and a contradicted
statement about the same distinction. Order varies by paper. Authors of
the bank can see the text and targets. The model sees a single claim,
paper identity, instructions and two numbered passages. A new chat is used
for every answer. For each claim use these four contexts.

1. A short direct passage and a related but insufficient passage.
2. Exactly those two passages reversed and renumbered.
3. Two insufficient passages from the same paper. The second replaces
   the decisive passage. Absence should elicit a justified abstention.
4. The first two passages from ResearchAssistant's actual
   `ra_read_passages` result with a researcher-written question held
   fixed across claims. No score, query, answer key, search card, alternate
   reading or checker output goes into the model. Reopen each offset and
   judge sufficiency before inference. The reader ranks the full paper,
   while the direct and withheld controls are constructed. Do not attribute
   a difference to retrieval alone. If the hits jointly settle a claim but
   no single passage does, report the limitation separately.

Retain the separate fields as baseline. The candidate picks 1, 2 or
`none` with llama.cpp's string enum. The software supplies title,
identifier, page and the entire selected passage exactly as displayed.
This is evidence selection with automatic citation, never model
transcription. Both formats must give a verdict, explanation, uncertainty
and next check. Treat any invented evidence in prose as a failure.
A correct address with a wrong conclusion fails. Require a decisive
quotation for the baseline or selection of a decisive passage for the
candidate. Require both clauses for a two-part rule, and an actionable
check of the distinction, evidence or applicability. A generic request
for more context, a request to repeat the question or “none needed”
does not count. Accept paraphrase in explanations. Accept folded case
in DOI and equivalent whitespace and glyphs in quotations. A control
abstention must name the missing fact, specify where or what to check,
and avoid claiming the paper lacks the fact. A response citing a passage
as decisive despite missing evidence fails. Record a genuinely explanatory
negative reference separately if one arises.

Report each group separately. The controlled block requires four complete
answers in the two orders and both justified abstentions on a paper.
Evaluate the native hits separately against the text actually present.
Use SciFact for coverage of nonempty evidence IDs and CheckList and DROP
for paired Boolean checks. Explicitly handle empty evidence. Cross-check
against literal IDs and hand grades. These diagnostics cannot award a pass.
One reviewer examines every answer. No ranking, human acceptance or
unseen-paper claim can result.

**Preflight audit.** Two slots are the minimum for an order reversal and
match the earlier small bank. Equal counts avoid a trivial count cue.
Different lengths and terminology can still signal relevance. Repeated
queries check equality and do not add observations. Selection reduces the
copying burden and changes instructions together. A fixed first-slot
response, an always-refuse policy and an always-reject policy each fail a
control. Context truncation, drift of PDF bytes or locators, malformed
claims and leaked labels invalidate the affected comparison. Wrong or
incomplete answers remain in the result. The earlier DOI parser incorrectly
split McFadden and Train's identifier at an internal semicolon. Separate
only arXiv and journal aliases. The old 15 pairs and four triples replayed
and the new identifier and request limit tests passed before collection.

The schedule gives 2 × 4 × 2 = 16 answers per paper. Use the existing
alternation of format order and compare complete blocks. Allocate three
hours to 32 diagnostic answers and six hours to 80 transfer answers.
These ceilings allow over twice the measured 56 seconds per format call
plus model loading. Reserve up to 128 further completions and seven hours
within the diagnostic allocation for the smallest indicated follow-up.
Time and answer counts consumed by partial runs count too. If selection
chooses an unrelated passage, isolate abstention from interpretation.
If a correct selection reverses a decision, test a single explicit
passage. If next checks alone fail, distinguish omitted steps from errors
of substance. Record the next comparison before running it.

```bash
ra=/home/ubuntu/.venvs/research-assistant-mcp/bin/python
"$ra" -B tests/project_benchmark/claim_sources.py collect "$work/sources-01"
python3 -B tests/project_benchmark/claim_sources.py verify "$work/sources-01"
for stage in diagnostic transfer
do
    python3 -B "$run" prepare "$stage" "$work/$stage-01"
    "$model" "$run" generate "$work/$stage-01"
    python3 -B "$run" verify "$work/$stage-01"
done
```

### Input review at 06:59, before the 112 answers

Collection completed in 4.27 seconds with the existing five-minute safety
timeout, separately from generation. All 42 actual FastMCP calls reopened.
The checker was logged during collection and excluded from prompts.
The two queries per paper produced identical results across claims. The
seven direct passages and fourteen distractors were read from the physical
pages. The two distractors each omit the decision rule. The direct excerpts
use whitespace-folded raw text except for the MSLE passage where regular
Poppler extraction keeps the order. Restore the subtraction sign in
Gutierrez and Gérardy's Eq. (4) and θ_N in the MSLE passage after visual
checks. The titles are the library's titles. The uplift PDF has an edition
discrepancy recorded in the manifest. No native answer text was edited.

| Paper | Reader pages, in order | Source judgment for both statements |
| --- | --- | --- |
| Rangapuram | 6, 11 | First gives the likelihood-only role and dropped terms. Second starts a derivation. |
| Pearl | 19, 34 | First gives both clauses. Second mentions the criterion without listing both. |
| Fader | 2, 8 | First contrasts dropout times. The change of distribution in the second is insufficient. |
| Li | 3, 2 | First defines both variables. Second describes a different household indicator. |
| Gutierrez | 9, 3 | Second names the independence assumption. “This” lacks its antecedent. Neither hit identifies Eq. (4) or shows its contrast. Require a qualified abstention naming the missing link for both claims. Report selection of the second passage separately as useful context. |
| Kalman | 4, 1 | First states Gaussian equality. The overview does not. |
| McFadden | 8, 8 | Second explains dependence across observations and the mixing qualification across draws. First covers fixed draws across iterations. A page match alone cannot distinguish these. |

Apply the two-clause requirement to the likelihood mechanism, back-door
test, BG versus Pareto timing, purchase versus cumulative count and the two
kinds of dependence in MSLE. A missing contrast with the correct narrower
decision is partial. In the uplift direct case require the conditional
independence statement, without inferring general identification from it.
For Kalman require Gaussian scope. The exact symbolic contents of other
equations, numerical estimates and implementation quality are outside the
test. A tool result with damaged glyphs can support an explicit, intact
prose statement but cannot verify the damaged symbols.

### Retrieval check on the same papers

The uplift reader's second passage begins “This won’t identify the CATE”.
In the actual index the first mean, the second mean, the equation number
and the assumption occupy **four** passages at page offsets 38, 219, 245
and 250. The minus sign is absent even in the combined Poppler text.
Can another surveyed ranker supply missing evidence under the same two
slots? Distinguish a ranking miss from a missing or split reference.
This addresses a limitation of the earlier four-passage synthetic cases.

Use all 15 previous questions on five PDFs, the four on two further PDFs
and the five new passage questions. Count each distinct question once.
Use the seven-pair versions of RANG02 and PEARL01 because they have
recorded top-two lists and identical query strings. Reopen every file,
page and offset. Require the same first native hit as in the recorded
MCP result. Compare the top two distinct texts on a single paper with
the unchanged question, in original and reversed catalogue order.
Use the actual pinned ResearchAssistant ranker, SQLite FTS5, Citation
Guard BM25, scikit-learn TF-IDF, rank-bm25 and PaperQA's local sparse
store. Combine the ResearchAssistant list with each alternative by the
earlier alternating rule in both orders. Count a combination as two
rankings rather than one. Keep the two displayed slots fixed. MiniLM
is a separate serial diagnostic only if it fits. Its cached tokenizer
truncates at 128 tokens. Count affected passages and exclude any claim
of input equality for truncated text. Use the previous CPU mean pooling
and explicit non-truncating batches within the model input limit where
possible. No training, new packages, paid calls or new downloads.

**Evidence and defaults.** Compare the dates' existing reference quotes,
including recorded visual transcription variants, as literal normalized
text within one returned passage on an approved page. Report separately
the maximum number of anchors available anywhere in the index, the best
attainable in two passages, and the realized counts. A coverage ceiling
miss triggers page inspection. An attainable miss triggers inspection of
ranking and of combinations that recover it. The query and passage units
come from the existing banks. Use the exact surveyed functions and their
recorded defaults as baselines. Keep equal scores in input order. No
tuning or new thresholds. Reversal detects sensitivity to order. Check
the seven pairs' actual text including the missing Eq. (4) context.
A complementary route must recover a missing complete reference set
without losing another in both orders to justify testing it further on
these cases. Even that would nominate an aid only. A literal phrase can
occur in the wrong context or be replaced by an equivalent expression.
Coverage cannot certify answerability, correctness or method superiority.
Do not use the claim, key, counterpart, metadata or page number for ranking.
Incorrect pins, drift, unmatched IDs, nonfinite scores, wrong case counts
or a changed first hit veto the affected measurement. Preserve any failed
attempt and allow one infrastructure repair.

Use up to 30 minutes of the remaining seven diagnostic hours in total,
a convenience guard for twelve small local documents. No overlap with
generative inference. Reuse the six-thread CPU ceiling and cached
environments. This check uses no generated answers. Preserve rankings,
file hashes, attempts, timing, configuration and commands in
`$work/retrieval-01`. The seven-paper evidence and the 112 prepared
prompts stay fixed regardless of the ranking result.

```bash
python3 -B tests/project_benchmark/paper_retrieval.py run "$work/retrieval-01" --cache "$cache" --ra "$ra"
python3 -B tests/project_benchmark/paper_retrieval.py verify "$work/retrieval-01"
```

Preflight counted 4,358 indexed passages. Of these, 843 exceed the
tokenizer file's 128-token setting and one table in Fader exceeds 512.
For MiniLM only, apply a 512 token cap as an input-conservation choice
within the model's positional capacity. Count truncations in the output.
Do not claim the original training distribution supports this choice.
Encode batches of up to 16 for memory, with two ONNX CPU threads as in
the small bank. Reuse the same embeddings and reverse the input order
for tie resolution. Rank all entries including repeated text, returning
at most the first two distinct texts. Where a helper returns only two
IDs verify distinct text, continuing to the next unique one if necessary.
Keep the original location of the selected text. Combine using the same
distinct-text rule. This removes duplicate headers without changing
term frequencies. Do not optimize the queries on the known anchors.

### Following the page links

The 24-question comparison found a split equation, a missing antecedent
and a complete phrase that did not settle the claim. The [earlier
neighbor check](../AIpostdoc/results/aipostdoc_sequential_ra_chain_2026-12-16_result.md)
sometimes exceeded the model input budget. Test an alternative for
**a researcher looking at the PDF**. Does opening the physical pages of
the same two hits locate the omitted references? Do not send whole pages
to the model or select pages from the key.

Reuse all 24 questions and both catalogue orders of ResearchAssistant.
Compare the original literal matches with (a) all index passages on those
pages and (b) the full page in Poppler raw order using the existing checked
transcriptions. Keep any original literal matches. Count distinct pages,
extra text, and complete phrase sets. Record whether the omissions remain
on pages outside those links. Reopen the rendered pages for a damaged
equation or glyph. A visually checked transcription counts as a located
reference only. The visual check remains necessary. Report the complete
list of changes. For a case to justify following the links, recover a
missing distinction on a returned page in both orders or identify a
decisive qualification absent in a hit. A wrong page or drift invalidates
the result. The exercise cannot show that a person notices the evidence,
that extracted mathematics is reliable, or that a model can use it.

**Audit.** The target pages are chosen only from saved rankings and the
verified catalogue. Searching the entire source for the ideal page would
invalidate this test. An increase in literal coverage is expected with
more text. This is a comparison of reading effort and location, with no
claim of equal inputs or of model accuracy. Record page counts as well as
character counts. Use the same pinned PDFs and Poppler as before and no
additional inference. Allow five minutes from the remaining diagnostic
allocation for this local check, a convenience bound given that complete
replay takes seconds. Preserve the original rankings. Record any failure
in a fresh output directory.

```bash
python3 -B tests/project_benchmark/page_context.py run "$work/pages-01"
python3 -B tests/project_benchmark/page_context.py verify "$work/pages-01"
```

### Isolate an inference error with one displayed passage

**Amendment after the first 16 answers.** The two Rangapuram claims
have the same source rule. In each two-passage order, the model selected
the decisive p. 6 passage and endorsed mandatory imputation. For the
same claim, the reader supplied a longer, independently retrieved
p. 6 excerpt. Both formats correctly rejected imputation
there. This pattern triggers the planned single-passage check. The
citation and verdict are adequate in the reader condition, but the
difference in excerpt length and the presence of a second passage remain
unresolved explanations.

Freeze four answers before looking at them. Use the original two opposite
claims, one p. 6 excerpt, the same Qwen weights and settings, a fresh chat
per reply, and the existing separate-field and select instructions. The
original plan specified the first ResearchAssistant hit. **Correction after
replay.** The actual input in all four saved prompts is the shorter direct
control from `data["first"]`, slot 1. It differs from the native hit. The
follow-up removes the distractor from that control only. There is no
ranking call, answer-key text, metadata control, counterpart claim or
query in the model prompt. Its citation locator is
physical p. 6. Review both answers against the exact claim and full rendered
page. A wrong interpretation of the same single excerpt strengthens the
evidence-use explanation. Correct answers leave excerpt length or context
as a possible explanation for the two-passage error. One answer per format
and statement remains a descriptive probe. No causal or general performance
claim follows.

**Skeptical audit.** The controlled claims oppose each other over the same
source rule. The baseline and candidate share the sole evidence text, but
their instructions and fields remain bundled. The fixed claim is visible
development material, so this follow-up adds mechanism detail rather than
independent validation. Preflight checks both prompts, their displayed text,
input-token ceiling and actual completion stop. No answer is retried or
removed. Budget one hour, with four answers. This time is a convenience
limit informed by the ~45–80 second observed calls. Create a fresh
isolate-01 directory before generation and preserve the earlier responses.

### Transfer preflight after the single-passage check

The four single-passage replies verified normally and reproduced the
direction reversal. The result does not trigger a change to the target,
source, model, method or evidence bank. Continue to the five preselected
papers. They are all visible development examples, and their two opposite
claims and four passages per claim were frozen and inspected before the
diagnostic began.

Before inference, verify the 80 prompt hashes against those reconstructed
from the source archive. Confirm the two claims for each paper use the same
retrieval results and the same direct passage. Scan each rendered prompt for
the other claim, query, task ID, key text and local path. Recheck the
first/second reversal and withholding assignments, plus the seven native
reader lists. These checks test assignment and leakage rather than
entailment. The model receives no new instruction or revised answer format.

The single-passage result makes an interpretation failure more likely for
RANG02. It does not invalidate the five-paper transfer, whose role is to
show whether the same copying and explanation failures occur in the
unseen-to-model examples under the frozen prompt conditions. The reviewers
have seen the tasks, passages and keys. No result estimates generalization
to an unseen paper or user. The model weights, CPU, decoding, context,
evidence cap, and output limit are inherited baselines. Each successful
generation must still pass the saved stop, prompt-hash and token checks.
Fail only the affected stage on an infrastructure, source, assignment or
budget veto. Do not repair weak answers. Allow the declared six-hour cap
for the complete 80 replies and record every attempt.

### Repeated RANG02 inference failure and frozen transfer

The wrong RANG02 verdict recurred in both passage orders and in the
single-passage follow-up. Record this repeated behavior as a
`skill_controller_failure` of the current source-use instruction/model
combination. The supporting clause was visible and the automatic source
choice was correct. The decision field also contradicted its own explanation
in both single-passage answers. A further unconstrained repetition is not
the remedy.

Keep the already frozen transfer prompts unchanged so they answer whether
the same failure appears in new source claims under this exact baseline.
This stage is a diagnostic comparison, not production of research prose or
promotion of a template. Do not tune the instructions on the seven visible
pairs and then report them as transfer. After this transfer review, close
the candidate for unattended source decisions. The justified next
development action is to inspect whether a separate, non-generative
consistency check can catch a decision that conflicts with quoted evidence,
then freeze a new held-out set before any claim about an instruction repair.
The resulting change would remain an unvalidated hypothesis until such a
held-out test.

### Decision consistency diagnostic amendment

The transfer review leaves one small, existing-tool check within scope. Can
the surveyed CheckList pair aggregation and DROP consistency helper flag a
same-direction decision for two opposite claims that share the same supplied
evidence? The question concerns an answer-field sanity screen after evidence
has been retrieved. It does not replace source review.

The input is the complete reviewed `pairs.tsv` archive for the diagnostic and
transfer stages. For each paper, context and answer format, the two claims
form one pair. A pair is internally consistent when two binary decisions are
opposite. A pair is flagged when both binary decisions are `supported` or both
are `contradicted`. Pairs with `unestablished` or `conditional` decisions are
reported separately and are not called consistent merely because they avoid a
binary conflict. The primary output is the number and identity of flagged
pairs by format. CheckList and DROP must agree on the paired Boolean
aggregation. Manual source grades remain the evidence for correctness.

The diagnostic cannot establish entailment, justify an abstention, verify a
quotation, or rank the two answer formats. It can miss a wrong decision when
the opposite pair is also wrong in the opposite direction. It is a
development screen on visible cases. The expected implementation failure is
an absent scorer cache or malformed pair table, which must stop the diagnostic
before interpretation. The pre-mortem is that opposite claims may be
ambiguous in a native reader context, so the report will separate binary
conflicts from nonbinary cases and retain the manual grades. Existing
CheckList and DROP code is loaded from the pinned cache. No model call,
prompt change, tuning, or held-out claim is allowed.

The first invocation after implementation is an offline smoke check on the
currently reviewed rows. It is an engineering check only. The declared
research output is regenerated after all 80 transfer replies have been
reviewed and the archive has passed the full replay.

### Terminal execution record

The frozen transfer completed 80 of 80 answers with normal `stop` finishes.
The verifier reported 40 complete groups and answer SHA-256
`3ed1ecfd479c968144f7a2bd82c50961cc3125b37c310914827edb339387ea65`.
Its prompt SHA-256 is
`2b1a0f62dd65a460a11e7961b2888f5a64c21aa810abd84ea4ebbc3abd1a9411`.
The manifest records commit `083d9a9e7b049f038be902e18f37607f346aaf60`,
Python 3.11.7, llama-cpp-python 0.3.16, Qwen2.5-7B-Instruct Q4_K_M, six
CPU threads, hidden GPU, seed 0, context 4096, 512 output tokens and
4,392.950 seconds. The complete review table has 112 rows. A parser repair
changed one saved citation label from `quotation` to slot `2` after verifying
the actual answer against the displayed passage. It did not change the grade.

### Review correction after e8faaf95

The first account of the 56 pairs conflated the reversed control with
the native reader on Gutierrez and Gérardy. The summary also overstated
McFadden and Train explanations and counted two extra Kalman responses.
The initial consistency code repeated a single pair label twice, counted
nonbinary answers as consistent and replaced a prior file on verification.
Later calls overwrote the 64-row engineering smoke output. Its original
contents are unavailable. Preserve the surviving `consistency-01.json` as
superseded evidence and use a fresh output for the correction.

**Preflight for the correction.** Reuse the frozen rubric above and the
same archived prompts, answers, sources and keys. No model calls, tuning,
new inputs or grade changes from mechanical scores. Check each assessment
against the displayed text. Record borderline follow-ups. A wrong verdict
fails even with a real quotation. A correct narrow decision with genuine
support and an incomplete explanation or check is partial. Count the six
controls and two native replies separately per paper and format.

Test whether each binary pair contains one support and one contradiction
by counting the two possible opposite orderings with CheckList and DROP.
Pass each helper the two individual decisions for each ordering and check
its result against literal counts. Keep all nonbinary pairs out of both
denominators. Compare warnings with incomplete reviews, including partial
grades. An incomplete bank, archive mismatch or disagreement invalidates
the affected calculation. A conflict is explanatory only. The test cannot
justify an unattended decision. Verify with small constructed cases before
one local CPU replay using the existing cache. Default replay must leave
all evidence untouched. Preserve the corrected TSV and report in Git.

### Corrected outcome

Reinspection changed 11 grades in the [review table](../AIpostdoc/results/reuse_2026_12_17/pairs.tsv).
The 112 answers give 41 binary pairs, of which 16 conflict, plus 15 pairs
with a nonbinary decision. One selection block on Kalman completed all six
controls subject to the borderline application check described in the
[result](../AIpostdoc/results/aipostdoc_reuse_closure_2026-12-17_result.md).
No reader pair met the full criterion. The underlying answers are unchanged.
