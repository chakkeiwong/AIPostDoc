# Testing review decisions across subjects · 17 December 2026

Can a program catch incorrect advice without a fresh reader for each answer?
The [decision](aipostdoc_review_protocols_2026-12-17.json) chooses tests with
known outcomes. Its ordinal scores are planning judgments. No model or
authoring default changes. This supersedes the suggested repeated reviewer
experiment for development.

## Evidence and skeptical audit before execution

* Compare the existing same-direction conflict warning against a check of
  the actual decision and citation against the frozen evidence for each
  claim. Reopen all 112 original diagnostic and transfer outputs. Keep both
  formats, both orders, the retrieval results and the missing-evidence controls.
  Do not import the corrected grades into scoring. Join them afterwards
  by ID, arm and answer hash. Count flagged and unflagged failures, partials
  and complete answers including justified abstentions, also by pair. The
  corrected review by one agent is a fallible retrospective comparator.
* Test structured advice in unrelated subjects with the same evaluator.
  Change the controlling observation, reverse the question, move the decisive
  evidence, add a distractor and remove evidence. Recompute expectations
  independently of replies. Test rationale, limits and next action explicitly.
  For report review also probe whether the reason for a decision and its
  qualification survive the move from evidence to conclusion.
* Require each declared positive control to pass its specified checks and
  each seeded defect to trip its intended check. One counterexample vetoes
  that check until repaired. Require a complete, uniquely matched replay.
  No threshold on retrospective counts. Missing inputs, ambiguous source
  mapping, leaked answers or mismatched controls invalidate the affected
  comparison. Repair locally and repeat with fresh output. A candidate error
  is a finding, not a reason to stop the remaining probes.
* The strongest false success is a mutually consistent reversal with correct
  citations. A source key tests direction independently of symmetry. Quoted
  words alone cannot test logic. An unanswered free-text obligation stays
  open. A constrained exercise can be solved by pattern matching, so test it
  with changed inputs and report fixture results separately from saved model
  performance. A readable argument and generalization to unseen subjects
  remain unproven. The old reviews used related criteria, so agreement cannot
  establish independent accuracy or support a ranking.

## Scope and provenance

The existing bank determines sample sizes and variants. Visible small
examples are convenience controls picked for independently checkable facts.
Use the pinned archive with the existing verifier and Python standard
library for portable tests. Budget up to 15 CPU minutes total for local
checks and repairs, a convenience cap for deterministic replay. Hide devices
with `CUDA_VISIBLE_DEVICES=-1`. No inference, network, installations or
confirmatory data. Retain versioned outputs under
`runs/aipostdoc_review_protocols_2026-12-17/` and record actual commands,
inputs and limitations in
[the result](../AIpostdoc/results/aipostdoc_review_protocols_2026-12-17.md).

Run `python3 -B tests/reuse/program/campaign.py review` for portable controls,
append `runs/aipostdoc_reuse_closure_2026-12-17` for replay. Verify the same
two modes of `claim-pairs`, then run
`python3 -B -m pytest -q tests/project_benchmark tests/reuse/program/test_master.py`
and `git diff --check`.

## Follow-up after the first replay

The pilot exposed a display-length cue for withheld evidence, and a false
claim about an absent definition survived the citation check. Before the
next run, fix display size by replacing a distractor with the changed fact
on complete trials. Retain the first replay as the result of the original
screen. Test a separate absence challenge by locating an explicit
counterexample in the supplied text. A passage that mentions the term
without the defining clause must leave the challenge unresolved.

## Follow-up after comparing the scorer with the source review

The original answers show a specific interpretation failure. In the
McFadden and Train passage, dependence across observations and dependence
across simulation draws are separate claims. The model's answers sometimes
attached the mixing condition to the wrong quantity. The reusable evaluator
currently gives both complete records the same qualification choices and
expects the same correct qualification. It therefore cannot represent that
scope change.

**Skeptical audit.** This is a scorer-interface limitation, not evidence that
the existing measurement or seven-topic keys are wrong. Reuse the existing
six-field answer format and keep its keys hidden. Add an optional mapping from
each complete evidence outcome to a correct qualification and a seeded
overclaim. Keep the union of choices identical across variants. The early
diagnostic swaps only the qualification between two complete records with
the correct decision and evidence. It must flag only that field in both
directions. Run existing controls afterward to check legacy-bank behavior.
This checks that the evaluator can express and catch a scope error. It does
not test a model or establish the scientific quality of a topic's choices.

**Research intent.** The question is whether one reusable scorer can test a
qualification that changes with an evidence outcome. The current behavior is
the comparator. The primary criterion is that swapping only two valid
outcome-specific qualifications is rejected for both records while a valid
complete response, a justified missing-evidence abstention, and every legacy
bank still pass. A failed check vetoes the schema change until repaired.
Malformed outcome maps or ambiguous expectations invalidate the bank.
Implementation errors trigger a local repair and full focused replay.
Planted scorer controls remain separate from model performance. Do not
conclude that prose interpretation has been solved.

**Defaults.** Preserve the existing shared `limits` field as the fallback
for subjects where both outcomes have the same inferential qualification.
Use `qualifications_by_result` only where the source distinguishes them.
This mapping is a convenience representation, not an established default
for all domains. Derive each expected phrase from source facts and check
the overclaim separately. The development bank demonstrates mechanics only.

**Pre-mortem.** A passing check could still be meaningless if the alternatives
reveal the right answer, if both variants share the same correct phrase, or
if the expected outcome is unrelated to the source. The first diagnostic
checks identical displayed choices and distinct correct qualifiers, derives
both answers independently, and swaps only the qualification field. A failure
could reflect a bad new key or evaluator repair rather than a scientific
interpretation failure. Verify legacy controls and inspect which field failed
before interpreting model output.

Exercise the same exact-text check on the two rendered reports. Use
one argument per report as a regression example. Locate the puzzle,
evidence, limit and next action, in that order. Omission or inversion of
the selected passages must break that test. The selection of excerpts
is a development choice, and literal preservation cannot establish
that a reader understands a transition. Run `review --reports` using
local Poppler after rebuilding the guide and v1 with the proposal README
commands. Leave v0 and the industry manuscript intact. These are bounded
checks inside the existing local budget.
