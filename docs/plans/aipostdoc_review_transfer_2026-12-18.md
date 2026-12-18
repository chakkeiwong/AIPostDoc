# Can automated review catch a wrong inference in a first answer?

**18 December 2026, Shanghai.** [Master program](aipostdoc_reuse_master_2026-12-15.md).
The user allocated up to 27 hours from 03:55:25 to **19 December 06:55:25**.
Base revision `1f9dec02`. The [decision](aipostdoc_review_transfer_2026-12-18.json)
retains the existing protocol over a conflict warning or self-grading. Its
ordinal scores are planning judgments. The [result](../AIpostdoc/results/aipostdoc_review_transfer_2026-12-18.md)
records attempts and decisions. The [handoff](../AIpostdoc/reset_memos/aipostdoc_review_transfer_2026-12-18.md)
summarizes the remaining work. The sections below retain the sequence of
preparations, amendments and checks at the time each decision was made.

## Audit and research intent before launch

The last comparison closed retrieval and response-format tests on visible
papers. Its deadline and paper prompts belong to that study. The current
master has four outstanding questions. A planted error proves only that a
checker reacts to a known change. A clean reply can still misapply a
condition. The old transfer review found this four times in McFadden and
Train. The 112 replies lack the new fields, so retrofitting them would
confound reformatting with inference. Test the same new reply twice.

| Question | Baseline | Experiment and primary test |
| --- | --- | --- |
| Can a check find a wrong qualification despite the right citation and verdict? | Decision and exact evidence positions | Also require correct reason, scope, next check and conclusion. Count additional failures and name the exact field on the same replies. Examine the displayed evidence in every additional failure. Verify independently derived positive cases, wrong-subject swaps and justified abstentions. |
| Does the response survive changes of fact, question, order and missing evidence? | Station and measurement examples, then seven original subjects | Freeze two new subjects with the existing comparison operations. For each report full and two-field successes, field errors, omissions and all 12 variants. A topic passes only if all 12 pass. Retain first replies and a separate repair. No general transfer or model ranking follows. |
| Can existing searches supply the missing evidence? | Verified ResearchAssistant two hits followed to their physical pages, both catalogue orders | For all 24 questions expand without keys by neighboring pages and by deeper rankings on distinct pages. Report added pages, characters, exact anchored sets and remaining gaps. A set needs every original phrase on its allowed page. For unresolved references locate and visually check the source in a separate keyed audit, never counted as search success. |
| Can a reader recover the M17 argument from the report alone? | Existing five exact sequence checks on two PDFs | Use only text from the 118-page report as the retrieval corpus for a fresh local chat per question. Freeze the questions, source expectations, competing choices and edited copies before inference. Check the puzzle, alternatives, discriminating evidence, limits and next decision, with a cross-section item. Include faithful paraphrases and decisive scope changes. Require the right inference and supporting location. Compare retrieved and supplied text to separate search loss from reading errors. |

The extra four fields test adherence to a prepared key. They are a stricter
subset by definition. Extra rejections are useful only when defensible
against the displayed records. A shared scoring error or a choice that
admits two readings invalidates that case. The scorer has no authority to
approve unrestricted prose. Report current evidence separately from prior
exercises. Keep the entire bank developmental. No use of confirmatory data,
selection of an industry model, default promotion or R1 acceptance.

## Assumptions, failure modes and repair

* Retain the cached Qwen2.5-7B-Instruct Q4_K_M and llama-cpp-python 0.3.16
  from the source study, not a model search. Inherit greedy seed 0, ChatML,
  4096 context, 128 reserve, six CPU threads and zero GPU layers. This is a
  repeatable local baseline. Verify both shards, merged weights and token
  counts. A fresh chat receives only one question, never the key or its twin.
  Use constrained option labels to avoid confusing copying with reasoning.
  The application maps labels back to the exact visible text, attaches the
  opaque task ID and keeps the raw choice. Check the map by round trip.
  Constrained answers can be cued and say little about fluent synthesis.
* Twelve comes from three conditions by two question directions by two
  evidence orders. New topics are convenience stress tests with independently
  specified keys, explicit limits and distractors. Keep the visible choices
  fixed within each topic. Mark suspected alternate readings before use.
  Keys, sources and answers remain separate. A missing record should trigger
  a precise request, even when a different complete record leaves a fact
  unknown. The scored evidence positions refer to displayed text only.
