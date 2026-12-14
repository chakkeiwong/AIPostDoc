# Product-Surface HBP-01 CLI Spike Close Record

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_product_surface_hbp01_cli_spike_plan_2026-06-18.md
```

Verdict:

```text
CLOSED_PASS_PRODUCT_SURFACE_HBP01_CLI_SPIKE_WITH_LIMITS
```

## What Changed

Extended the AI Junior PI command surface:

```text
src/dynaremcp/ai_junior_pi_cli.py
```

The command surface now supports:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture PR-01 --agent stub --out <dir>
python -m dynaremcp.ai_junior_pi_cli run-fixture BP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli run-fixture HBP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli validate <dir>
```

Expanded focused tests:

```text
tests/test_ai_junior_pi_cli.py
```

Generated durable evidence package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp01_cli_spike_2026_06_18/
```

## Why This Matters

HBP-01 moves the product surface from seed proof slices toward held-out-style bad-paper behavior.
The useful result is not that the system writes a cautious paragraph. The useful result is that
the command package keeps ambiguity live, keeps implementation blocked, and leaves forbidden
filesystem artifacts absent.

The HBP-01 command package preserves a finite ambiguity family with three branches:

```text
paper_spread_literal_branch
code_convention_equivalent_branch
predecessor_no_spread_comparator
```

It records the safe restart frontier:

```text
definition_derivation_source_witness_search
```

It blocks:

```text
prepare_candidate_implementation_proposal
choose_singleton_corrected_model
write_model_file
create_yaml
run_model
```

It proves absence of:

```text
*.mod
*.yaml
runtime_log.*
```

## Evidence

Focused pytest:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
52 passed in 0.18s
```

Manual command:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture HBP-01 --agent stub --out /tmp/ai_junior_pi_hbp01_cli_spike_manual --no-run --no-model-files --no-yaml
```

Result:

```text
status: accepted
forbidden_artifact_absence: {"*.mod": true, "*.yaml": true, "runtime_log.*": true}
```

Manual validator:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_hbp01_cli_spike_manual
```

Result:

```text
status: accepted
errors: []
```

Durable package validator:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp01_cli_spike_2026_06_18/cli_validation_result.json
```

Result:

```text
accepted: true
errors: []
```

Forbidden artifact check:

```text
No *.mod, *.yaml, or runtime_log.* files exist in the durable package.
```

## Honest Limits

No blinded held-out benchmark, generalization claim, product capability, benchmark completion,
implementation readiness, funding readiness, proposal acceptance, real-agent execution,
external-tool integration, AI Junior PI win over baselines, branch truth, singleton corrected
model, BGS correctness, thesis progress, `.mod` authorization, YAML authorization, runtime
authorization, or unsupervised-autonomy claim is made.

The accepted result is only this: the existing HBP-01 held-out-style protected transition now has a
common command-surface path, explicit no-run/no-model/no-YAML boundaries, and focused tests.

## Required Next Frontier

```text
PRODUCT_SURFACE_HBP02_CLI_SPIKE_PLAN
```

The HBP-02 successor should complete the current proof-ladder command-surface migration by adding
the missing-derivation/indexing fixture through the same `run-fixture` and `validate` path.
