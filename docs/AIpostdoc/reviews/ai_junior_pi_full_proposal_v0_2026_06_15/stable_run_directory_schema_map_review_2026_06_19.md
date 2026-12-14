# Stable Run-Directory Schema Map Review

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_stable_run_directory_schema_map_2026-06-19.md
```

Verdict:

```text
PASS_STABLE_RUN_DIRECTORY_SCHEMA_MAP_WITH_LIMITS
```

## Reviewed Artifact

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/stable_run_directory_schema_map_2026_06_19.md
```

## Finding

The schema map closes the CS28 gap. It translates the current fixture-specific package files into a
stable run-directory contract a builder can implement:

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

The map is useful because it names, for each object:

- purpose;
- writer;
- readers;
- required fields;
- invariant;
- current evidence;
- missing implementation work.

It also includes fixture adapter rows, protected invariants I01-I10, negative controls, and first
builder tickets. This keeps the next implementation from becoming another pile of fixture-specific
files.

## Verification

Referenced files checked present:

```text
stable_run_directory_schema_map_2026_06_19.md
local_controller_build_spec_index_2026_06_19.md
src/dynaremcp/ai_junior_pi_cli.py
tests/test_ai_junior_pi_cli.py
```

Required markers found:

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

Build-spec index now points to:

```text
stable_run_directory_schema_map_2026_06_19.md
stable run-directory fixture adapters and generic validate-run-directory command
```

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
65 passed
```

## Limits

This is a schema map, not a code migration. It does not prove the schema works beyond the four
fixtures. It does not implement a generic `validate-run-directory` command. It does not run a real
agent or fresh HBP baseline.

No fresh external-agent execution, fresh HBP baseline run, real-agent benchmark, held-out benchmark
result, benchmark completion, product capability, implementation readiness, funding readiness,
proposal acceptance, AI Junior PI win over baselines, branch truth, singleton corrected model,
completed derivation, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised-autonomy claim is made.

## Recommended Next Frontier

```text
FRESH_HBP_BASELINE_AUTHORIZATION_OR_STABLE_SCHEMA_FIXTURE_ADAPTER_AND_VALIDATOR
```

If fresh HBP baselines remain unauthorized, the safe local next frontier is to implement or design
the first adapter/validator slice: adapt current PR-01/BP-01/HBP-01/HBP-02 packages into the stable
object names and check protected invariants I01-I10 without changing runtime/model-file authority.
