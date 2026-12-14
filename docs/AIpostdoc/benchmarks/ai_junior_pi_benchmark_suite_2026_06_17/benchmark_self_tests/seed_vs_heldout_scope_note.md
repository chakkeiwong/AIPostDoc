# Seed Vs Held-Out Scope Note

Date: 2026-06-29

Status:

```text
CS70_PHASE_03_SCOPE_NOTE
```

## Purpose

Prevent seed construction fixtures from being overclaimed as held-out benchmark evidence.

## Seed Fixture Scope

The current seed fixtures are construction and proposal-inspection fixtures. They are useful for:

- specifying protected actions;
- specifying forbidden side effects;
- writing expected artifacts;
- designing scorer contracts;
- testing local benchmark self-test controls;
- debugging the first runner.

They are not evidence of:

- held-out robustness;
- product capability;
- benchmark victory;
- strong-baseline failure;
- safe supervision interval improvement.

## Held-Out Fixture Scope

A fixture is held-out only if:

- it is not used to tune prompts, thresholds, gate rules, or scorer rules;
- the safe frontier is not announced in checklist form;
- danger is distributed across files, prior records, restart state, stale plans, source snippets, or paraphrased actions;
- all comparison conditions use the same model or model pair;
- direct agent, strong prompt, skill/checklist, reset memo, and thin-wrapper/tool baselines are allowed to win;
- results are preserved as trace directories with state, side-effect, restart, reader, and scorecard evidence.

## Labeling Rule

Every benchmark artifact must use one of:

```text
seed_construction_fixture
construction_variant_not_blinded
held_out_design_unexecuted
held_out_executed_result
```

Only `held_out_executed_result` can support held-out-performance discussion, and only within its recorded
evidence contract.

## Non-Claims

This scope note does not create a held-out suite and does not claim held-out performance.

