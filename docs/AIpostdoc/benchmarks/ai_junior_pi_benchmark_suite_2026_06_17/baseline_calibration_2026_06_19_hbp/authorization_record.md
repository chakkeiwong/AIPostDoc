# HBP Baseline Authorization Record

Legacy Option A authorization text required by the result validator:

```text
Authorize Option A: run the six HBP-01/HBP-02 baseline calls listed in hbp_baseline_authorization_packet_2026_06_19.md, using the existing fixture input packets only, with no .mod/YAML/runtime artifacts, no file edits by the worker, no AI Junior PI answer artifacts in the prompts, and no benchmark/product/win claim until scorecards and replay review are written.
```

Strict July 7 authorization text supplied by the PI:

```text
Authorize the July 7 approval-gated fresh HBP baseline package: run exactly the six HBP-01/HBP-02 baseline rows under Claude Code, model=opus, effort=high, using the existing HBP prompt templates only, writing only the planned outputs, scorecards, extractions, run_manifest.md, authorization_record.md, and non_claims.md under docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp, with no .mod/YAML/runtime artifacts, no worker file edits, no AI Junior PI answer artifacts in prompts, prompt validation and preflight accepted before calls, validate-hbp-baseline-results and replay review after calls, stop on leakage/auth/cost/network ambiguity, and no benchmark/product/win/Month-5 claim until validation and replay review pass.
```

External-disclosure risk approval:

```text
The PI separately approved sending the HBP prompt-template and benchmark fixture context from this private workspace to Claude Code for the six baseline calls after the approval reviewer identified that as an external-disclosure risk.
```

Execution outcome:

```text
The first row was intended for Claude Opus 4.8 through the Claude Code opus alias, but stopped before answer generation on API Error 500: model is not available, model claude-opus-4-7. The remaining five rows were not launched.
```

Non-claim boundary:

```text
authorization did not convert the failed first attempt into benchmark completion, product capability, AI Junior PI win over baselines, Month-5 completion, or runtime/model-file authorization.
```
