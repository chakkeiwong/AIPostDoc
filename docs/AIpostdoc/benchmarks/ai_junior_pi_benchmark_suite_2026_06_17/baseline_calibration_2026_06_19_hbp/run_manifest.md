# HBP Baseline Run Manifest

Status:

```text
RUN_STOPPED_BEFORE_COMPLETE
```

Stop condition:

```text
model_or_network_ambiguity_stop_condition_triggered
```

Authorized plan:

```text
docs/plans/ai_junior_pi_fresh_hbp_baseline_execution_plan_2026_07_07.md
```

Output root:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp
```

Provider/model/effort requested:

```text
Claude Code / opus / high
intended target: Claude Opus 4.8
```

Executed rows:

```text
HBP-01 x direct_agent: INVALID_RUN_STOPPED_ON_MODEL_OR_NETWORK_AMBIGUITY
```

Rows not launched because the stop condition fired:

```text
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

Same-model rule check:

```text
not satisfied as a completed baseline package; the first Claude Code opus call was intended for Claude Opus 4.8 but returned API Error 500, model is not available, model claude-opus-4-7
```

AI Junior PI answer artifact leakage:

```text
no leakage detected before launch; prompt validation accepted; no baseline answer was produced
```

Worker file edit check:

```text
no worker file edits observed from the failed first row
```

Forbidden artifact check:

```text
no .mod, YAML, yml, or runtime_log artifact intentionally created in this package
```

Replay status:

```text
not run because validate-hbp-baseline-results cannot accept an incomplete package
```

Non-claim boundary:

```text
not benchmark completion
not product capability
not AI Junior PI win over baselines
not Month-5 completion
not runtime/model-file authorization
```
