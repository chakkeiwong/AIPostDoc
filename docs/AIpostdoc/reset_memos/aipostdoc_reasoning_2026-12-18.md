# Restart the AIPostDoc reasoning study

Use `~/python/AIPostDoc` on main, base d1432788. Read the
[plan](../../plans/aipostdoc_reasoning_2026-12-18.md) and
[results](../results/aipostdoc_reasoning_2026-12-18.md).
The original and resumed queues share one budget and one run tree.
Do not rerun completed calls. Development only. Preserve M7 and the
earlier studies. H7 stays paused and R1 open. No industrial model,
new question decision, release, external inference or unblinding.

The dated work lives in `runs/aipostdoc_reasoning_2026-12-18/`.
Examine manifest status, attempts.log and answers.jsonl for each stage.
The replay-01 folder holds a copy of the eight pilot answers, excluded
from the budget. The original queue stopped before the single stage.
The second queue starts at single, then restore, coverage, papers,
papers-focused, report, system, short, short-system, open,
observatory-single and observatory. The six additional stages
are described in the follow-up section of the plan. Check for an active
process before resuming. Stop inference by 07:23:35 on 19 December
Shanghai time, or earlier at 600 calls or 36,000 model seconds.

The source-search comparison completed without inference in lookup-01
and lookup-02. The latter adds the declared filtering follow-up. Both
replayed and their compact files are in results/reasoning_lookup_2026_12_18.
The rendered sheet comes from the results section on forecasting. The
checker for the fictional report now has an independent table for
swapped inputs and the three policies. All 22 focused tests passed.
The code changes for incomplete fictional descriptions and rule pairing
affect offline summaries only. All model prompts and first grades
remain frozen.

At 22:26 Shanghai, 348 replies replayed. Observatory is the only running
model stage. On completion replay the 476 together, then run papers-short,
port-roles, observatory-roles, paper-facts, report-facts sequentially.
Require successful replay of 592 and eight remaining calls before names.
When exporting the complete archive use replay-reasoning --relations
--export-dir docs/AIpostdoc/results/reasoning_2026_12_18 so the separate
relationships comparison is included. It also uses the older replay,
including Poppler. Ordinary replay needs neither Poppler nor weights.

## Final closeout

The queue completed on 19 December at 07:10 Shanghai with 600 calls and
9892.35 model seconds. The complete archive was replayed after the final eight
name controls. The trusted CPU suite passed 1841 tests, with five existing
skips and 16 subtests. The focused reasoning suite passed 40 tests.

The resulting report records the bounded decision. The explicit parser and
calculation pass the declared port, observatory and cohort banks. Model fact
extraction still contains errors, and full six-field reasoning does not pass.
`replay_reasoning.py` now separates a syntactically valid extraction from one
that matches the bank reference parser applied to the displayed record. Only the latter is marked `safe` for this
bounded language. This is a repair of the unsafe composition path, not a claim
of open-topic understanding.

The active frontier is closed for this study. R1 remains open, M7 remains
protected, H7 remains paused, and the no-build boundary remains active. A future
agent should run one independently keyed unseen topic through the grounding
gate before proposing any default or product claim. Do not rerun the 600 calls.
