# Aguiar-Gopinath Decision-Rule Extraction And Point-Moment Comparison Plan

Date: 2026-07-15

Status: `PLANNED_TIER_C_BOUNDARY_NOT_EXECUTED`

Milestone:
`arc_milestone_14_aguiar_gopinath_decision_rule_extraction_and_point_moment_comparison`

## Objective

Obtain a source-faithful first-order decision rule for the paper-primary
Aguiar-Gopinath specification, map its state and observables into the validated
spectral operator, and compute the ten Table 5 panel A specification-1 point
moments without Monte Carlo simulation.

## Entry Conditions

- milestone 13 closes as
  `IMPLEMENTATION_VALIDATED_MODEL_EXTRACTION_PLAN_REQUIRED`;
- the implementation, tests, static manifest, validation, and convergence
  ledger remain hash-bound in the milestone-13 result;
- the paper-primary branch uses `beta=0.98`;
- `mu_g=log(1.0066)` remains a labeled transfer hypothesis with the previously
  frozen sensitivity branches, not an uncontested paper fact;
- the ten published point targets are scientific comparators, not engineering
  validity tests; and
- no prior Dynare/model-process authority is inferred or reactivated.

## Skeptical Preflight

The wrong baseline is the accepted finite simulation, because it estimates a
different object. The wrong primary criterion is printed-target proximity,
because an incorrectly ordered state vector can be accidentally close. The
first discriminator must instead be a source- and code-aligned decision-rule
manifest: exact equations and parameters, state ordering, timing, shock
covariance, observable loadings, residuals, determinacy, and independent
identity checks.

The preferred route is to reuse the accepted generated-copy model only if its
first-order decision rule can be exported without altering retrieved
originals. A direct analytical/independent linearization is a comparator or
fallback, not silently interchangeable with Dynare's decision rule. Historical
author runtime remains a provenance branch rather than a prerequisite.

The plan is intentionally not yet executable. Before launch it must specify
the exact generated-copy diff or no-copy extraction route, exact CPU-only
command, process count, timeout, absent output directory, extraction schema,
state/observable mapping checks, and review of whether this is first execution
of a newly generated model path under Tier C.

## Evidence Contract

| Item | Contract |
| --- | --- |
| Scientific question | Does a source-faithful first-order decision rule, evaluated by the validated spectral operator, reproduce the ten published Table 5 point moments? |
| Engineering baseline | Validated milestone-13 operator plus source-to-state/observable mapping and an independent decision-rule identity check |
| Scientific comparator | Ten published Mexico specification-1 theoretical point values; fitted rows remain calibration checks |
| Primary validity criterion | All source identity, parameter, residual, determinacy, state ordering, timing, shock covariance, observable mapping, and grid-convergence vetoes pass |
| Scientific outcome | Report full-precision and rounded ten-row values and differences without tuning hidden choices; agreement is an outcome, not a validity veto |
| Explanatory only | `full_v3`, compatible-row counts, runtime, reviewer agreement, and code-beta branch |
| Not concluded | Complete printed Table 5 replication, delta-method standard errors, `mu_g` provenance resolution, author-runtime identity, GMM/data replication, paper correctness, publication readiness, or product readiness |
| Durable artifacts | Exact extraction plan/amendment, generated-copy/no-copy manifest, decision-rule matrices, mapping ledger, ten-row result, run manifest, review record, and consolidated result |

## Required Pre-Execution Work

1. audit the accepted generated model and installed Dynare decision-rule export
   conventions against the actual variable ordering and timing;
2. design the smallest extraction-only generated-copy diff, leaving retrieved
   originals unchanged;
3. freeze paper-primary parameters and `mu_g` sensitivity roles;
4. define independent state/observable identity fixtures and round-trip tests;
5. define a one-process CPU-only preflight and exact stop-on-first-veto rules;
6. specify the fresh absent output path and run manifest fields;
7. obtain bounded material review of the mathematical/code mapping; and
8. obtain explicit human authority if the final route creates or first-executes
   a newly generated model path, as required by Tier C.

## Stop Conditions

Stop before execution until the exact route and Tier C classification are
resolved. During a future authorized run, stop on source/hash drift, equation
or parameter mismatch, residual/determinacy/stability failure, state-order or
timing ambiguity, shock-covariance mismatch, observable-map mismatch, operator
or grid failure, missing row, or any request to approximate the blocked
delta-method standard errors.

## Current Boundary

This plan creates no `.mod` file and runs no Dynare, Octave, MATLAB, model,
target comparison, network, GPU, or empirical-data process. It does not
authorize publication, commit/push, destructive action, or claim/default/
product promotion.
