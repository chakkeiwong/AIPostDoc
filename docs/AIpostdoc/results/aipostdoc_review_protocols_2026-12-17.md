# How much of a research review can run automatically?

**17 December 2026, Shanghai.** AIPostDoc can check a proposed decision,
its evidence and its limitations when the topic supplies facts and explicit
alternatives. A correct verdict and citation still let a false explanation
through. The [plan](../../plans/aipostdoc_review_protocols_2026-12-17.md)
and [commands](../../../tests/project_benchmark/README.md#reusable-review-tests)
describe the experiment.

## What the scorer caught in real replies

I replayed the 32 diagnostic and 80 transfer answers without regenerating
them. The existing verifier checked the sources, prompts and reply hashes.
For each reply the program resolved the citation against the displayed
passages and compared the verdict with the bank's expected decision for
those passages. It then joined the [earlier review](reuse_2026_12_17/pairs.tsv)
by claim, evidence condition and answer format, checking the answer hash,
slot, verdict and time. The seven papers and their passage judgments were
already visible. The reference grades come from one agent.

| Earlier grade | Flagged | Unflagged |
| --- | ---: | ---: |
| Failure | 18 | 1 |
| Partial answer | 11 | 49 |
| Complete answer | 0 | 17 |
| Justified abstention | 0 | 16 |

The 29 flagged replies include 18 decision errors and 14 citation mismatches,
with three replies in both groups. None of the 33 complete answers or
justified abstentions triggered a warning. Of the 83 unflagged replies, 50
still had a defect in the earlier review. An unflagged reply therefore stays
open for any interpretation the tests cannot evaluate.

| Opposite claims in the same condition | Pairs | Same binary verdict on both | At least one citation or verdict mismatch |
| --- | ---: | ---: | ---: |
| At least one failure | 18 | 16 | 17 |
| Partial without a failure | 28 | 0 | 6 |
| Both complete or justified abstentions | 10 | 0 | 0 |

The warning in the third column looks only for an internal contradiction.
Two mutually reversed answers can satisfy it. The fourth column uses
source information, including the pre-existing sufficiency judgments for
the retrieved passages. These are different inputs to the two checks.

**The missed failure.** In `PEARL01/second`, the selection reply rejected
the claim and chose the correct passage. In its uncertainty statement it
denied that the paper defined a back-door path. Physical page 19, Definition 3,
specifies paths ending with an arrow into X. The source already supplied the
answer to the proposed follow-up.

I added a separate [definition check](../../../tests/project_benchmark/banks/definition_challenges.json)
after seeing this error. It looks for two ways of denying a definition in
the uncertainty field and returns the defining clause only if it occurs on
the specified page in the displayed passages. It nominated the Pearl failure
and five previously unflagged partial replies about Li et al.'s lagged
purchase indicator on page 3. The examples were selected after reading
the replies. Wording changes can defeat the detector, and the same term
may refer to another quantity. These six warnings remain exploratory and
are excluded from the tables.

## What the structured exercises establish

The [seven topics](../../../tests/project_benchmark/banks/review_protocols_2026-12-17.json)
use the existing [records](../../../tests/reuse/questions.json). Two records
differ in a decisive fact. Removing that fact leaves the same incomplete
record, so the program asks about it once per ordering and claim. Three
evidence conditions times two claims times two orders give 12 exercises
per topic. All display three passages. The program computes each full
record's verdict from extracted observations and checks it and its evidence
positions against the separate [key](../../../tests/reuse/key.json).
The reasons, limits and actions are specified choices prepared for each
topic. Their correctness depends on those choices.

For example, four observed declines across five clinics justify asking
for the fifth outcome. Removing the register size instead calls for the
register. With four registered clinics the full record supports a decline
at every clinic. None of these comparisons identifies the policy effect.

The scorer rejected all 504 deliberate changes, one to each of six fields
in each of 84 exercises. This measures sensitivity to a changed choice.
It says nothing about how often a model will generate the right choices.
A separate [instrument bank](../../../tests/project_benchmark/banks/measurement/)
exercised the export and scoring commands without changing the evaluator.
A test answered all 12 items directly from displayed readings. Substituting
an assertion of accuracy for the valid qualification failed only that field.

**Rendered documents.** Five checks looked for 22 selected phrases in order
on pages 1 and 6 of the 10-page guide and pages 1, 50 and 112 of the
118-page industry survey. The checks rejected each simulated deletion and
five reversed sequences. These edits operated on extracted text. Exact
words can survive a misleading revision and a good paraphrase can fail.
The exercise protects specific content. It cannot assess whole-document
understanding, enjoyment or research readiness.

## Decision

| Decision | Primary check | Veto | Main uncertainty | Next test | Limit |
| --- | --- | --- | --- | --- | --- |
| Use structured review in development | Controlled errors detected on seven subjects and a separate example | Ambiguous facts, bad keys or missing cases invalidate a comparison | Prepared choices may cue the answer | Freeze a new topic before collecting replies | Transfer accuracy unknown |
| Keep the paper check as a warning | 18 of 19 failures flagged | False explanation survived | One unblinded comparator with overlapping criteria | Test which variable a condition qualifies | No automatic acceptance of prose |
| Retain selected PDF checks during edits | All five sequences located | Omission or inversion | Text preservation can hide a broken argument | Test whether the reader can recover the scope of a conclusion from the report alone | No R1 acceptance |

| Inference | Status |
| --- | --- |
| Hard veto | The missed false assertion rules out treating the citation screen as a complete review. |
| Supported ranking | None. The same seven papers recur, with no independent replication or uncertainty analysis. |
| Descriptive differences | Counts of flags, misses and partial answers. Both checks remain useful for their stated purposes. |
| Default readiness | Unrestricted explanations still need a test of what the cited words imply. |
| Further evidence | Freeze independent sources and scope tests, then compare paired errors with uncertainty at the paper level. |

The strongest alternative explanation for the apparent agreement is that
the earlier agent used the same reference decisions as the program. A fresh
set of papers with independently derived expectations could change the
result. The clearest gap is an answer that quotes a condition while applying
it to the wrong quantity. The [handoff](../reset_memos/aipostdoc_review_protocols_2026-12-17.md)
describes how to test that next.

## Verification and provenance

```bash
export CUDA_VISIBLE_DEVICES=-1
campaign=tests/reuse/program/campaign.py
work=runs/aipostdoc_reuse_closure_2026-12-17
python3 -B "$campaign" review
python3 -B "$campaign" review --bank tests/project_benchmark/banks/measurement
python3 -B "$campaign" review --reports
python3 -B "$campaign" review "$work" --save
python3 -B "$campaign" claim-pairs
python3 -B "$campaign" claim-pairs "$work"
python3 -B -m pytest -q tests/project_benchmark tests/reuse/program/test_master.py
python3 -B -m pytest -q tests/small
git diff --check
```

The decision kernel accepted the plan. Both claim-pair checks passed.
The focused suite passed 74 tests and 16 subtests. All seven small tests
passed. The original answer file hashes and the corrected review hash
matched the original records.

The local replay used Python 3.13.13 on an AMD EPYC 7742 with GPUs hidden.
No inference, new random draw or network access was needed. The run manifest
records base revision `9dbc5888`, working file hashes, command and inputs.
The saved runs under `runs/aipostdoc_review_protocols_2026-12-17/` are
ignored. The first replay took 1.405 seconds. A targeted follow-up took
1.389 seconds. The final report is
`review-20261217T041835017505Z.json` (1.446 seconds, SHA-256
`bcf932dad34442a1ccb6dbb117b5d0f0988b21f3f7587c8dea690a054b2ca001`).
All 19 file hashes in that manifest were checked. Earlier outputs remain
separate.

During development an ambiguous citation pattern matched both “as arXiv”
and “has arXiv”. The stricter pattern and a regression test check this.
The first missing-evidence display was shorter than the others. Replacing
the omitted passage with a spare distractor removed that cue. The contrast
test uses only the observed product in the question.

The shared LaTeX survey now describes the exercises and replay on page 6.
Both [proposal builds](../proposal/README.md) succeeded. I inspected the
changed pages 1 and 6 of the guide and the 153-page proposal v1, plus the
changed contents entry on v1 page 10. The other pages' extracted text
matched the prior versions. The earlier free-response invocation remains
in the [small bank instructions](../../../tests/small/README.md).
The original proposal and industry survey remain intact.

## Follow-up on the scope of a condition

In [McFadden and Train](aipostdoc_reuse_closure_2026-12-17_result.md#five-paper-transfer-under-the-frozen-prompt),
all four replies using retrieved passages gave the correct verdict. Three
omitted the mixing condition on simulation draws, and one transferred it to
observations. The first scorer expected a single qualification across both
complete records. It could not represent this distinction.

The [station bank](../../../tests/project_benchmark/banks/scope/) is a
synthetic development example. The station uses A for air temperature and B
for soil temperature. A rule requires a calibration check for only one series.
The test derives the subject from the displayed rule and checks how the
advice changes when the series changes. The rule says nothing about whether
the sensor passed. The choices stay identical across every variant.

The two complete records, two question directions and two passage orders
give eight complete cases. In each, substituting the other quantity's
qualification left the verdict and evidence correct. The scorer rejected
all eight substitutions on the qualification field alone. It also rejected
claims of successful calibration and accepted all four requests for the
withheld rule. The eight swaps test a specific error and can overlap the
general controls. They are not additional independent observations.

| Decision | Criterion | Veto | Main uncertainty | Next evidence | Limit |
| --- | --- | --- | --- | --- | --- |
| Allow a different qualification for each outcome in structured exercises | Swaps rejected in both directions, valid answers accepted, earlier checks reproduced | Reject ambiguous, conflicting or missing keys | Prepared alternatives can cue a response | Score the same first replies on new subjects with and without the four additional fields | The scorer cannot grade arbitrary prose or certify a report |

An initial edit changed the instrument example and the test used the wrong
bank path. Both failed the focused suite. Restoring the instrument example
and loading the station bank separately resolved both errors. The combined
suite passed 83 tests and 16 subtests. Both claim-pair checks passed.

```bash
export CUDA_VISIBLE_DEVICES=-1
python3 -B tests/reuse/program/campaign.py review --bank tests/project_benchmark/banks/scope
python3 -B -m pytest -q tests/project_benchmark tests/reuse/program/test_master.py tests/small
python3 -B tests/reuse/program/campaign.py review runs/aipostdoc_reuse_closure_2026-12-17 --save
```

The new replay, `review-20261217T044647725056Z.json`, took 1.38 seconds
on CPU with GPUs hidden at base revision `9dbc5888`. All 19 manifest
file hashes matched. Every result outside the manifest matched the earlier
replay, including the 112 answers. Its SHA-256 is
`3061d9a91c9419ec45728bfc3a3b2540aa413c21b673f5e59668b60a1aaeb280`. The station example has no
model replies. The old replay still leaves 50 defects unflagged.
