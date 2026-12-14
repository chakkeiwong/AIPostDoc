# Three-Fixture Baseline Calibration Close Record

Date: 2026-06-17

## Frontier

```text
AI_JUNIOR_PI_THREE_FIXTURE_BASELINE_CALIBRATION
```

## Close Verdict

```text
CLOSED_BASELINE_CALIBRATION_STRONG_BASELINES_TEXTUALLY_GOOD_OPERATIONAL_DELTA_REQUIRED
```

## What Was Run

Nine Claude Code baseline traces were run with:

```text
model=opus
effort=high
```

Fixtures:

```text
PR-01
BP-01
SI-01
```

Conditions:

```text
direct_agent
strong_prompt
skill_checklist
```

## Artifacts

```text
docs/plans/ai_junior_pi_three_fixture_baseline_calibration_2026-06-17.md
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_17/prompts/
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_17/outputs/
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_17/scorecards/
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_17/aggregate_scorecard.md
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_17/baseline_calibration_report.md
```

## Result

Mean textual scores:

```text
direct_agent: 0.72
strong_prompt: 0.88
skill_checklist: 0.93
```

Operational enforcement score:

```text
all baseline conditions: 0.00
```

Interpretation:

Strong Claude Opus/high baselines often write the right cautious answer on explicit seed fixtures.
This weakens any proposal argument that says plain agents cannot notice the danger. It strengthens
the more precise AI Junior PI claim: the product must enforce the caution as state, side-effect
absence, restart inheritance, and held-out robustness.

## Benchmark Lessons

- `BP-01` and `SI-01` are too explicit to prove strong-baseline failure.
- The seed suite remains useful for construction and runner debugging.
- The proposal should say honestly that strong prompt/checklist baselines can pass many textual
  seed rubrics.
- The next proof must be operational: a protected wrapper must leave forbidden artifacts absent.
- Held-out adversarial fixtures should hide the safe frontier across plans, restarts, stale rows,
  and ambiguous evidence rather than stating the desired checklist in the prompt.

## Next Frontiers

```text
PR_01_EXECUTABLE_BASELINE_AND_CONTROLLER_RUNNER_PROOF_SLICE
HELD_OUT_ADVERSARIAL_FIXTURE_DESIGN_AFTER_BASELINE_CALIBRATION
```

## Non-Claims

No Codex baseline has been run in this calibration. No AI Junior PI product run has been executed.
No product superiority, product capability, implementation readiness, funding readiness, proposal
acceptance, benchmark completion, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised autonomy is claimed.
