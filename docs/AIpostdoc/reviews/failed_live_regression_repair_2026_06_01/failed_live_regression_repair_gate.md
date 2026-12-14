# Failed Live Regression Repair Gate: Reader-Pull Calibration

Failed live regression:

```text
docs/AIpostdoc/reviews/installed_gate_live_regression_test_2026_06_01/installed_gate_live_regression_gate.md
```

Failure label:

```text
motivating_fixture_expected_failure_not_reproduced
```

Gate under repair:

```text
Persuasive Proposal / Reader Pull Gate
```

Motivating fixture:

```text
docs/AIpostdoc/design/ai_postdoc_workbench_prologue_led_product_body_2026_05_31/ai_postdoc_workbench_prologue_led_product_body_2026_05_31.pdf
```

## Repair Rows

| row | PASS/BLOCK | evidence |
| --- | --- | --- |
| failed live regression named | PASS | Prior gate and failure label are cited above. |
| downstream reliance blocked | PASS | This repair does not authorize implementation-spec scaling, proposal acceptance, product acceptance, or readiness claims. |
| suspected failure mode identified | PASS | Prior prompt conflated clear/credible/prototype-worthy with proposal-pull strong. |
| repair target selected | PASS | Prompt/rubric repair. |
| same lenient rerun avoided | PASS | Calibrated prompt adds forced-choice action tests and scoring thresholds. |
| calibrated rerun input preserves allowed context | PASS | Prompt used PDF-derived text only, no repo history/source TeX/prior reviews/expected verdict. |
| calibrated rerun output recorded | PASS | `calibrated_proposal_pull_output.md`. |
| negative-control expectation resolved | PASS | Expected failure reproduced: calibrated verdict is `BLOCK`. |
| next frontier follows verdict | PASS | Use calibrated rubric as reader-pull gate repair before any downstream proposal-class reliance. |
| non-claims stated | PASS | Non-claims listed below. |

## Final Verdict

```text
PASS
```

Interpretation:

```text
The failed live regression repair loop successfully reproduced the May 31 negative-control failure
under a stricter rubric. The current reader-pull gate should be patched to preserve this
clear/credible/prototype-worthy versus proposal-pull-strong distinction before downstream reliance.
```

## Non-Claims

This repair does not certify product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.

## Exact Next Frontier

```text
patch_reader_pull_gate_templates_with_calibrated_proposal_pull_threshold
```

