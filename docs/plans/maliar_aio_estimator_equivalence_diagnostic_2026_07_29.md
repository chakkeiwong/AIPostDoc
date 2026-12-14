# Maliar AiO Estimator-Equivalence Diagnostic

Date: 2026-07-29

Status: `READY_FOR_BOUNDED_CPU_EXECUTION`

## Question

Does the local two-draw AiO residual product estimate target the same
conditional squared expected residual as an independently computed nested
expectation estimate on a fixed, tractable neural DSGE residual surface?

## Scope

This is a CPU-only, non-training diagnostic. It does not alter solver weights,
architectures, defaults, data, or `dsge_hmc` production behavior. It uses fixed
network parameters, fixed economic parameters, fixed states, and independently
generated shock batches. It must run outside the current dirty `dsge_hmc`
worktree or use a read-only import path with a recorded commit.

The recorded runtime environment is `CUDA_VISIBLE_DEVICES=-1`,
`LD_PRELOAD=/home/chakwong/miniconda3/envs/tfgpu/lib/liblapacke.so`, and a
writable `MPLCONFIGDIR` under `/tmp`. The LAPACKE preload is required by the
imported `dsge_hmc` QZ operator even though this diagnostic does not invoke a QZ
solve.

## Baseline And Comparator

- **AiO comparator:** independent `eps1`, `eps2`, same current state and network,
  product estimator `mean(R(eps1) * R(eps2))`.
- **Nested reference:** for each fixed state, independently estimate
  `mean(R(eps))` with a large shock batch and square it; average across fixed
  states.
- **Optional control:** same-draw estimate `mean(R(eps)^2)`, which should be
  reported as a different target rather than treated as an AiO substitute.
- **Analytic fixture:** a two-equation linear-Gaussian residual with known
  squared-mean and second-moment targets, evaluated through independent
  estimator code before accepting the production residual comparison.

## Primary Criterion

The AiO and nested-reference estimates agree within a predeclared family-wise
1% Monte Carlo screen for every tested state/equation cell and for the
unweighted aggregate objective, and the analytic fixture passes its own
family-wise 1% screen. The same-draw control must not be silently used as the
reference.

## Diagnostics

### Hard vetoes

- non-finite residuals or estimates;
- shared-state or parameter mismatch between the two shock draws;
- failure to record independent-draw construction;
- estimator target changed by clipping, nonlinear post-processing, or hidden
  weighting;
- missing seeds, sample counts, or run manifest.

### Explanatory diagnostics

- per-equation bias estimate and Monte Carlo standard error;
- product-estimator variance and covariance;
- independence check from the sampling construction;
- same-draw control difference;
- sensitivity to shock-batch size;
- conditional/state-wise error distribution.

## Assumption Audit

The diagnostic records the scoped route assumptions from
`07_derivation_notes/aio_assumption_contract.md`: conditional i.i.d. shock
draws, measurable/integrable residuals, fixed current state and network, and a
residual target that is linear in the conditional expectation before squaring.

The audit does not assume that FB, clipping, learned residual weights,
classification, or derivative penalties inherit the same identity. Those terms
remain separate targets.

## Pre-Mortem

- **Misleading pass:** both estimators share the same coding error. Mitigation:
  implement the nested reference through an independent code path and compare
  against an analytic linear fixture where available.
- **False failure from Monte Carlo noise:** small shock batches produce a large
  apparent discrepancy. Mitigation: predeclare batch ladder and MCSE interval.
- **Wrong target:** same-draw squares are mistaken for squared expected
  residuals. Mitigation: report same-draw control separately and fail the target
  label check.
- **Environment mismatch:** TensorFlow import or precision changes the result.
  Mitigation: record CPU-only environment, precision, versions, and commit.

## Artifact

Write one JSON result and one concise Markdown result under the standalone
corpus `10_orchestration/` directory, including command, environment, seed,
sample sizes, hashes, decision table, inference-status table, and next action.

## Stop Rule

If the local residual surface cannot be instantiated without opening material
training, GPU, final-data, HMC, or model-promotion boundaries, stop and record a
blocked diagnostic rather than substituting a proxy implementation.