* If any topic fails, rerun every variant for affected topics in a separate
  evidence-first format. Choose evidence and its reason before the verdict,
  explicitly distinguish absence from a negative and ask which subject
  carries the restriction. Keep evidence and options unchanged. This tests
  the instruction and order together. Also compare both on an unused third
  development topic, defined before its first answer. Record regressions as
  well as recoveries. If errors persist, test whether the existing independent
  calculation can settle them with the recorded facts and what it cannot
  decide. Do not select the better reply per item or silently recycle cases.
* For retrieval, reuse page links and the existing lexical tools. Compare
  one and two page radii and successively deeper page ranks, convenience
  diagnostics of reading cost. The previous 18/24 sets and 47 phrases must
  reproduce before comparisons. Searching with references open is a source
  check only. An exact match may hide a damaged formula or missing antecedent.
* M17 exceeds a single model context. Give a retrieval-assisted reader access
  to all pages through an index. A supplied passage control tests local
  understanding. Preserve all unmodified sources. Use a separate preflight
  specifying pages, contrasts and scoring before the report run. A model
  can rely on plausible choices without reading. Use withholding, reversal
  and paraphrase to challenge it. Selected answers cannot measure pleasure
  in reading or prove autonomous long-document synthesis.

**Vetoes and stopping.** Any false support, wrong scope, invalid inference
or unjustified answer blocks unattended use for that task. It triggers the
repair above. Token overflow, bad source identity, key leakage, broken
controls, incomplete manifest or malformed output invalidate the affected
comparison. Preserve partial evidence, fix a local cause, and retry in a new
directory. Stop that comparison if still invalid or out of budget. Continue
independent work. Timing, tokens, page counts, parser success and raw
differences are explanatory only. Report counts by topic and case. One
greedy reply per item on related variants cannot support statistical ranking.

## Execution and limits

Keep versioned attempts under `runs/aipostdoc_review_transfer_2026-12-18/`.
Use the existing local environment, CPU only with devices hidden. No new
installs, paid calls, uploads, network inference or overlapping model runs.
Only the requested Git operations leave the workspace. The previous 80
longer answers used 4,393 seconds. Conservatively allow 18 hours total
local model wall time within the user's window. Cap all calls at 400,
including partial attempts, enough for 132 initial cases, up to 132 repairs,
24 reserve-topic calls, up to 80 report calls and 32 infrastructure retries.
These are convenience ceilings. Each stage records its elapsed time,
version, inputs and attempts. Preserve at least the last hour for checking
and delivery. Stop earlier when the declared comparisons, repairs, review,
handoff and push are complete. Do not fill time with fresh case selection.

Run from the repository root with `CUDA_VISIBLE_DEVICES=-1`.
Use `python3 -B tests/reuse/program/campaign.py transfer` for preparation,
generation and offline replay, `review` for the original controls and
`claim-pairs` for the old evidence. Run the two mission validators, focused
tests and the maintained CPU suite, then check the Git diff. The exact
launch commands and stage inputs will accompany each result.

## Page expansion, before the new search

Use the existing pinned ResearchAssistant ranking and the original query.
Start from its two passage hits. Retain those pages and compare adding
their immediate neighbors or the next distinct pages in rank order.
Compare these at equal page counts for radii one and two where ranks
permit. Also alternate the two lists at the same budget to test whether
nearby context and remote hits complement each other. Report actual visits
if ranks run out. A separate diagnostic follows up to eight additional
ranked pages (twice the common four neighbors at radius one). Freeze all
selections before joining the source reference sets. Keep any remaining
source lookup with the key separate. Compare literal phrase coverage
using the same indexed entries and raw pages as before. Count raw reading
volume once per page per question. Verify the six problem cases visually
even when all phrases match. Reuse Poppler and the saved ResearchAssistant
snapshot. No third-party text leaves the local library.

## Audit after the first two topics and page replay

All 24 first decisions abstained. The raw replies parsed, the choice tables
round-tripped and the prompts contained the displayed records. Continue the
prespecified order repair, reserve topic and earlier cases. Do not treat a
choice of plan as uniquely necessary when two actions might be useful.
Report exact agreement with the proposed next step separately from factual
errors. In the earlier trend exercise a sufficient condition alone did not
license the converse. Before its first inference, state both branches in
the transfer copy only. Keep the two earlier survey releases intact. For
the clinic exercises distinguish a record missing from the display from
incomplete coverage in a record that is present.

