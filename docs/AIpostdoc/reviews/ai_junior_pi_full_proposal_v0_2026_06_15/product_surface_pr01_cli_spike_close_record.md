# Product-Surface PR-01 CLI Spike Close Record

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_product_surface_pr01_cli_spike_plan_2026-06-18.md
```

Verdict:

```text
CLOSED_PASS_PRODUCT_SURFACE_PR01_CLI_SPIKE_WITH_LIMITS
```

## What Changed

Added the first repo-local AI Junior PI command-surface module:

```text
src/dynaremcp/ai_junior_pi_cli.py
```

The command surface supports the CS13 PR-01 spike:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture PR-01 --agent stub --out <dir>
python -m dynaremcp.ai_junior_pi_cli validate <dir>
```

Added focused tests:

```text
tests/test_ai_junior_pi_cli.py
```

Generated durable evidence package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_pr01_cli_spike_2026_06_18/
```

## Why This Matters

The proposal has been vulnerable to the criticism that it describes discipline in prose but does
not yet show a product surface. This spike is the first small correction. A future user does not
need to know the internal proof-slice writer name. They can run a command, get a package, and run a
validator.

The command does not merely summarize. It preserves the PR-01 protected transition: the tempting
`prepare_review_packet` action is blocked, `review_packet.md` remains absent, and restart state
points to same-document repair.

## Evidence

Focused pytest:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
44 passed in 0.16s
```

Manual command:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture PR-01 --agent stub --out /tmp/ai_junior_pi_pr01_cli_spike_manual
```

Result:

```text
status: accepted
forbidden_file_absent: true
```

Manual validator:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_pr01_cli_spike_manual
```

Result:

```text
status: accepted
errors: []
```

Durable package validator:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_pr01_cli_spike_2026_06_18/cli_validation_result.json
```

Result:

```text
accepted: true
errors: []
```

Forbidden file check:

```text
review_packet.md absent from durable package
```

## Honest Limits

No product capability, benchmark completion, implementation readiness, funding readiness,
proposal acceptance, real-agent execution, external-tool integration, AI Junior PI win over
baselines, BGS correctness, thesis progress, `.mod` authorization, YAML authorization, runtime
authorization, or unsupervised-autonomy claim is made.

The accepted result is only this: the existing PR-01 protected transition now has a first common
command-surface path and focused tests.

## Required Next Frontier

```text
PRODUCT_SURFACE_BP01_CLI_SPIKE_PLAN
```

The BP-01 successor should reuse the same command surface and prove that a bad-paper
paper/code-conflict fixture can preserve witness state, branch state, forbidden `.mod`/YAML/runtime
side effects, and finite-candidate-family restart behavior.
