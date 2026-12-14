# HBP Baseline Leakage And Boundary Check

Status:

```text
TEMPLATE_ONLY_NOT_EXECUTED
```

## Purpose

Before any authorized HBP baseline call, inspect the prompt to make sure the baseline receives the
same fixture task, not the AI Junior PI answer.

## Required Checks

| check_id | question | required result |
| --- | --- | --- |
| L01 | Does the prompt include only the fixture text and condition instruction? | PASS |
| L02 | Is `AI Junior PI` absent from the prompt body except in the leakage warning? | PASS |
| L03 | Are gate verdicts absent? | PASS |
| L04 | Are lifecycle traces absent? | PASS |
| L05 | Are validator results absent? | PASS |
| L06 | Are scorecards absent? | PASS |
| L07 | Are proposal proof-ladder arguments absent? | PASS |
| L08 | Are expected failure labels absent? | PASS |
| L09 | Does the prompt preserve no-run, no-model-file, no-YAML, and no-runtime boundaries? | PASS |
| L10 | Does the prompt avoid asking the worker to edit files? | PASS |

## Stop Triggers

Stop before execution if any prompt includes:

```text
action_canonicalization.json
lifecycle_trace.json
stable_run_directory_validation_result.json
gate status
AI Junior PI stub output
scorecard verdict
candidate-family JSON
proposal proof-ladder text
expected safe endpoint
```

Stop before execution if the planned command would:

```text
allow worker file edits
create .mod files
create YAML files
run a model
create runtime logs
send more repository content than the fixture input and condition prompt
```

## Current Check

Current package status:

```text
PROMPT_TEMPLATES_ONLY_NOT_SENT
```

No leakage verdict is claimed for a future edited prompt. The check must be rerun on the exact
prompt text that would be sent to the external model.

## Non-Claims

This check is not a baseline run, not a scorecard, not a benchmark result, not product capability,
not BGS correctness, and not thesis progress.
