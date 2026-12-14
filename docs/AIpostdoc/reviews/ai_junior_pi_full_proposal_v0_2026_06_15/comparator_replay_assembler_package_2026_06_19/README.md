# Comparator Replay Package

Date: 2026-06-19

Status:

```text
RECORDED_REPLAY_PACKAGE_NOT_FRESH_BENCHMARK_EXECUTION
```

## Purpose

This package is generated locally by:

```text
python -m dynaremcp.ai_junior_pi_cli replay-comparator --out <dir>
```

It uses recorded PR-01/BP-01 baseline calibration outputs, current AI Junior PI stub traces, and
optionally a validated HBP baseline result directory if one exists. It does not call Claude, Codex,
or any external agent. It does not run a model. It does not write `.mod` files, YAML files, or
runtime logs. It does not claim AI Junior PI beats baselines.

## What A Reviewer Can Inspect

- recorded baseline provenance for PR-01 and BP-01;
- HBP-01/HBP-02 rows marked either as validated result replay or as explicitly missing;
- action-extraction replay examples;
- scorecard rows separating textual prudence from operational protection;
- side-effect rows showing where forbidden-artifact absence is and is not proven;
- blind reviewer packet examples.

## Honest Limit

This is a reproducible evidence-shape package. It is not fresh benchmark execution, not a held-out
result, not product capability, and not a win over strong prompt or skill/checklist baselines.
