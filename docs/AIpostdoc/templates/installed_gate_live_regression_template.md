# Installed Gate Live Regression Template

Gate or controller rule installed:

```text
<gate_or_rule_name>
```

Installation patch:

```text
<patch_plan_or_close_record_path>
```

Motivating failure or lesson:

```text
<failure_record_path>
```

Motivating regression fixture:

```text
<fixture_path_or_precise_no_fixture_blocker>
```

## Applicability

Use this template whenever an AI-PostDoc controller patch installs or repairs a gate to prevent a
recorded failure. Installation is incomplete until the gate is exercised on the motivating fixture,
or until a precise no-fixture blocker states why no safe fixture exists and names the smallest
future test vehicle.

## Live Regression Rows

| row | PASS/BLOCK | evidence |
| --- | --- | --- |
| motivating failure named |  |  |
| gate/rule installed in controller surfaces |  |  |
| fixture supplied or precise no-fixture blocker recorded |  |  |
| live gate prompt/input uses only allowed context |  |  |
| live gate output recorded |  |  |
| expected failure mode tested directly |  |  |
| gate verdict blocks or passes for stated reasons |  |  |
| result does not claim stronger target acceptance |  |  |
| next frontier follows verdict |  |  |

## Failure Labels

Use all applicable labels:

```text
installed_gate_live_regression_missing
controller_rule_installed_without_exercised_fixture
motivating_fixture_not_tested
motivating_fixture_expected_failure_not_reproduced
template_presence_substituted_for_live_gate_behavior
live_gate_test_context_leaked
live_gate_regression_overclaimed
```

## Final Verdict

```text
PASS | BLOCK | BLOCKED_NO_FIXTURE
```

If `BLOCK` occurs because the motivating negative-control fixture was exercised but the expected
failure was not reproduced, the required next action is:

```text
failed_live_regression_repair
```

Use:

```text
docs/AIpostdoc/templates/failed_live_regression_repair_template.md
```

## Non-Claims

This live regression certifies only that the installed gate was exercised on the named fixture. It
does not certify product acceptance, proposal acceptance, product capability, implementation
readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
monograph completion.
