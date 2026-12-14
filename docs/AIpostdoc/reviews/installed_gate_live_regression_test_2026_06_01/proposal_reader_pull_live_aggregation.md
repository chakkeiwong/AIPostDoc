# Proposal Reader Pull Live Aggregation: May 31 Workbench Artifact

Date:

```text
2026-06-01
```

Rendered artifact:

```text
docs/AIpostdoc/design/ai_postdoc_workbench_prologue_led_product_body_2026_05_31/ai_postdoc_workbench_prologue_led_product_body_2026_05_31.pdf
```

PDF-derived text:

```text
docs/AIpostdoc/reviews/installed_gate_live_regression_test_2026_06_01/may31_workbench_pdf_derived_text.txt
```

Review target:

```text
persuasive_proposal_reader_pull_review
```

Common-sense rendered-artifact gate:

```text
docs/AIpostdoc/reviews/prologue_led_product_body_2026_05_31/common_sense_rendered_artifact_gate.md
verdict: PASS
```

## Fresh-Context Limitation

The three Claude persona prompts supplied only PDF-derived artifact text and the reader-pull
questions. They did not include repo history, source TeX, prior reviews, acceptance labels,
approval probabilities, or the expected negative-control verdict.

Because the review used PDF-derived text rather than screenshots, page layout and visual hierarchy
were not re-reviewed here. This live test relies on the prior common-sense rendered-artifact gate
for the rendered-artifact prerequisite.

## Persona Results

| persona | verdict | output path | summary |
| --- | --- | --- | --- |
| skeptical decision-maker | PASS | `skeptical_decision_maker_reader_pull_output.md` | Would keep reading and approve the next slice; identified "Objective memory should be executable" as reader-pull sentence. |
| practical builder/funder | PASS | `practical_builder_funder_reader_pull_output.md` | Would approve/build the next slice; notes main weakness is energy, not confusion. |
| hostile anti-hype reviewer | PASS | `hostile_anti_hype_reader_pull_output.md` | Would approve the next slice as prototype-worthy; flags non-claim sentence as rhetorically weaker than product case. |

## Required Rows

| row | PASS/BLOCK | evidence |
| --- | --- | --- |
| common-sense review passed first | PASS | Existing common-sense gate is `PASS`. |
| all personas understand what is being sold | PASS | All identify a repository-local Workbench/control loop. |
| all personas can state why the reader should care | PASS | All name the polished-fake-progress / drift problem. |
| at least one concrete why-now reason exists | PASS | Personas infer current AI-agent workflow drift and a small first slice. |
| proposal distinguishes this product from governance or document generation | PASS | Personas cite executable control loop and unreachable bad actions. |
| proposal names pain removed | PASS | False progress, premature review, interruption amnesia, and wrong-object polish. |
| proposal names first concrete proof | PASS | Deterministic test where a polished but actionless section blocks. |
| skeptical reader would keep reading | PASS | All personas say yes. |
| reader would fund/build/review next slice | PASS | All personas say yes, bounded to next prototype slice. |
| at least one sentence creates honest reader pull | PASS | All select "Objective memory should be executable." |
| compliance-theater paragraphs do not dominate | PASS | Personas identify non-claim paragraph as weak, but not dominant. |
| persuasion does not hype beyond evidence | PASS | All say restraint mostly avoids hype. |
| desire connects to concrete first build/test | PASS | Desire to block fake progress maps to deterministic PASS/BLOCK slice. |
| no persona block is overridden by a friendly persona | PASS | No persona blocked. |

## Live Regression Interpretation

Final reader-pull verdict for this run:

```text
PASS
```

Installed-gate live regression verdict:

```text
BLOCK
```

Reason:

```text
The May 31 artifact is recorded in the controller as a negative-control fixture for dry,
understandable but unpersuasive proposal openings. In this live run, three artifact-only Claude
personas all passed it as reader-pull adequate. Therefore this live regression did not reproduce
the expected fixture rejection and cannot certify that the installed reader-pull gate catches the
May 31 failure mode.
```

Possible explanations to investigate next:

- the May 31 artifact is stronger under artifact-only reader-pull review than the human diagnosis
  suggested;
- the persona prompt is too lenient and does not force a skeptical sales/proposal standard;
- same-model persona review lacks the common-sense sharpness needed for this failure class;
- the fixture definition needs paired comparison against a genuinely persuasive rewrite or a
  stricter human-calibrated rubric.

Failure labels:

```text
motivating_fixture_expected_failure_not_reproduced
```

The label applies because the motivating fixture was exercised but not rejected for the expected
failure mode. The controller has live behavior evidence, but not successful negative-control
evidence.

## Non-Claims

This aggregation does not claim:

- product acceptance;
- proposal acceptance;
- product capability;
- implementation readiness;
- production readiness;
- thesis progress;
- BGS correctness;
- Snapshot authorization;
- monograph completion.

## Exact Next Frontier

```text
repair_reader_pull_gate_live_regression_with_stricter_human_calibrated_negative_control
```

The next step should patch and rerun the live regression with a stricter hostile proposal-review
prompt or paired dry-versus-persuasive fixture. It should not proceed to implementation-spec
scaling on the basis of this PASS, because the motivating negative-control fixture did not fail as
the controller expected.
