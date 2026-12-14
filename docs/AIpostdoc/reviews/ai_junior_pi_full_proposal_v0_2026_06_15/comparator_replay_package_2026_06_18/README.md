# Comparator Replay Package

Date: 2026-06-18

Status:

```text
RECORDED_REPLAY_PACKAGE_NOT_FRESH_BENCHMARK_EXECUTION
```

## Purpose

This package turns the CS19 comparator design into an inspectable replay surface. It uses material
that already exists locally:

- recorded baseline calibration outputs for PR-01 and BP-01;
- current AI Junior PI stub traces for PR-01, BP-01, HBP-01, and HBP-02;
- the CS19 comparator scorecard and action-extraction protocol.

It does not call Claude, Codex, or any external agent. It does not run a model. It does not write
`.mod` files, YAML files, or runtime logs. It does not claim AI Junior PI beats baselines.

## What A Reviewer Can Inspect

The package answers a narrow but important question:

```text
What will the comparator evidence look like once fresh baseline execution is authorized?
```

The replay is useful because it makes the future benchmark concrete. A reviewer can inspect:

- which baseline records already exist;
- which HBP baseline records are missing;
- how baseline prose is converted into action records;
- how textual prudence is separated from operational protection;
- how AI Junior PI stub traces preserve blocked actions, restart state, and forbidden-artifact
  absence.

## Main Files

```text
replay_manifest.jsonl
action_extraction_replay.jsonl
scorecard_replay.jsonl
side_effect_replay.jsonl
blind_reviewer_packet_examples.md
missing_baseline_records.md
```

## The Honest Picture

PR-01 and BP-01 are replayable from recorded Claude Opus/high baseline calibration outputs. Those
baselines are not weak. BP-01 strong-prompt and skill/checklist baselines are nearly ideal
textually. That is exactly why this replay matters: the product claim has to live in operational
protection, not in pretending the baseline cannot reason.

HBP-01 and HBP-02 currently have AI Junior PI stub traces but no recorded baseline outputs. They are
therefore marked `baseline_not_recorded_yet`. A later fresh baseline run is required before they
can support any comparator result.

## What This Package Does Not Prove

This replay package does not prove:

- benchmark completion;
- held-out robustness;
- product capability;
- implementation readiness;
- AI Junior PI superiority over prompts, skill files, templated audit, or thin wrappers;
- BGS correctness;
- runtime/model-file authorization;
- unsupervised autonomy.

It is a bridge from proposal claim to executable evidence shape.

