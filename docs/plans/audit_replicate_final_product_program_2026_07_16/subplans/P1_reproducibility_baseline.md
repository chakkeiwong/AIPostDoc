# P1 Subplan: Reproducibility Baseline

Status: `PENDING_P0`

## Objective

Close the default-test-isolation defect and make Milestone 14 clean-checkout
claims exactly match tracked replayability.

## Entry Conditions

- P0 architecture accepted;
- original Aguiar default-environment failure reproduced;
- compact witness limitations remain unchanged.

## Required Artifacts

- focused test-isolation repair;
- tracked Milestone 14 reproducibility-scope certificate;
- focused and default-environment test results;
- `results/P1_result.md`.

## Checks And Review

- run original spectral and decision-rule tests with
  `CUDA_VISIBLE_DEVICES` absent;
- run compact witness tests;
- verify clean-checkout claims distinguish derived replay from absent MAT,
  recurrence, and cross-seed replay;
- run mission validator and diff hygiene.

## Evidence Contract

Primary pass: default tests need no undocumented caller environment, and no
tracked control/report surface implies replay of absent raw witnesses. CPU-only
scientific commands must still explicitly hide GPU devices.

## Forbidden Claims And Actions

- no claim that raw MAT extraction or ten-seed identity was rerun;
- no regeneration or mutation of historical runtime outputs;
- no new model execution.

## Handoff

P2 receives a green default baseline and a precise reproducibility boundary.
Repair test ordering or documentation drift in place; stop only if honest
scope narrowing cannot resolve unavailable evidence.
