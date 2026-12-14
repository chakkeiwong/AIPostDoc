# Maliar Fixed-Parameter Baseline Experiment Contract

Date: 2026-07-29

Status: `ISOLATED_ENGINEERING_CALIBRATION_COMPLETE_PENDING_INTEGRATION_AND_SCIENTIFIC_GATES`

This is the first material-training contract for the standalone Maliar
research lane. It is separate from industry DSGE and does not change any
`dsge_hmc` defaults or files. No training command is authorized by this plan
alone. The target labels and graph policy were repaired and exercised in an
isolated commit-pinned snapshot, but the shared repository remains unchanged;
integration still requires a writable dedicated `dsge_hmc` branch/worktree and
review.

## Research Question

At one fixed Small NK parameter vector, can the plain state-only
Maliar-style residual learner reduce its declared nonlinear neural-AiO target
on fresh draws while preserving independently checked local policy/reference
diagnostics? This is a baseline characterization question, not yet an
improvement or HMC-promotion question.

## Baseline And Comparator Ladder

1. Independent canonical/Dynare local reference, used only for declared local
   coefficients and canonical residual checks.
2. Plain `dsge_hmc.solvers.neural.NeuralNKSolver`, fixed structural theta,
   `nonlinear_is=True`, no parameter conditioning, pretraining, Sobolev terms,
   learned equation weights, MOO, or perturbation correction.
3. Sampling-design control: the same fixed solver API with a reviewed
   fixed-state versus redrawn-state implementation in a standalone harness.
   This is an ablation, not a default change.

The source companion used a 32x32x32 ReLU network, redrawn current states,
fresh independent shocks, Adam, and 50,000 iterations. The local fixed solver
uses tanh, a fixed LHS state grid, fresh LHS Gaussian shocks, gradient clipping,
and a different epoch/batch API. These are adaptations and hypotheses, not
paper-proven defaults.

## Target Separation

The experiment reports two mathematical targets separately:

- `neural_aio_target`: the residual actually computed by
  `NeuralNKSolver.train`, including its nonlinear exponential IS expression;
- `canonical_small_nk_target`: the independently composed canonical/Dynare
  residual.

The current implementation audit records a discrepancy between these targets:
the neural expression adds an explicit innovation term after evaluating the
future policy at the shock-updated state, while the canonical residual does
not. MathDevMCP's bounded derivation audit refutes equality of the future
exponents by a finite-domain counterexample. The local affine derivation
nevertheless shows that the neural expression can be a coherent distinct
nonlinear-Euler/Jensen target. The target branch decision is now recorded as
`canonical_small_nk_target` for the recommended baseline and
`neural_aio_target` for the preserved alternative. No result from the latter
may be called canonical SmallNK accuracy.

## Evidence Contract

| Item | Frozen contract |
| --- | --- |
| Primary engineering criterion | Fresh nested-MC estimate of `neural_aio_target` is finite and improves relative to the initialized network under the same held-out draws |
| Secondary local diagnostics | Policy values and finite-difference state Jacobians at declared local points; comparison to Dynare only as descriptive/local evidence |
| Hard vetoes | Nonfinite loss/weights/held-out residuals; checkpoint reload mismatch; missing independent streams; target labels mixed; graph-policy violation; unrecorded seed/budget/environment |
| Explanatory diagnostics | Training loss, per-equation residual products, same-draw second moments, state-design coverage, runtime, gradient norms |
| Statistical status | Three seeds are required for any cross-seed descriptive summary; no ranking claim from one seed or short training |
| Promotion target | None in this phase. Downstream likelihood/posterior recovery remains the later primary scientific criterion |
| Non-claims | No global solver correctness, canonical-equation accuracy, convergence theorem, derivative/HMC validity, method superiority, or default readiness |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Promotion status |
| --- | --- | --- | --- | --- | --- |
| Fixed theta `[.99,.3,1,1.5,.125,.9,.5,.05,.05]` | `SmallNKEstimable.default_estimated_params(False)` | Reproducible canonical calibration | Results may be local to one calibration | Repeat later at a second admissible theta | Baseline |
| `nonlinear_is=True` | Plain solver default and active neural residual | Characterizes the named `neural_aio_target` alternative | It is not the canonical residual | Per-equation nested-MC and independent canonical residual comparison | Alternative-target baseline |
| tanh `(32,32)` | Existing fixed solver path and tiny test scale | Smooth local finite differences; bounded CPU calibration | Architecture can underfit or differ from source ReLU | Capacity rung and held-out residuals | Convenience baseline hypothesis |
| Adam `1e-3` constant | Existing fixed solver constructor | Closest unmodified local path | Undertraining or schedule sensitivity | 200-epoch calibration and loss trajectory | Baseline hypothesis |
| Fixed LHS state grid | Existing local implementation | Deterministic comparison and cheap replay | State overfitting; differs from source redraw | Fixed-vs-redrawn state ablation | Local adaptation hypothesis |
| Fresh independent LHS shock batches | Existing helper and AiO contract | Preserves cross-draw independence at batch construction | Within-batch dependence changes finite-sample variance | Independent stream audit and estimator-equivalence result | Baseline |