The remaining reverse-order policy miss has multiple top passages matching
the same terms. Test the union of both radius-two selections for **all**
questions with no per-question selection. Also test the union of the
original linked pages and radius-one selections. These combine two searches,
so charge both and count distinct pages read per question. Compare with
each single order, retain the failures of those searches and report the
incremental pages and characters. This is a post hoc repair on known
papers. A complete reference set cannot establish correct interpretation.
Use `expand-pages` in a new directory and replay the old format separately.

## Report-only decision protocol, frozen before inference

### Research intent

**Question.** On the fixed M17 report, can a retrieval-assisted local reader
select a report-grounded decision and cite the page that supports it? Does
checking reason, scope, limitation, next check and conclusion expose errors
that the decision and citation alone miss? Do paraphrased questions preserve
the answer, scope changes change it when warranted, and withheld passages
elicit a request for the missing report evidence?

**Comparators.** Use the current pinned ResearchAssistant page ranker to
select two pages from the complete 118-page PDF. On the same questions and
answer choices, compare those pages with the complete decisive page supplied
directly and with a prespecified, nondecisive report page. The last condition
checks whether the response treats absence from the displayed excerpt as a
retrieval gap. Each prompt starts a fresh local chat.

**Pass criterion.** This is a development diagnostic, not a promotion study.
Preserve all 24 first replies per evidence condition. Score decision and page
citation against the preverified decisive page set. When only one of several
full-review sources is shown, use the smallest verified page group that
supports the verdict. When the complete source set is shown, the citation key
includes every page required by the full rationale. Score all six fields only
when the shown text supports the full answer or when no decisive text is shown
and the correct response is to request it. If the verdict is
supported but a complete explanation needs another page, record a
verdict-only case and do not force abstention or count the unscorable full
fields as errors. Report paired case-level differences and classify each
scored failure as retrieval omission, decision error despite sufficient
decision evidence, citation error, or reason/scope/qualification/action/
conclusion error. Validate both page sets against rendered pages and scorer
controls before inference. A task-level full-review pass requires every
scored field to agree. No overall pass licenses long-document comprehension
or R1 acceptance.

**Vetoes.** Stop and repair affected cases if the PDF identity changes, the
question or answer choices leak keys, a supposedly decisive page does not
support the key, withheld passages contain the answer, a prompt exceeds
context, an output is malformed, or the ranker does not use all 118 pages.
Keep earlier attempts. A failed candidate triggers a separate evidence-first
repair and a fresh unused report topic if time remains.

**Explanatory measures.** Page rank, visible characters/tokens, response
time, abstention frequency, and raw score differences explain an outcome.
They cannot rank methods or establish performance outside these cases.
There is one deterministic first reply per question and the variants share
text; do not infer statistical superiority or independent observations.

**Nonclaims.** The answer options are visible and can cue responses. The
test measures constrained extraction, attribution and scope under retrieval.
It does not measure open prose, autonomous long-context synthesis, human
readability, pleasure in reading, general writing ability, the full AI
Junior PI mission or M17 acceptance. No confirmatory data, R1 decision or
industry-model construction is in scope.

### Defaults and skeptical preflight

| Choice | Provenance and status | Why it is used | Failure and earliest check |
| --- | --- | --- | --- |
| M17 PDF, 118 pages | Existing active regression candidate; fixed development target | The master program's open report-reasoning question names this document | A stale or changed PDF invalidates the run; verify its SHA-256 and page count |
| Two ranked pages | Existing ResearchAssistant setting; convenience hypothesis | Fits a small local reader prompt and tests the current search step | The answer may require a third page; inspect selected excerpts and compare the supplied-page control |
| ResearchAssistant ranker | Pinned source snapshot from the existing retrieval study | Tests a surveyed local tool already in the repository | Keyword ties and extraction noise can misrank; hash source, expose selected pages, replay, and inspect false misses |
| Qwen2.5-7B Q4_K_M, greedy seed 0, 4096 context, six CPU threads | Inherited from earlier local work, baseline only | Reuses verified weights and keeps the run local and bounded | Model-size, prompt-format and deterministic decoding choices limit transfer; verify weights, token counts, runtime and CPU hiding |
| Constrained six-field answers | Existing review protocol; convenience measurement | Allows decision/citation and full-field scores on the same first reply | Choice wording can cue answers and limits prose; balance correct positions independently by field, preserve every option, report each field, and make no open-answer claim |
| 24 questions: eight report findings with a faithful paraphrase and a changed-scope question each | Convenience development bank, keys checked on report pages before use | Exercises repetition, paraphrase and scope sensitivity without using confirmatory data | Topics are not independent or held out; report per-topic cases and do not estimate population accuracy |
| Three evidence views per question: two retrieved pages, decisive page(s), fixed nondecisive page | Designed contrast; page identity audited before generation | Separates page search from using supplied evidence and from a deliberate evidence gap | A nondecisive page may still contain a substitute answer; audit every withheld page and correct the key before launch |
| One first answer per cell; up to 400 total campaign calls and 18 model-hours | Inherited remaining campaign caps, convenience ceilings | Bounds the authorized local work while leaving time for verification | These are resource limits, not evidential thresholds; count every attempt and stop only at a stated validity issue, budget or user deadline |

