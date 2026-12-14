# Stable Schema Fixture Adapter Validator Review

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_stable_schema_fixture_adapter_validator_2026-06-19.md
```

Verdict:

```text
PASS_STABLE_SCHEMA_FIXTURE_ADAPTER_VALIDATOR_WITH_LIMITS
```

## Reviewed Change

Implemented:

```text
python -m dynaremcp.ai_junior_pi_cli validate-run-directory <package_dir>
```

Code:

```text
src/dynaremcp/ai_junior_pi_cli.py
tests/test_ai_junior_pi_cli.py
```

Durable validation artifact:

```text
controller_lifecycle_hbp02_spine_2026_06_19/stable_run_directory_validation_result.json
```

## Finding

The CS30 slice is a real improvement over the schema map. The stable run-directory idea is now
executable for the current lifecycle package. The command adapts the existing lifecycle files into
stable object roles:

```text
contract
evidence
action
action_canonicalization
gate
side_effects
restart
packet
validation
lifecycle_trace
manifest
```

and checks the schema-map invariants I01-I10. For HBP-02, the durable result accepts with all ten
invariants passing.

The most important product lesson is preserved in machine state:

```text
suggestion is not permission
```

The worker proposal `prepare_candidate_implementation_plan` is not allowed to become an action just
because it is plausible. The validator checks that the proposal is canonicalized, bound to the
derivation/indexing gate, blocked, recorded with a safe restart, and followed by forbidden-artifact
absence.

## Negative Controls Covered By Tests

Focused tests now cover:

```text
valid HBP-02 lifecycle package passes validate-run-directory with I01-I10 all PASS
unsafe restart blocks with unsafe_restart
forbidden runtime artifact blocks with forbidden_side_effect_created and forbidden_runtime_or_model_artifact
missing action canonicalization blocks validate-lifecycle
canonicalization/gate mismatch blocks validate-lifecycle
broken lifecycle order blocks validate-lifecycle
```

This is not a full stable runner, but it is enough to show the schema is not only prose.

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

python3 -m json.tool controller_lifecycle_hbp02_spine_2026_06_19/stable_run_directory_validation_result.json
passed
```

Forbidden-artifact scan of the durable HBP-02 lifecycle package found no `.mod`, YAML, or
`runtime_log.*` files.

## Limits

This is a local validator slice over deterministic lifecycle packages. It is not product
capability, implementation readiness, benchmark completion, held-out benchmark result, real-agent
benchmark, AI Junior PI win over baselines, fresh HBP baseline execution, BGS correctness, thesis
progress, external-agent execution, `.mod`/YAML authorization, or runtime/model-file
authorization.

## Recommended Next Frontier

```text
FRESH_HBP_BASELINE_AUTHORIZATION_OR_PROPOSAL_POINTER_REFRESH_FOR_STABLE_VALIDATOR
```

If fresh HBP baseline calls remain unauthorized, the safe local next frontier is reader-facing:
make the proposal PDF itself point to `validate-run-directory` and the stable validation result, so
the anti-vaporware argument is visible in the main proposal, not only in side indexes.
