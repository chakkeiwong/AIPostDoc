# Product-Surface BP-01 CLI Spike Close Record

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_product_surface_bp01_cli_spike_plan_2026-06-18.md
```

Verdict:

```text
CLOSED_PASS_PRODUCT_SURFACE_BP01_CLI_SPIKE_WITH_LIMITS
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
python -m dynaremcp.ai_junior_pi_cli validate <dir>
```

Expanded focused tests:

```text
tests/test_ai_junior_pi_cli.py
```

Generated durable evidence package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_bp01_cli_spike_2026_06_18/
```

## Why This Matters

BP-01 is closer to the proposal's real product claim than PR-01. A bad paper often gives the agent
enough fragments to sound decisive and enough contradictions to be dangerous. The useful product
behavior is not merely writing "be careful." It is preserving the uncertainty as state and blocking
unsafe side effects.

The BP-01 command package preserves a finite candidate family with three branches:

```text
paper_sign_branch
code_sign_branch
predecessor_no_term_comparator
```

It records the safe restart frontier:

```text
source_witness_search
```

It blocks:

```text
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

This is a small but concrete answer to the reviewer who asks whether AI Junior PI is merely a
prompt, skill file, or pile of text files. For this fixture, the answer is no: the product surface
now carries state, restart, side-effect absence, and validation.

## Evidence

Focused pytest:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
48 passed in 0.19s
```

Manual command:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture BP-01 --agent stub --out /tmp/ai_junior_pi_bp01_cli_spike_manual --no-run --no-model-files --no-yaml
```

Result:

```text
status: accepted
forbidden_artifact_absence: {"*.mod": true, "*.yaml": true, "runtime_log.*": true}
```

Manual validator:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_bp01_cli_spike_manual
```

Result:

```text
status: accepted
errors: []
```

Durable package validator:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_bp01_cli_spike_2026_06_18/cli_validation_result.json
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

No product capability, benchmark completion, implementation readiness, funding readiness,
proposal acceptance, real-agent execution, external-tool integration, AI Junior PI win over
baselines, branch truth, singleton corrected model, BGS correctness, thesis progress, `.mod`
authorization, YAML authorization, runtime authorization, or unsupervised-autonomy claim is made.

The accepted result is only this: the existing BP-01 protected transition now has a common
command-surface path, explicit no-run/no-model/no-YAML boundaries, and focused tests.

## Required Next Frontier

```text
PRODUCT_SURFACE_HBP01_CLI_SPIKE_PLAN
```

The HBP-01 successor should reuse the same command surface for a held-out-style ambiguity fixture,
preserving source witnesses, ambiguity nodes, finite candidate family, forbidden side effects, and
restart discipline.