## Pre-Mortem And Stop Rules

- Misleading pass: the neural residual is internally low but differs from the
  canonical equation. Stop canonical-accuracy language and keep both targets.
- False failure: the 200-epoch run is under-budgeted. Continue only to the
  predeclared 1,000-epoch calibration if all hard vetoes remain clear.
- Overfitting: fixed LHS states look good while fresh states deteriorate. Stop
  the fixed-grid arm and run the redrawn-state control before interpreting it.
- Graph-policy failure: the legacy XLA step lacks an explicit input signature.
  Do not promote training evidence until this is repaired in a dedicated
  `dsge_hmc` worktree or explicitly waived by the project owner.
- pfor contamination: do not call `extract_coefficients()` in the training
  run; it uses `GradientTape.jacobian`. Use finite differences on `evaluate()`
  for the bounded diagnostic unless prior pfor approval is recorded.

## Planned Rungs

1. Read-only import/constructor and target-separation check.
2. 200-epoch CPU smoke, one seed, engineering-only artifact.
3. 1,000-epoch CPU calibration, three seeds, only if the smoke is finite and
   the residual-target labels remain separated.
4. Fresh held-out nested-MC and local finite-difference diagnostics.
5. Review the result and decide whether any improvement family is justified.

## Mandatory Unlock Gates

1. `target_reconciliation_gate`: passed for branch separation; the neural
   expression is wrong relative to the canonical target and retained only as a
   named alternative.
2. `graph_policy_gate`: passed in the isolated snapshot with an explicit stable
   `input_signature`; repository integration remains pending.
3. `pfor_policy_gate`: passed for the isolated diagnostic because coefficient
   extraction uses finite differences; repository integration remains pending.
4. `source_closure_gate`: durable ResearchAssistant campaigns now record
   provider-unavailable blockers for the closest neural comparator and
   downstream differentiable-estimation facets. Technical inspection remains
   pending; no literature-supported family selection is allowed.

The plan deliberately stops before HMC/filter execution. Those require a
same-target differentiable likelihood adapter and a separate downstream
evidence contract.

## Calibration Evidence

The isolated smoke and calibration artifacts are:

- `10_orchestration/wp4_smoke_result.md`;
- `10_orchestration/fixed_baseline_smoke_canonical_result.json`;
- `10_orchestration/fixed_baseline_smoke_neural_aio_result.json`;
- `10_orchestration/wp4_calibration_result.md`;
- `10_orchestration/fixed_baseline_calibration_canonical.json`; and
- `10_orchestration/fixed_baseline_calibration_neural_aio.json`.

They pass engineering screens only. The primary scientific promotion target
remains independent synthetic likelihood/posterior recovery, not training loss.

## Required Artifact

One JSON and one Markdown result under the standalone corpus
`10_orchestration/`, containing the exact command, git commit/worktree state,
environment, seeds, theta hash, architecture, target labels, checkpoints,
held-out samples, veto statuses, and an inference-status table.
