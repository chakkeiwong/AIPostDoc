# Can automated review catch a wrong inference in a first answer?

**18 December 2026, Shanghai.** [Master program](aipostdoc_reuse_master_2026-12-15.md).
The user allocated up to 27 hours from 03:55:25 to **19 December 06:55:25**.
Base revision `1f9dec02`. The [decision](aipostdoc_review_transfer_2026-12-18.json)
retains the existing protocol over a conflict warning or self-grading. Its
ordinal scores are planning judgments. The [result](../AIpostdoc/results/aipostdoc_review_transfer_2026-12-18.md)
will record attempts and decisions.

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
