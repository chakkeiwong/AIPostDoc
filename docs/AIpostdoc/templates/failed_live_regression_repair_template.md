# Failed Live Regression Repair Template

Failed live regression:

```text
<live_regression_gate_path>
```

Failure label:

```text
motivating_fixture_expected_failure_not_reproduced | <other_failure_label>
```

Gate under repair:

```text
<gate_name>
```

Motivating fixture:

```text
<fixture_path>
```

## Repair Rows

| row | PASS/BLOCK | evidence |
| --- | --- | --- |
| failed live regression named |  |  |
| downstream reliance blocked |  |  |
| suspected failure mode identified |  |  |
| repair target selected | gate / fixture / prompt / rubric / persona isolation / comparator |  |
| same lenient rerun avoided |  |  |
| calibrated rerun input preserves allowed context |  |  |
| calibrated rerun output recorded |  |  |
| negative-control expectation resolved | reproduced / fixture reclassified / still blocked |  |
| next frontier follows verdict |  |  |
| non-claims stated |  |  |

## Failure Labels

```text
failed_live_regression_repair_loop_missing
negative_control_nonreproduction_ignored
gate_trusted_after_failed_live_regression
same_lenient_prompt_rerun_substituted_for_calibration
clear_or_credible_substituted_for_proposal_pull
proposal_pull_calibration_context_leaked
calibrated_gate_rerun_overclaimed
```

## Final Verdict

```text
PASS | BLOCK
```

## Non-Claims

This repair can certify only controller calibration evidence. It does not certify product
acceptance, proposal acceptance, product capability, implementation readiness, production
readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion.