**Skeptical audit.** The ranker is deterministic lexical retrieval. It can
select a relevant but insufficient page, and PDF text extraction can corrupt
equations or symbols. The displayed answer options expose candidate
reasoning, so a correct selection does not establish fluent or unaided
reasoning. The same report and related variants are repeatedly used, and one
greedy model supplies all answers, so these results are descriptive. The
supplied passage arm is the discriminating check for model-side interpretation;
the withheld arm checks handling of an evidence gap. Before launch, verify
the source-page propositions on rendered pages, confirm that withheld pages
do not contain substitutes, run scorer mutation controls, hash the full
corpus and ranker, and preflight every prompt under the context limit. No
weak baseline, proxy metric, old answer, or incomplete artifact is used as a
pass criterion.

**Artifact contract and stop rule.** Store frozen questions, source-page
keys, rank selections, all prompts and raw replies separately under
runs/aipostdoc_review_transfer_2026-12-18/. After inference, store replayable
scores, manifests, the per-case decision table, the updated master program,
result and reset handoff. Stop the campaign once the first and repair banks,
three evidence views, focused and maintained checks, bounded interpretation,
handoff and Git push are complete, or at the user deadline. Preserve any
unresolved executable frontier with its next action.

### Skeptical re-audit and corrections before inference

The implementation review found four defects before any report prompt was
sent. The score detail loop displayed the last decoded answer on every case;
score_predictions now binds each visible answer to its own opaque case ID,
and a two-case regression plus one-field mutations test every score field.
All four correct explanatory options originally occupied the same letter
within each variant. Independent deterministic rotations now put each
field's correct answer in each of four positions exactly six times over the
24 cases. The cross-section rationale named PDF pages 1 and 112, which
advertised its own answer; the page numbers were removed from the option.
Finally, the procurement-clock rationale referred to performance bounds and
File C accounting states that page 62 does not establish. The decisive set
now requires pages 62 and 63. Both pages were checked in the rendered PDF.

The first ranker identity check also queried AIPostDoc's Git database for a
ResearchAssistant commit. That check was from the wrong repository. It now
binds the copied ranker file's SHA-256 to the saved retrieval run's pinned
source revision. The ranker hash is
f0a1a34688a706ebcd98db71727365fbaed295d5f46f1cdf879627be3cf7d10b;
git show d9f53a12ee4394b629f64d9886789d97742cbb49:src/research_assistant/query/research_tasks.py
in the ResearchAssistant checkout produced the same hash. The portable
protocol tests use a small synthetic page fixture and do not require the
ignored retrieval snapshot, cached weights or a model. Thirteen focused
transfer/report tests now pass. The first source preflight correctly rejected
an anchor assigned to page 63 whose wording occurs on page 64. The anchor is
replaced by two sentences visibly present on page 63. This failed preparation
made no model calls and is preserved as report-prep-01. The true report pages,
retrieval-selected pages and withheld controls still require a separate source
audit before inference. No report model calls have run yet.

