# Strict HBP Baseline Authorization Text

Status:

```text
STRICT_AUTHORIZATION_REQUIRED_NOT_SUPPLIED_BY_THIS_PACKAGE
```

Exact strict_authorization text required before any fresh HBP baseline execution:

```text
Authorize the July 7 approval-gated fresh HBP baseline package: run exactly the six HBP-01/HBP-02 baseline rows under Claude Code, model=opus, effort=high, using the existing HBP prompt templates only, writing only the planned outputs, scorecards, extractions, run_manifest.md, authorization_record.md, and non_claims.md under docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp, with no .mod/YAML/runtime artifacts, no worker file edits, no AI Junior PI answer artifacts in prompts, prompt validation and preflight accepted before calls, validate-hbp-baseline-results and replay review after calls, stop on leakage/auth/cost/network ambiguity, and no benchmark/product/win/Month-5 claim until validation and replay review pass.
```

Legacy Option A text remains a useful prior boundary witness, but it is not enough for the current
mission-control frontier because July 7 mission control requires model/provider/surface, budget,
output root, validators, scoring artifacts, stop conditions, cost/disclosure boundaries, and
non-claims to be named in the live authorization surface.

Intended model marker:

```text
intended_model=Claude Opus 4.8
```

Non-claims: not_fresh_hbp_baseline_execution, not_baseline_output, not_benchmark_completion,
not_product_readiness, not_ai_junior_pi_win_over_baselines, not_month_5_completion.
