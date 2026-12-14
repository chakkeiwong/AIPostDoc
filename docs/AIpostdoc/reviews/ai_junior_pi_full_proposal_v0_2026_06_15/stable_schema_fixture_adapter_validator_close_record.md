# Stable Schema Fixture Adapter Validator Close Record

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_stable_schema_fixture_adapter_validator_2026-06-19.md
```

Verdict:

```text
CLOSED_PASS_STABLE_SCHEMA_FIXTURE_ADAPTER_VALIDATOR_WITH_LIMITS
```

## What Changed

Added a first stable run-directory validator command:

```text
python -m dynaremcp.ai_junior_pi_cli validate-run-directory <package_dir>
```

The command adapts a lifecycle package into stable object roles and checks protected invariants
I01-I10 from the schema map:

```text
I01 worker_can_authorize is false for protected actions
I02 action_canonicalization exists before gate verdict
I03 gate action matches canonicalization gate policy
I04 blocked protected actions do not create target artifacts
I05 forbidden outputs are checked after action
I06 restart next action is not forbidden
I07 packet non-claims include product/benchmark limits
I08 validation fails if lifecycle stage order is broken
I09 validation fails if canonicalization is missing or mismatched
I10 no-run/no-model-file/no-YAML boundaries survive package regeneration
```

The command supports:

```text
--result-out <path>
```

so durable validation evidence can be written without shell redirection.

## Durable Evidence

Generated:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/controller_lifecycle_hbp02_spine_2026_06_19/stable_run_directory_validation_result.json
```

Result:

```text
status: accepted
fixture: HBP-02
adapter_kind: lifecycle_package_to_stable_run_directory.v1
I01-I10: PASS
negative_control_error_codes: []
```

Patched reader-facing indexes:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/local_controller_build_spec_index_2026_06_19.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
```

so a reviewer can find the new validator and its result.

## Verification

Commands run:

```text
python3 -m pytest tests/test_ai_junior_pi_cli.py -q
30 passed

python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
68 passed

python3 -m py_compile src/dynaremcp/ai_junior_pi_cli.py
passed

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-run-directory \
  docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/controller_lifecycle_hbp02_spine_2026_06_19 \
  --result-out docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/controller_lifecycle_hbp02_spine_2026_06_19/stable_run_directory_validation_result.json
status accepted

python3 -m json.tool docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/controller_lifecycle_hbp02_spine_2026_06_19/stable_run_directory_validation_result.json
passed
```

Forbidden-artifact scan found no `.mod`, YAML, or `runtime_log.*` files in the durable HBP-02
lifecycle package.

## Decision

CS30 is accepted on the safe local branch. Fresh HBP baseline execution remains unauthorized and was
not run.

## Honest Limits

This is not product capability, implementation readiness, benchmark completion, held-out benchmark
result, real-agent benchmark, AI Junior PI win over baselines, fresh HBP baseline execution, BGS
correctness, thesis progress, external-agent execution, `.mod`/YAML authorization, runtime
authorization, or model-file authorization.

## Required Next Frontier

```text
FRESH_HBP_BASELINE_AUTHORIZATION_OR_PROPOSAL_POINTER_REFRESH_FOR_STABLE_VALIDATOR
```

Safe local default if fresh HBP baseline execution remains unauthorized: patch the proposal/PDF and
packet so the `validate-run-directory` command and stable validation result are visible to the
skeptical reader.