The ranked-page audit also showed that a single source threshold would erase
valid verdicts. Page 112 alone answers whether a model has been selected; page
1 is needed to explain the full cross-section connection. Page 62 alone
refutes a single procurement clock, while pages 63 and 106 give complete
schedule, accounting and timing qualifications through two report sections. The report's pages
59, 105, 111, 104 and 107 contain additional direct verdict evidence that the
two-page ranker can retrieve. The frozen bank now declares separate
decision-support and full-review page sets where needed. A correct verdict
with an incomplete explanation is scored on decision and citation, while its
four added fields remain unscored and the context gap is reported. Full review
is scored where the complete explanation is supported and on fully withheld
cases where abstention is required. The per-topic support anchors, including
the new summary-page alternatives, are checked against extracted pages; the
relevant pages were also rendered and inspected. Fresh preparation must
regenerate all prompts and keys from this revised bank before any inference.

### Final source audit and evidence-follow-up allocation

The final source audit found two key defects in `report-prep-03`, before its
first model call. Page 54's old anchor came from the paragraph above section
13 and did not support the sector-origin comparison. The key now anchors that
comparison to section 13.1 on page 54 and requires page 55 for the
relative-price explanation. The 93-percent hiring statistic and its limit are
on page 61. Page 59's statement that aggregate customer incidence is not
observed does not establish what the hiring statistic measures, so it no
longer counts as decision evidence. The two pages were checked against the
rendered PDF. The focused bank and score tests pass after these corrections.
The audit also found that page 106's later identification section repeats
enough of the event-clock distinctions to support the full clock explanation
when shown with page 62. The full-support key now accepts either pages 62 and
63 or pages 62 and 106. The retrieved base and scope cases show
62 and 106. The paraphrase shows 70 and 107 and supports the verdict alone. `report-prep-03`
remains historical and must not be scored against the revised keys. A new
preparation must regenerate the prompts, rank selections, keys, source audit
and token preflight.

Reviewing the runner also found that it hardcoded eight topics and the M17 and
ranker digests in Python. The report bank now supplies the document label,
PDF/hash/page count, ranker source/import root/manifest/revision/hash. The
runner loads the bank path recorded in a preparation and derives its prompt
count from the topic variants. Its current test bank still covers M17 only.
An offline one-topic bank fixture confirms that another topic can be added
without changing the builder. The 19 focused report/transfer tests pass. The
question paraphrases do not alter the source passage, so this run tests
question paraphrase and scope sensitivity on the report as written. Synthetic
edited source excerpts remain a separate development test and cannot be
reported as covered here.

The second code review found that a two-page support group could map to
descending displayed positions after retrieval reordered the pages. The
report answer key now sorts displayed positions as the prompt requires. A
scorer label also attributed a wrong rationale on a valid abstention to a
failure to request evidence. The class now follows the decision/citation
failure only, while the incorrect rationale remains a secondary-field error.
Both changes have targeted regression cases.

The eight fixed withheld pages were then read in full. They do not contain a
substitute answer to their assigned question. Page 52's statement that the
candidate does not authorize model construction does not supply the requested
next-step sequence. The test therefore retains the missing-evidence key for
that item. The primary retrieval, supplied-page and withheld-page arms cite
the physical M17 PDF pages listed in the prepared bank.

### Pre-inference amendment after final plan audit

No report inference has run. The final skeptical audit found a decision
distribution cue and a predictable answer-label pattern in the first bank
draft: every base claim was contradicted, and all field rotations followed
the same case index with a fixed offset by field. These can make a correct
answer easier to guess from the variant or another field. Before freezing,
four topics will use their narrower supported claim as the base and faithful
paraphrase, with the earlier broader contradicted claim as the scope change.
The remaining four retain the reverse order. This balances supported and
contradicted decisions within each variant type and across the 24 questions.
Answer-label positions will be assigned with independent deterministic hash
orders for each lettered field, balanced for the supplied answers. Keep
these orders identical across evidence arms. Decision words and citation
numbers retain their literal meaning in the prompt and decoding grammar.
Tests will verify the balance, the absence of fixed field offsets and exact
replay. The selected answer choices remain visible, so the result is still a
constrained development check.

The first actual corpus check also exposed a stale manifest path. The topic
bank pointed inside the ResearchAssistant source checkout, although the
completed retrieval manifest is at the retrieval run root. The bank now points
to the saved run manifest. With `CUDA_VISIBLE_DEVICES=-1`, the corpus check
confirms the pinned ranker revision, 118 pages and 24 ranked cases. The earlier
direct `report_preflight.py` invocation failed before loading the model because
that shell command omitted the worker's required CPU-only environment. It made
no inference calls. Preparation through the campaign entry point supplies the
worker environment and performs the exact prompt preflight.

