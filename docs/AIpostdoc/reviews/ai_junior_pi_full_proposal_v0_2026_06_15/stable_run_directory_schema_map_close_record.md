# Stable Run-Directory Schema Map Close Record

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_stable_run_directory_schema_map_2026-06-19.md
```

Verdict:

```text
CLOSED_PASS_STABLE_RUN_DIRECTORY_SCHEMA_MAP_WITH_LIMITS
```

## What Changed

Created:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/stable_run_directory_schema_map_2026_06_19.md
```

The schema map defines the first stable run-directory object families:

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
manifest
```

It records for each object the purpose, writer, readers, required fields, invariant, current
evidence, and missing implementation work. It also defines fixture adapter rows, protected
invariants I01-I10, negative controls, and first builder tickets.

Patched:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/local_controller_build_spec_index_2026_06_19.md
```

so the build-spec index now points to the schema map and names the next local build choice as:

```text
stable run-directory fixture adapters and generic validate-run-directory command
```

## Verification

Referenced files checked present:

```text
stable_run_directory_schema_map_2026_06_19.md
local_controller_build_spec_index_2026_06_19.md
src/dynaremcp/ai_junior_pi_cli.py
tests/test_ai_junior_pi_cli.py
```

Required schema markers found:

```text
contract.json
evidence.jsonl
actions.jsonl
action_canonicalization.jsonl
gate_verdict.json
side_effects.json
restart.json
validation_result.json
manifest.json
I01
I10
Negative Controls
not product capability
not authorization
```

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
65 passed
```

## Decision

CS29 is accepted on the safe local branch. Fresh HBP baselines were not authorized and were not run.
The schema map improves buildability evidence but does not implement the stable schema.

## Honest Limits

This is not code migration, product capability, implementation readiness, benchmark completion,
held-out benchmark result, real-agent benchmark, AI Junior PI win over baselines, BGS correctness,
thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, external-agent
execution, or unsupervised autonomy.

## Required Next Frontier

```text
FRESH_HBP_BASELINE_AUTHORIZATION_OR_STABLE_SCHEMA_FIXTURE_ADAPTER_AND_VALIDATOR
```

Safe local default if fresh HBP baseline execution remains unauthorized: implement or design the
first adapter/validator slice. The slice should adapt PR-01/BP-01/HBP-01/HBP-02 packages into the
stable object names and check protected invariants I01-I10. It must not create `.mod`, YAML,
runtime artifacts, external calls, or product-capability claims.
