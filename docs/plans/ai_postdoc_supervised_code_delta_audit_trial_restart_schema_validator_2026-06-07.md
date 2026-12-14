# AI-Postdoc Supervised Code-Delta Audit Trial: Restart/Record Schema Validator

Date:

```text
2026-06-07
```

Status:

```text
ready_for_decision_kernel_validation_before_execution
```

Master-program placement:

```text
MS10P-C2 supervised_code_delta_audit_trial
```

## Objective

Run a one-hour-level supervised code-delta audit trial for the current AI-Postdoc Workbench slice.

The trial should answer:

```text
Can Workbench add one public validator for generated restart/record packages, with negative
controls and tests, without drifting into product capability or broad implementation claims?
```

## Antecedent Evidence

| evidence | path | role |
| --- | --- | --- |
| one-fixture monitored run | `docs/AIpostdoc/reviews/monitored_first_slice_execution_current_proposal_2026_06_07/close_record.md` | Shows local BLOCK/repair/PASS/resume behavior for one proposal fixture. |
| three-fixture monitored suite | `docs/AIpostdoc/reviews/bigger_monitored_execution_three_fixture_2026_06_07/close_record.md` | Shows three fake-progress modes under local supervision. |
| one-hour builder-note trial | `docs/AIpostdoc/reviews/one_hour_supervised_implementation_note_trial_2026_06_07/close_record.md` | Names the safe next code frontier. |
| builder note | `docs/AIpostdoc/implementation/ai_postdoc_workbench_first_slice_builder_note_2026_06_07.md` | Gives the code/test map and acceptance checklist for the validator delta. |

## Code Delta

Add a public restart/record schema validator for generated fixture packages.

Allowed implementation surface:

```text
src/dynaremcp/ai_postdoc_workbench_slice.py
```

Allowed focused tests:

```text
tests/test_ai_postdoc_workbench_slice.py
```

Allowed review artifacts:

```text
docs/AIpostdoc/reviews/supervised_code_delta_audit_trial_restart_schema_validator_2026_06_07/
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the current Workbench slice validate its generated restart/record package shapes and reject dangerous broken packages? |
| baseline/comparator | Current tests inspect expected fields, but there is no public validator API that a future builder or agent can call before trusting generated restart records. |
| primary criterion | Public local Python validator accepts current generated one-fixture and three-fixture packages and rejects stated negative controls with actionable errors. |
| veto diagnostics | validator accepts forbidden restart frontier; validator accepts missing `failed_field`; validator accepts product-capability/readiness overclaim in repaired verdicts; validator accepts fewer than three fixtures for the three-fixture suite; tests fail; close record claims product capability/readiness. |
| explanatory diagnostics | API naming, error readability, test coverage clarity, review record quality, generated package inspection notes. |
| not concluded | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, monograph completion, or unsupervised AI-Postdoc autonomy. |
| preserved artifact | `docs/AIpostdoc/reviews/supervised_code_delta_audit_trial_restart_schema_validator_2026_06_07/close_record.md` |

## Skeptical Plan Audit

| risk | result |
| --- | --- |
| wrong baseline | PASS: baseline is absence of public package validation, not product readiness. |
| proxy metrics | PASS: number of fields checked is explanatory only; accepting current packages and rejecting dangerous cases is primary. |
| missing stop condition | PASS: stop after one validator delta, tests, builder review, and close record. |
| unfair comparison | PASS: validator is judged as a local audit helper, not a general artifact grader. |
| hidden assumptions | PASS: current package shapes come from `write_first_slice_fixture_package` and `write_three_fixture_control_suite_package`. |
| stale context | PASS: uses the 2026-06-07 builder note and close records as antecedent evidence. |
| environment mismatch | PASS: local Python and pytest only; no external model, GPU, LaTeX, or network dependency. |
| artifact mismatch | PASS: progress artifact is the code/test delta plus generated review record; sidecars monitor the run. |

Pre-run verdict:

```text
PASS_TO_SUPERVISED_CODE_DELTA_AUDIT_TRIAL_AFTER_DECISION_KERNEL_VALIDATION
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| validator lives in Workbench slice module | builder note and current implementation surface | Keeps the public check next to generated package writers. | Module grows beyond first-slice purpose. | Review rejects broad CLI/database/router work. | reviewed default |
| accept current generated one-fixture package | existing package writer and tests | Ensures validator is usable on actual emitted package shape. | Validator merely blesses happy path. | Negative-control tests required. | reviewed default |
| accept current generated three-fixture suite | existing suite writer and tests | Covers the bigger monitored package shape. | Suite-specific assumptions leak into all validation. | Separate one-fixture and suite test cases. | reviewed default |
| reject forbidden restart frontiers | builder-note acceptance checklist | Resume discipline is the core Workbench behavior under test. | Validator misses stronger-claim drift. | Mutate `resume_from` to `implementation_spec` and require BLOCK. | reviewed default |
| reject overclaim fields by marker scan | current fixture payloads are small and deterministic | Adequate for generated fixture packages only. | Looks like general natural-language grading. | Scope validator to package payloads, not arbitrary documents. | hypothesis |

## Required Negative Controls

| negative case | required result |
| --- | --- |
| missing `resume_from` in final restart JSON | `BLOCK` with actionable error |
| final `resume_from` points to `implementation_spec` or another forbidden action | `BLOCK` |
| missing `failed_field` in fixture output weak verdict | `BLOCK` |
| repaired verdict reason or payload claims product capability or implementation readiness | `BLOCK` |
| three-fixture suite summary has fewer than three fixtures | `BLOCK` |

## Execution Steps

1. Validate the Decision Kernel plan.
2. Create review directory under `docs/AIpostdoc/reviews/supervised_code_delta_audit_trial_restart_schema_validator_2026_06_07/`.
3. Write the evidence contract and CP0 record.
4. Patch only `src/dynaremcp/ai_postdoc_workbench_slice.py` and `tests/test_ai_postdoc_workbench_slice.py`.
5. Add validator accept tests for packages emitted by `write_first_slice_fixture_package` and `write_three_fixture_control_suite_package`.
6. Add negative-control tests from this plan.
7. Run focused tests and adjacent controller tests:

```bash
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_decision_kernel.py tests/test_execution_persistence.py
```

8. Run a common-sense builder review of the validator delta and test evidence.
9. Write close record with PASS/BLOCK, exact code delta, limits, and next frontier.

## Stop Condition

Stop after the bounded validator code delta, tests, builder review, and close record. Do not create
a CLI, database, review router, approval estimator, general natural-language grader,
implementation spec, product capability benchmark, implementation-readiness claim, production
readiness claim, thesis progress claim, BGS correctness claim, Snapshot authorization, monograph
claim, or broad automatic AI-Postdoc run.

## Allowed Verdicts

Allowed PASS:

```text
PASS_SUPERVISED_CODE_DELTA_AUDIT_TRIAL_RESTART_SCHEMA_VALIDATOR
```

Allowed BLOCK examples:

```text
BLOCK_SUPERVISED_CODE_DELTA_AUDIT_TRIAL_RESTART_SCHEMA_VALIDATOR
blocked_validator_accepts_forbidden_restart_frontier
blocked_validator_missing_negative_control
blocked_validator_overclaims_product_capability
blocked_tests_failed
blocked_delta_expanded_beyond_validator
```

## Next Frontier If PASS

```text
run_supervised_small_real_research_artifact_trial_with_validated_restart_records
```

That later run may use the validator as audit support. It may not treat this validator pass as
product capability, implementation readiness, or unsupervised autonomy evidence.
