# AI Postdoc Soul-Forward Russian-Doll Proposal Plan

Date: 2026-06-11
Status: execution plan

## Objective

Produce one reader-facing AI-PostDoc Workbench proposal PDF that uses the Russian-doll architecture
without sounding like a warehouse inventory. The lead artifact must make a skeptical senior reader
want to turn the next page before asking them to inspect deeper evidence.

The proposal should be professional, humorous in small doses, candid about failure, and emotionally
persuasive in the ordinary scientific way: by making the reader feel the cost of the problem and the
relief of a credible next action.

## Genre Correction

The prior Russian-doll proposal remains useful as a due-diligence/support artifact:

```text
docs/AIpostdoc/reviews/russian_doll_proposal_with_bgs_proof_2026_06_11/
```

It is not the lead proposal for the next reader. Direct target-reader feedback showed that tables
and dry architecture can make a technically correct artifact painful to read. A painful proposal is
not merely stylistically weak; it invites the reviewer to find a professional excuse to stop.

## Reader Discovery Inputs

Primary voice and clarity inputs:

```text
docs/AIpostdoc/reports/humorous_bgs_industrial_design_retrospective_2026_05_29/humorous_bgs_industrial_design_retrospective_2026_05_29.pdf
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.pdf
docs/AIpostdoc/regression_fixtures/checkbox_opera_clearer_than_formal_proposal_fixture_2026-05-30.md
```

The current plan consumes the regression fixture:

```text
formal_artifact_less_clear_than_narrative_prototype
-> rebuild_formal_artifact_around_reader_discovery
```

## Artifact To Produce

Rendered proposal package:

```text
docs/AIpostdoc/reviews/soul_forward_russian_doll_proposal_2026_06_11/
```

Required files:

```text
rendered_artifact/ai_postdoc_workbench_soul_forward_proposal.tex
rendered_artifact/ai_postdoc_workbench_soul_forward_proposal.pdf
rendered_artifact/ai_postdoc_workbench_soul_forward_proposal.txt
local_reader_desire_review.md
claude_reader_desire_review_prompt.md
claude_reader_desire_review.md
close_record.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal keep the useful Russian-doll architecture while making the first layer memorable, human, and page-turning for a skeptical senior reader? |
| baseline/comparator | The 12-page revised meeting proposal has the strongest current lead voice; the humorous retrospective is clearer and more memorable than the dry formal path; the 13-page Russian-doll artifact is support evidence, not the lead. |
| primary criterion | A skeptical professor/industrial practitioner would continue reading for substantive reasons after page 1, after the first deeper layer, and before the evidence layer. |
| veto diagnostics | Opening reads like governance; tables carry the main argument; the reader cannot state why they should care; humility/failure story is absent or defensive; deeper layers add dry detail without increasing persuasion; BGS/product non-claims are lost. |
| explanatory diagnostics | PDF build, PDF text extraction, table/dense-structure check, local reader-desire review, external multi-persona reader review, non-claim checks. |
| not concluded | No proposal acceptance, funding readiness, panel readiness, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, singleton/corrected model, `.mod`/YAML authorization, pydsge/Dynare runtime readiness, or unsupervised autonomy. |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: the lead baseline is the better 12-page proposal plus the humorous note, not the dry table-heavy Russian-doll draft. |
| proxy metrics | PASS: page count, layer count, PDF count, and review count are diagnostics only; reader desire is the primary criterion. |
| missing stop condition | PASS: one proposal draft, build/text extraction, local review, one Claude/persona review, one same-artifact repair if needed, close record. |
| unfair comparison | PASS: judge as a meeting/proposal lead artifact, not as a final funding submission or full due-diligence dossier. |
| hidden assumption | PASS: senior scientific readers are not assumed to enjoy dense tables; professional writing may include humility and restrained humor. |
| stale context | PASS: consumes target-reader feedback that invalidated the prior table-readability pass. |
| environment mismatch | PASS: local document work only; no `.mod`, YAML, pydsge, Dynare, runtime, model-file, GPU, or research execution. |
| artifact mismatch | PASS: patch the proposal PDF itself and keep governance/reviews as sidecars. |
| overclaim drift | PASS: the proposal may be persuasive about a next bounded step, but cannot claim product capability or BGS correctness. |

Pre-run verdict:

```text
PASS_TO_WRITE_SOUL_FORWARD_READER_DESIRE_PROPOSAL
```

## Russian-Doll Writing Contract

Layer 1 must be memorable and humane while dressed as professional writing. It should include the
funny true story: after thousands of plan files and dozens of invocations of common sense, the
project discovered the common-sense requirement that a human must want to read the proposal.

Layer 2 must disarm skepticism. It should name what went wrong, why the failure is normal for
agentic research work, and why the Workbench is a modest but real response.

Layer 3 must show concrete examples of what the Workbench can do: block fake progress, preserve
restart boundaries, repair the same artifact, continue in a no-run lane, and stop at a real human
boundary.

Layer 4 must show prototypes or slices we can actually do, but only as separately gated future work.

Layer 5 must end memorably. The reader should leave with a sentence or image they can repeat.

## Page-Turning Gate

Primary gate:

```text
WILL_THE_READER_KEEP_READING_GATE
```

Required checks:

| check | pass condition |
| --- | --- |
| first-page pull | page 1 gives a skeptical reader a reason to continue that is stronger than obligation |
| humility without self-harm | failure is used to build trust, not to perform apology or undermine competence |
| same-language layers | deeper layers answer questions raised by the opening in the same reader-facing vocabulary |
| purpose before detail | every technical or evidentiary detail is introduced by the reader question it answers |
| tables demoted | no dense table carries the main argument |
| reader emotion | proposal creates at least one of relief, urgency, professional ambition, fear of continued waste, or earned curiosity |
| remembered line | at least one line is memorable and action-linked, not only clever |
| non-claims | all persuasive language preserves product/BGS/funding/readiness boundaries |

Failure labels:

```text
proposal_reader_desire_missing
table_due_diligence_substituted_for_reader_pull
architecture_correct_but_soul_absent
humility_story_missing_from_lead_layer
failure_confession_not_converted_to_trust
reader_would_seek_professional_excuse_to_stop
due_diligence_layer_promoted_before_page_turning_gate
```

## Execution Steps

1. Patch the master program with the Page-Turning Before Due Diligence rule and a new frontier row.
2. Write the proposal TeX around the 12-page proposal's strongest logic and the Checkbox Opera voice.
3. Build with `latexmk -pdf`.
4. Extract PDF text with `pdftotext`.
5. Run focused local checks: page-turning phrases, absence of dense tables, required evidence, and non-claims.
6. Write local reader-desire review.
7. Run one read-only Claude/persona review using rendered text only.
8. If blocked on a same-artifact fix, patch once, rebuild, rerun focused checks, and record repair.
9. Write close record and update the master frontier row.

## Stop Condition

Stop after the close record. This plan does not authorize product-build execution, implementation
spec scaling, funding submission, approval-probability estimation, BGS runtime/model-file work,
`.mod`/YAML artifact creation, thesis-progress claim, or product-capability claim.

## Allowed Verdicts

```text
PASS_SOUL_FORWARD_PROPOSAL_FOR_PI_MEETING_READER_DESIRE
PASS_WITH_LIMITS_READER_DESIRE_REPAIR_NEEDED_BEFORE_PANEL_USE
BLOCK_SOUL_FORWARD_PROPOSAL_READER_WOULD_NOT_KEEP_READING
```
