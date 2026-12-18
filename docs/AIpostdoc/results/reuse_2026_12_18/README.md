# Saved development replies and reference sets

The [result](../aipostdoc_review_transfer_2026-12-18.md) explains the comparison.
The [replay instructions](../../../../tests/project_benchmark/README.md#replay-the-first-replies)
work without the local model or paper library. These are public development
cases. Keep them out of any confirmatory sample.

| File | Contents |
| --- | --- |
| [cases.tsv](cases.tsv) | One row per answer in stage order. Rows start at one within each stage. The two scores use the audited citations. A six-field score of NA means the display only settles the verdict. Warnings marked NA were outside the internal consistency check. |
| [answers.jsonl](answers.jsonl) | The 399 original model responses with option labels, response IDs, timing, token counts and prompt hashes. Exercise IDs repeat across conditions. Match by stage and row in the table. |
| [manifests.json](manifests.json) | Original commands, revisions, input and output hashes, runtime, budget and local file locations for the 13 model stages, frozen report preparation and two page studies. Paths describe the original machine. Replay resolves tracked inputs from the checkout. |
| [ranked_pages.json](ranked_pages.json) | Ordered physical M17 pages chosen by the pinned ResearchAssistant ranker. |
| [pages.json](pages.json) | Page numbers, character volumes and zero-based reference indices for each within-paper search. The audit index covers the source pages after search. Each match can be recomputed from that index. Repeating retrieval requires the saved source library. |
| [summary.json](summary.json), [frozen_summary.json](frozen_summary.json) | Both replay the historical replies. The first includes alternative support identified after launch. The second retains the initial report citations. |

`positions` and `valid_sets` use one-based indices into the records
shown to the model. For example, with pages [106, 62] a citation of [1]
points to physical page 106. In source-copy rows the page is the origin
of the original excerpt. A paraphrase or reversal is a test passage and
cannot be quoted as the report's words.

In a stage total, `decision`, `evidence`, `rationale`, `qualification`,
`next_check` and `conclusion` count errors. The plural `decisions` and
`exact_citations` in the context breakdown count matches. `two` requires
the verdict and the exact citation set. `six` adds all four other fields.
`extra` counts two-field successes that fail a scored additional field.
`decision_with_support` allows any verified verdict path within the cited
positions, including a nonminimal set. With no decisive evidence it
requires abstention and no citation. In contrast tables, count a correct
pair or triple only where all required variants have sufficient evidence
for the assessed fields.

The [exporter](../../../../tests/project_benchmark/replay_review.py)
reconstructed these files from `runs/aipostdoc_review_transfer_2026-12-18/`.
Its optional `--export-dir` creates a new directory. It requires the
original archives. Ordinary replay reads only the checked-in files.
