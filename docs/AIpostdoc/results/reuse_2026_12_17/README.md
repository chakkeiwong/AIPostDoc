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

### Corrected replay on 17 December

The [source review](../aipostdoc_reuse_closure_2026-12-17_result.md)
and the [table](pairs.tsv) at `0d2c96db` supersede `e8faaf95`. The 11
grade changes concern two Pearl, five Gutierrez and four McFadden
answers. All 112 saved decisions, locators, times and answer hashes
match the original records. The reviewed TSV has SHA-256
`9d2ff65bd8b09df6d3bfd86f7d19d3523d96fd2400d55c31ec2252f0e71429c7`.

From the repository root the first command checks the tracked records
using only Python. The second verifies the local source and prediction
archives with the cached environments. Both leave existing evidence
untouched. The last command saves a new timestamped diagnostic.

```bash
export CUDA_VISIBLE_DEVICES=-1
campaign=tests/reuse/program/campaign.py
work=runs/aipostdoc_reuse_closure_2026-12-17
python3 -B "$campaign" claim-pairs
python3 -B "$campaign" claim-pairs "$work"
python3 -B "$campaign" claim-pairs "$work" --stage consistency
```

The corrected local run is
`runs/aipostdoc_reuse_closure_2026-12-17/consistency-20261217T031043609363Z.json`
with SHA-256
`83b614422bd6f51ed119fd3a8d3b027c67145cbb1a1aa1653cad9ca2c80a5003`.
The manifest records the commit, exact command, Python environment,
script, input and scorer digests. This CPU calculation took 0.184 seconds
with GPUs intentionally hidden. CheckList and DROP confirmed 9 pairs
with support first and 16 with contradiction first among 41 binary
pairs. The remaining 16 binary pairs conflict. The 15 nonbinary pairs
are outside this calculation. The warning cannot establish entailment.

The old verifier overwrote the preliminary 64-row smoke result. Its
original contents are unavailable. The surviving `consistency-01.json`
uses the superseded aggregation and grades. The corrected verifier
preserved both local files on replay. The paper and response archives
are intact.

### Verification

The focused benchmark and campaign tests passed with the scorer cache
unavailable. They check the published tables against the tracked rows.
The local replay also verified the source calls, four sets of model
answers, 14 tool pairs and 95 indexed fields. SciFact checked nonempty
targets. The replay checked all 32 empty targets separately. The survey
verifier checked 49 dispositions and 17 version locks. The mission
validators and decision plan passed structural validation.

The full CPU test run passed 1,760 tests and 16 subtests in the sandbox.
The four Unix socket tests blocked at `sendall` all passed with trusted
permissions. The four optional bank tests skipped without the cache
passed when rerun with the pinned bank environment. One optional
readability check remained unavailable because its skill was absent.

One reviewer had access to the frozen claims, passages, full source PDFs and
answer key. Grades are manual readings under the dated plan. Citation
matches, verdicts and the included SciFact, CheckList and DROP functions
validate separate mechanics. They do not grade entailment or provide
independent human ratings.