The master program also requires a source-copy control. The main 24-case bank
changes the question and claim while keeping M17 text fixed. A separate,
pre-keyed 12-case set will hold each question fixed while presenting an exact
short excerpt, a faithful paraphrase, or a synthetic edited copy with one
predeclared scope change. It covers three existing report topics and a fourth
unused M17 topic about the Bloom comparator on page 98. The transformed copy
will be labeled as synthetic and will never be described as an M17 finding.
The original excerpt's page and wording will be checked against the rendered
PDF. This isolates whether the reader follows a change in the displayed
evidence; it does not test source discovery or establish report-level
comprehension.

### Final allocation and source check before the first report call

The draft allocation of 12 follow-ups left no separate comparison for the
evidence-first report repair. Use the following final split. The first
192 calls comprise 48 rail/water, 36 archive and 108 earlier first replies.
The additional 108 earlier repairs bring this to 300. The remaining 100
are convenience ceilings chosen to preserve complete triples.

* 72 first replies cover three arms of 24. Each case has identical
  answer choices across arms. Score a shortest complete citation set for
  the full finding where available. Otherwise require a shortest verified
  verdict set or an explicit request when the claim cannot be settled.
  Accept equally short alternatives. Separate missing evidence, verdict
  alone and full support. Count decisions, exact citations, additional
  errors and complete passes in each group.
* 12 source-copy replies use the incident industries, household labor,
  hiring and Bloom. Use the same question, claim, options, displayed
  position and neutral test-copy heading in each triple. Use raw PDF
  reading order for the table. Verify exact originals after whitespace
  normalization. Label all copies as potentially edited for the reader.
  Track the synthetic edits separately from actual report findings.
  Require the same correct answer for the paraphrase and a correct
  change of decision and fields for the reversal.
* Six evidence-first repairs repeat the entire labor and Bloom source
  triples after any failed report case. Labor tests the known confusion
  about the subject of a restriction. Bloom is a new comparison from a
  table, frozen before any report calls. Count paired recoveries and
  regressions. The repair applies only to these excerpts.
* Nine follow-ups use the exact roster in the bank, three of each
  question type across all eight topics. Give the keyed pages and the
  actual prior reply as text regardless of the first decision. Compare
  with the supplied first reply. Count requests separately from fully
  justified requests. A supplied page tests revision. It does not show
  the model can retrieve the page unaided.
* One call remains for a technical retry. Preserve partial results if
  further attempts cannot fit. Retain the 400-call, 18-model-hour and
  05:55:25 Shanghai inference limits. Never substitute a selected reply.

Reviewed all newly ranked pages including 20, 82, 91 and 116 in
`report-source-check-04`. Page 59 confirms household underemployment and
unconstrained firm demand. Page 58 gives the assignment mechanism. Page
61 also describes auction timing after participation. The clock limitation
now concerns dates of actual delivery and payment. Page 112 states the
joint question and the pending choice. Full cross-section support also
requires page 1 for why a positive aggregate can mask losses. Pages 7
and 114 lack the conditional sequence following selection. The prepared
retrieval split should be 15 complete, five verdict-only and four missing.
Check against rebuilt rankings. The report observations measure agreement
with M17 alone. None establishes the underlying economics independently.

**Correction to the first legacy count.** The original field named
`abstentions` counted expected unknowns. Of 108 replies the model abstained
81 times, 35 of them on the 40 unknowns. Two of those passed all fields.
The first replies passed the two-field screen 26 times. Replay must retain
the original files while reporting observed and required counts separately.
The 108-case repair proceeds under the original plan.

## Displayed-record check and portable replay

The instruction repair still fails on the new subjects. Apply the planned
calculation to every displayed exercise, including the omitted facts.
Use the declared operation, claim pair and capture expressions as the
topic specification. Discard original slot numbers, case IDs, answer and
advice keys, and choices. Locate each operand afresh across the displayed
passages, preserve its actual citation and distinguish an absent operand
from incomplete coverage. Reject duplicate matches. Compare both fields
with the frozen key only after calculation. Stress the check with changed
values, order, omitted inputs and duplicate facts. Reusing the expressions
and arithmetic shares assumptions with the generator, so also check the
displayed cases with a separately implemented calculation in the tests.
A discrepancy invalidates the affected check. Do not infer a disposition
on unrestricted prose, explanations or suggested actions from this result.

