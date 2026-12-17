# Source use review records

The TSV files contain one row for every reviewed answer. The reviewer resolved
each quoted reference to the supplied passage or recorded the passage selected
by the model. The answer SHA-256 links the grade to the local ignored run
without publishing generated answers or PDFs.

- pairs.tsv covers the 32-answer diagnostic on Rangapuram and Pearl and the
  80-answer transfer on five additional papers.
- isolate.tsv covers the four one-passage Rangapuram answers.

The completed transfer archive is
`runs/aipostdoc_reuse_closure_2026-12-17/transfer-01/answers.jsonl` with
SHA-256
`3ed1ecfd479c968144f7a2bd82c50961cc3125b37c310914827edb339387ea65`.
The final reviewed table has 112 rows. A citation parser correction that
recognizes whitespace around a PDF line-break hyphen changed
`FADER01B/second` separate from the placeholder `quotation` to displayed
slot `2`. The answer, hash, grade and failure reason are unchanged. Full
replay now verifies all rows and the 80-answer archive.

The post-review structural screen is in the ignored run file
`runs/aipostdoc_reuse_closure_2026-12-17/consistency-01.json`. It uses the
pinned CheckList and DROP helpers to flag same-direction decisions for an
opposite-claim pair. This screen is a warning diagnostic. It cannot establish
entailment or justify a missing-evidence decision.

One reviewer had access to the frozen claims, passages, full source PDFs and
answer key. Grades are manual readings under the dated plan. Citation
matches, verdicts and the included SciFact, CheckList and DROP functions
validate separate mechanics. They do not grade entailment or provide
independent human ratings.
