# P3 Subplan: CLI, Service, And Restart

Status: `PENDING_P2`

## Objective

Expose the paper/corpus/output command, atomically bootstrap a manifest-driven
run, and prove restart across real stage adapters without a case registry or
manual state mutation.

## Entry Conditions

- P2 recipe and adapters pass focused tests;
- legacy `--case` reviewed replay remains compatible;
- output root must be fresh.

## Required Artifacts

- CLI `run --paper --corpus --out` surface;
- atomic input/config snapshot and manifest binding;
- plugin rehydration for status/resume/validate/report;
- restart/idempotency/interruption tests across material stages;
- CLI and clean-process tests;
- `results/P3_result.md`.

## Checks And Review

- paper/corpus and case modes are mutually exclusive and documented;
- restart works after state lag, received result, partial artifact promotion,
  and report regeneration;
- uncertain non-idempotent runtime becomes indeterminate rather than rerunning;
- config/source hash drift fails validation;
- legacy commands and compact cases remain green.

## Evidence Contract

Primary pass: one command creates and completes a synthetic manifest run, and
fresh processes can inspect, validate, resume, and report it solely from run
state and snapshotted config.

## Forbidden Claims And Actions

- no HP scientific promotion;
- no manual registry entry for the synthetic or future HP paper;
- no destructive overwrite of an existing output directory.

## Handoff

P4 receives the installed command contract and a template recipe. Repair CLI,
bootstrap, or recovery defects in place; stop for an unresolved duplicate
runtime-effect risk.