For distribution, retain compact label selections and page positions. Decode
and score them again from tracked bank data. Check against the local raw
records and original scores, including the historical count correction.
Test missing, reordered and altered selections. The portable replay verifies
scoring. It cannot regenerate search or inference. Stop when the declared
cases agree or record the specific discrepancy. These are deterministic
engineering checks in the existing CPU environment, with no new model calls.

### Source correction during retrieval, before scoring

The secondary audit on 18 December at 09:55 Shanghai found an omitted
full-evidence path for sector origin. Section 13.1 on physical page 54
states that the 2025 study compares aggregate multipliers by recipient
sector and distinguishes granular downstream incidence. The Mechanism
paragraph of §32.1 on physical page 104 states explicitly that, under
constant returns, the sector-origin channel disappears without a price
response. Inspected both page images and the extracted prompt text. Thus
[54, 104] supports the full answer just as [54, 55] does. Page 104 on
its own does not say what the aggregate multiplier comparison measures.
The two-page retrieval for the base question shows 104 then 54, so
require both records in ascending order. Page 54 remains sufficient on
its own for a verdict when full support is absent.

This was identified after launch but before reading the affected reply.
Keep the frozen benchmark and its original scores for exact replication.
Apply the source correction separately to every arm with the same pages
and replies, verify only the intended keys change, and report both.
No generation, ranking, candidate selection or prompt change follows.
The original 15 / 5 / 4 split is historical. The corrected split is
16 fully supported, four verdict-only and four absent, subject to the
rest of the source audit. One corrected case cannot establish transfer.

### Source sensitivity before the supplied-page answers

The rendered-page recheck found two more cases in which a single page
contains all necessary distinctions. Table 7 and §§17.2–17.3 on p. 63
give the posted notice, solicitation, binding action, performance bounds,
cumulative accounts and reporting lags. Section 13.3 and the discussion
of (85) on p. 55 give the multiplier comparison, constant-returns
qualification and distinction from customer effects. Both can support
the respective full replies on their own. Apply this shortest-path test
to all supplied and follow-up cases, retaining each frozen result as
recorded. The two-page sets remain sufficient. Distinguish an extra page
from a wholly unsupported citation. In a separate verdict-only diagnostic
also recognize direct restatements on pp. 7 and 111 for incidence, pp. 63
and 106 for event timing and p. 55 for spending origin. Record this as a
sensitivity analysis after launch and keep the full rationale requirement
for the primary comparison. In particular, p. 106 references administrative
actions and publication lags but p. 62 defines posted notice versus legal
action. Page 107 prohibits treating schedules as fulfillment but is less
explicit than the schema description. Report sensitivity to excluding
the retrieved clock paraphrase separately. These checks are specific to
the displayed pages and have no authority to change the original prompts.

### Post hoc check of contradictions within a reply

The retrieved and supplied replies sometimes combine a binary verdict with
a declaration that no decisive text exists. Test a structural warning on
the saved outputs only. For the controlled opposite claims, a positive
verdict requires the claim as the underlying conclusion, a negative the
opposite claim, and an unknown neither. For the report, a binary verdict
conflicts with an explicit gap in the reason, qualification or conclusion.
A firm verdict without any cited evidence is also a warning under this
task. Do not equate a request alone with a contradiction. Do not flag
an abstention merely because a partial citation exists. A verdict-only
display has no score for the four unassessed fields. Exclude it from this
comparison. Copies have no gap choices and are separate.

Use the existing consistency checks and the same exact six fields as the
comparator. Count warnings on extra rejections and on correct controls,
including justified abstentions. A warning on a complete reference
invalidates this proposed diagnostic. Consistent errors can escape.
These rules know the choices and opposed claims but no correct verdict,
source positions, or response grades. They are exploratory and do not
change any pass or trigger any model retries.

### Final review of verdict-only alternatives

The full page recheck confirmed an inconsistency in the auxiliary
verdict diagnostic. Page 104 distinguishes shock origin from customer
incidence and states the price mechanism. It does not describe the
aggregate multiplier comparison requested by the base and paraphrase
claims. Exclude 104 alone for those two variants in the supplement.
Retain it on the narrower scope question and retain 54 with 104 as
full evidence. Check the actual displayed sets and a single-page
control. Compare both score summaries and all individual grades before
and after this change. Leave frozen inputs, answers and scores intact.
