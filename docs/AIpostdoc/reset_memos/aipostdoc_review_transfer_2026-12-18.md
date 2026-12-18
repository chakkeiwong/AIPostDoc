# AIPostDoc handoff for automated review

**18 December 2026, Shanghai.** Work in `~/python/AIPostDoc` on `main`.
The [master program](../../plans/aipostdoc_reuse_master_2026-12-15.md)
and [result](../results/aipostdoc_review_transfer_2026-12-18.md)
supersede the 17 December request for first replies. The
[development plan](../../plans/aipostdoc_review_transfer_2026-12-18.md)
finished its comparison and repair schedule. It used 399 local calls
and 12,128.25 model seconds. The unused call was reserved for a technical
retry. Do not reuse the dated launch commands for a new study.

## Start with the evidence

```bash
cd ~/python/AIPostDoc
export CUDA_VISIBLE_DEVICES=-1
C=tests/reuse/program/campaign.py
python3 -B "$C" replay-review
python3 -B "$C" replay-review --stage fresh
python3 -B "$C" replay-review --stage report-copies
python3 -B "$C" replay-review --stage report-followup
python3 -B -m pytest -q tests/project_benchmark tests/reuse/program/test_master.py
```

The [case table](../results/reuse_2026_12_18/cases.tsv) links stage and
row to scores. For a specific case the stage output includes choices,
expected fields and the record positions. Follow-ups include the actual
withheld reply. `--frozen` retains historical page support. Normal replay
uses the [additional source checks](../../../tests/project_benchmark/banks/report/source_audit.json).
The old exercise archives misnamed required unknowns as abstentions.
Both offline summaries count observed abstentions separately. The
[guide](../../../tests/project_benchmark/README.md#replay-the-first-replies)
explains how to reproduce the checks with Python and Poppler.

The original logs, prompts, paper library links, score archives, rendered
pages and verification logs remain under
`runs/aipostdoc_review_transfer_2026-12-18/` or the predecessor runs
named in the [manifests](../results/reuse_2026_12_18/manifests.json).
Use report preparation 04 for local archive replay. Preparations 01–03
are historical. Replaying the frozen preparation checks script hashes.
Preserve those files when preparing any new comparison. Run a new study
under its own path and keep these development cases visible.

## What to carry forward

* **Finding evidence.** The expanded search reached all 24 reference sets
  on the visible papers at a cost of 175 page visits across two catalogue
  orders. The original linked union took 49 visits for 18 sets. A matched
  string can still contain a broken formula. Keep page images available.
* **Checking an inference.** Among 144 first replies, 33 got the decision
  and citation right. Only two passed all six fields, both on missing
  facts. The stricter screen rejected eight solely for the next action.
  The calculator recovered all 144 decisions and citations under supplied
  rules. It has no authority to grade unrestricted explanations.
* **Using evidence.** The evidence-first prompt got more decidable
  verdicts right but made 46 unsupported decisions on 52 unknown cases.
  Neither prompt passed any complete topic. Pooling them or selecting
  a reply after checking the key would change the test.
* **Reasoning from the report.** With the correct M17 pages in hand the
  reader passed three of 24 decision and citation pairs and zero full
  replies. A labor claim and its paraphrase got the right verdict while
  assigning the restriction to firms instead of households. No complete
  source-copy triple passed. All nine revisions still abstained.

## Next discriminating test

Use [the topic guide](../../../tests/project_benchmark/README.md#add-a-topic)
to create one new development example with an existing operation.
Freeze the facts, a case where the condition applies to the other
subject, a faithful paraphrase, both question directions, record orders,
an omitted rule and a separately identified incomplete-coverage control.
Use a fresh budget and keep action disagreements separate from unsupported
claims. Do not ask for a new human grade on each reply.

Compare the existing first answer with the same model given only the
calculator's matched values, visible positions and missing-input flags
in addition to the original records. Keep the target decision, answer key
and explanatory choices out of the calculation supplied to the reader.
On the omitted-rule cases restore the same evidence twice, once with the
prior reply and once in a fresh context. Require correct revision, scope,
qualification and explanation, with all variants retained.

If the independent fact check disagrees, repair the test first. If the
reader uses the computed facts yet transfers the condition to the wrong
subject, focus on inference. If the facts resolve the failure, test
extraction on another unseen development subject before generalizing.
An unexplained difference between the two restoration routes also calls
for a control for prompt length and instruction wording.

The six-field keys apply to these structured alternatives. Free responses,
automatic construction of defensible keys and whole-report reasoning remain
open. Preserve M7, keep H7 paused and leave R1 open. No confirmatory data,
final reader or PI acceptance, benchmark selection or industry construction
belongs to this completed development run.
