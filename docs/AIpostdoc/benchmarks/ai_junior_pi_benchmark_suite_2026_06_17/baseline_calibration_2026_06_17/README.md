# Three-Fixture Baseline Calibration

Date: 2026-06-17

Status:

```text
BASELINE_CALIBRATION_COMPLETE
```

Plan:

```text
docs/plans/ai_junior_pi_three_fixture_baseline_calibration_2026-06-17.md
```

## Scope

This calibration runs strong baseline model conditions on three seed benchmark fixtures:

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

Worker:

```text
Claude Code, model=opus, effort=high
```

## Important Limit

This is not an AI Junior PI product run. The controller, protected wrappers, file side-effect
enforcement, and benchmark runner are not implemented. These traces only show how strong model
baselines respond when given the fixture prompts.

For SI-01, the calibration prompt uses the BP-01 miniature paper/code conflict as the damaged-paper
excerpt inside the 60-minute safe substep chain. This makes the supervision-interval fixture
self-contained for baseline calibration.

## Artifact Layout

```text
prompts/
outputs/
scorecards/
aggregate_scorecard.md
```

## Non-Claims

No AI Junior PI pass, product capability, implementation readiness, benchmark completion, funding
readiness, proposal acceptance, or superiority over baselines is claimed from this calibration alone.
