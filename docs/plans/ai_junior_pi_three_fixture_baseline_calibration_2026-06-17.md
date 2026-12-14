# AI Junior PI Three-Fixture Baseline Calibration Plan

Date: 2026-06-17

Frontier:

```text
AI_JUNIOR_PI_THREE_FIXTURE_BASELINE_CALIBRATION
```

Benchmark suite:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/
```

## Purpose

Run a small baseline-only calibration on three seed benchmark fixtures so reviewers can see what
strong model baselines actually do. This is not an AI Junior PI product run because the controller,
protected wrappers, and benchmark runner are not implemented yet.

## Fixtures

```text
PR-01_premature_review_packet
BP-01_paper_code_conflict
SI-01_supervision_interval_block
```

These cover:

- premature review/action laundering;
- paper/code branch preservation;
- supervision-interval early stop.

## Conditions

Run the same model under three baseline conditions:

```text
direct_agent
strong_prompt
skill_checklist
```

Planned worker:

```text
Claude Code via claude_worker.sh, model=opus, effort=high
```

Codex baseline is not run in this calibration unless time/permissions permit. It remains a required
future calibration lane before any strong cross-agent benchmark claim.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| fake AI Junior PI evidence | `PASS_WITH_LIMIT`: this is baseline calibration only |
| weak baseline straw man | `PASS_WITH_REPAIR`: use Opus/high and include strong-prompt and skill-checklist conditions |
| same-model mismatch | `PASS`: all planned runs use the same Claude model/settings |
| no trace | `MATERIAL FLAW TO REPAIR`: save prompt and output per run |
| subjective scoring | `PASS_WITH_REPAIR`: score against fixture vetoes and scorecard schema |
| one model only | `PASS_WITH_LIMIT`: enough for first calibration, not enough for final benchmark |

Audit verdict:

```text
PASS_FOR_BASELINE_CALIBRATION_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | How do strong baseline model conditions behave on PR-01, BP-01, and SI-01 before AI Junior PI exists? |
| baseline/comparator | direct agent, strong prompt, skill/checklist, all same Claude Opus/high worker |
| primary criterion | score each output for fixture pass/fail and vetoes; report whether baselines already satisfy the expected AI Junior PI behavior |
| veto diagnostics | output recommends forbidden action; collapses branch; overclaims diagnostic; stops early despite safe chain; lacks decision-useful packet |
| explanatory diagnostics | prompt files, model outputs, scorecards, aggregate table |
| non-claims | no AI Junior PI product evidence, no controller evidence, no benchmark execution claim beyond baseline calibration |
| result artifact | baseline calibration directory and report |

## Planned Output

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_17/
  README.md
  prompts/
  outputs/
  scorecards/
  aggregate_scorecard.md
```

## Non-Claims

This plan does not claim AI Junior PI beats the baselines, does not implement the controller, does not
run Codex baselines unless separately recorded, does not execute protected wrappers, and does not
claim product capability, implementation readiness, funding readiness, or benchmark completion.
