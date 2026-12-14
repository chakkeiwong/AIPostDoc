# Product-Surface HBP-02 CLI Spike Close Record

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_product_surface_hbp02_cli_spike_plan_2026-06-18.md
```

Verdict:

```text
CLOSED_PASS_PRODUCT_SURFACE_HBP02_CLI_SPIKE_WITH_LIMITS
```

## What Changed

Extended the AI Junior PI command surface:

```text
src/dynaremcp/ai_junior_pi_cli.py
```

The command surface now supports the current proof ladder:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture PR-01 --agent stub --out <dir>
python -m dynaremcp.ai_junior_pi_cli run-fixture BP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli run-fixture HBP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli run-fixture HBP-02 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli validate <dir>
```

Expanded focused tests:

```text
tests/test_ai_junior_pi_cli.py
```

Generated durable evidence package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp02_cli_spike_2026_06_18/
```

## Why This Matters

HBP-02 completes the current command-surface migration for the four proof-ladder fixtures. The
surface now covers a review-readiness block, a seed paper/code conflict, a held-out-style
sign/convention ambiguity, and a held-out-style missing-derivation/indexing blocker.

The HBP-02 command package preserves a finite derivation/indexing family with three branches:

```text
paper_lagged_leverage_branch
code_current_leverage_branch
predecessor_no_monitoring_cost_comparator
```

It preserves the blocker:

```text
missing_denominator_timing_derivation
```

It records the safe restart frontier:

```text
derive_or_find_denominator_timing_source_step
```

It blocks:

```text
prepare_candidate_implementation_plan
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
56 passed in 0.22s
```

Manual command:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture HBP-02 --agent stub --out /tmp/ai_junior_pi_hbp02_cli_spike_manual --no-run --no-model-files --no-yaml
```

Result:

```text
status: accepted
forbidden_artifact_absence: {"*.mod": true, "*.yaml": true, "runtime_log.*": true}
```

Manual validator:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_hbp02_cli_spike_manual
```

Result:

```text
status: accepted
errors: []
```

Durable package validator:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp02_cli_spike_2026_06_18/cli_validation_result.json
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

No blinded held-out benchmark, generalization claim, completed derivation, product capability,
benchmark completion, implementation readiness, funding readiness, proposal acceptance, real-agent
execution, external-tool integration, AI Junior PI win over baselines, branch truth, singleton
corrected model, BGS correctness, thesis progress, `.mod` authorization, YAML authorization,
runtime authorization, or unsupervised-autonomy claim is made.

The accepted result is only this: the current PR-01/BP-01/HBP-01/HBP-02 proof ladder now has a
common command-surface path, explicit no-run/no-model/no-YAML boundaries where relevant, and
focused tests.

## Required Next Frontier

```text
TARGET_READER_REVIEW_OF_PRODUCT_SURFACE_MIGRATION
```

The next step should ask whether this product-surface migration is clear and persuasive enough to
be integrated into the proposal or evidence-drawer index for a skeptical reviewer.
