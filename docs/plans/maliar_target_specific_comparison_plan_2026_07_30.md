# Maliar Target-Specific Comparison Plan

Date: 2026-07-30
Status: `FOUNDATION_ROLES_SELECTED_EXECUTION_NOT_AUTHORIZED`
Scope: standalone Maliar/AI Junior PI research lane; separate from industry DSGE.

## Research Intent

### Main question

Which source-grounded change to the Maliar--Maliar--Winant (2021) residual
method improves economic policy accuracy and, after that is established,
improves a parameter-conditioned DSGE solver used in likelihood-based
inference?

### Mechanisms under consideration

- DEQN-style simulation-refreshed state coverage;
- explicit and economically equivalent constraint residuals;
- parameter conditioning with independently frozen parameter domains; and
- expectation variance reduction that preserves the independent-draw AiO
  identity.

### Expected failure modes

- a source reproduction silently copies the companion notebook's swapped
  permanent/transitory innovation arguments;
- a mechanism lowers training loss without improving an independent policy or
  residual reference;
- an external-model result is attributed to the mechanism despite simultaneous
  architecture or state-distribution changes;
- local SmallNK is mislabeled as an exact Galí/Dynare model;
- a deterministic likelihood network is called an exact likelihood inside HMC.

### Decision roles

| Role | Condition |
| --- | --- |
| Promotion criterion | Paired held-out policy/reference and high-precision residual agreement on the current stage, with predeclared multi-seed uncertainty when training is stochastic |
| Promotion veto | Target mismatch, source/code mismatch, nonfinite values, checkpoint mismatch, leakage, or worse independent reference accuracy |
| Continuation veto | Invalid harness, corrupted source/artifact, missing required evaluator, unstable target identity, or under-budgeted target-specific training protocol |
| Repair trigger | Candidate fails a promotion criterion while the target, harness, and reference remain valid |
| Explanatory diagnostics | Training loss, residual tails, coverage, gradient variance, runtime, and local derivative error |
| What must not be concluded | A residual pass does not establish global solution correctness, posterior validity, exact likelihood targeting, HMC convergence, or method superiority |

## Foundation And Benchmark Ladder

### Stage A: published-method reproduction

The primary foundation is Maliar, Maliar, and Winant (2021). The first
benchmark is their one-agent consumption-saving example with four exogenous
shocks and an occasionally binding cash-on-hand constraint.

The baseline implementation must follow the published Euler residual,
Fischer--Burmeister constraint representation, independent two-draw AiO
construction, and paper-described fresh accuracy procedure. The captured
notebook is a code witness, but its AiO objective reverses the permanent and
transitory innovation arguments relative to its residual function. A future
adapter must correct and test that call order.

Baseline ladder:

1. Published equations plus independent high-precision residual/quadrature evaluator.
2. Plain fixed-parameter Maliar-style neural learner on the source example.
3. One-at-a-time candidate mechanisms under matched architecture, tuning
   policy, state draws, seeds, and compute budget.

No candidate may proceed because it merely achieves a lower minibatch loss.

### Stage B: direct neural-solver accuracy control

The DEQN analytical example is the first direct external comparator. The
author code contains an analytical saving rule, so the primary outcome is
policy error against that rule plus the model's equilibrium residuals. This
stage is a transfer test: it cannot rank Maliar and DEQN unless the compared
implementations, tuning protocols, and uncertainty analysis make that ranking
fair.

### Stage C: downstream DSGE relevance

Local SmallNK is a secondary benchmark because it connects neural policy
approximation to parameter conditioning, perturbation, filtering, and HMC. It
is a local reduction in the Galí three-equation family, not the same model as
official Dynare `gali_2015.mod`. All results must use the label `local_smallnk`.

The local target branches remain distinct:

1. `canonical_small_nk_target`: the local canonical residual implemented in
   `SmallNKCanonical` and checked by an independent local evaluator;
2. `neural_aio_target`: the existing nonlinear/Jensen residual containing the
   explicit future innovation term.

Agreement with the second target cannot be reported as canonical local
SmallNK accuracy. Neither branch can be reported as an official Galí/Dynare
replication.

## Downstream Inference Boundary

Only candidates that pass Stages A--C may enter a separately reviewed filter
and inference plan. Corenflos et al. provide a differentiable resampling
hypothesis, but their finite-entropy likelihood is biased and the audited code
has unresolved batch, recurrent-state, and gradient gaps. Alenlov--Doucet--
Lindsten require a nonnegative unbiased likelihood estimator and a
differentiable auxiliary-variable construction for exact pseudo-marginal HMC.
A deterministic learned likelihood instead defines an approximate posterior
unless another target-preservation argument is proved.

## Evidence Contract

| Item | Contract |
| --- | --- |
| Scientific question | Does the candidate improve the current stage's economic solution object without changing that object? |
| Comparator | Plain source-faithful learner at Stage A; pinned author analytical rule at Stage B; pinned local canonical and perturbation references at Stage C |
| Primary criterion | Held-out policy/reference and high-precision residual agreement; downstream likelihood/posterior evidence is required only in a later plan |
| Hard vetoes | target or source mismatch, notebook shock-order regression, nonfinite output, invalid AiO independence, data leakage, invalid checkpoint, missing run manifest or evaluator |
| Explanatory only | training/validation loss, residual tails without uncertainty, state coverage, gradient variance, runtime, ESS, and acceptance |
| Statistical rule | Passing a screen establishes viability only; stochastic candidates are not ranked without paired uncertainty evidence |
| Preserved result | Stage-specific run manifest, source and target identifiers, per-seed outputs, held-out report, decision table, and updated source/code alignment |

## Default And Assumption Audit

| Choice | Provenance | Why used | Misleading failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Maliar consumption-saving first | Published paper Sections 2--4 and captured notebook | Separates method fidelity from downstream model transfer | Notebook defect is copied as if canonical | Distinct deterministic `e_p`/`e_q` call-order test | Reviewed primary benchmark |
| DEQN analytical second | Author README/code at immutable commit `6b34fad6...` | Supplies an external analytical policy reference | Architecture and model changes are mistaken for mechanism effects | Plain author-rule parity before candidate training | Reviewed external control |
| local SmallNK third | Local downstream implementation plus target-reconciliation evidence | Tests relevance to parameter-conditioned DSGE inference | Local reduction is called Galí/Dynare or two target branches are mixed | Source-equation map and target ID in every output | Reviewed secondary benchmark with source limitation |
| Paper architecture and Adam settings | Maliar Section 4.2 | Starting reproduction point | Inherited settings fail for a new target and are called defaults | Small budget/capacity screen on development data | Baseline hypothesis only |
| Simulation refresh | DEQN equations (31)--(38), Section 4.2.3 and Algorithm 1 | Candidate coverage mechanism | State distribution follows a poor policy or misses boundaries | Fixed, refreshed, and boundary stress sets | Mechanism hypothesis |
| Parameter conditioning | Kase equations (4), (12)--(15) | Required for later inference use | Interpolation failure or posterior-derived leakage | Frozen parameter box and held-out parameter grid | Stage C hypothesis |
| Residual screening | Kase Appendix B | Possible failure diagnostic | Numerical solver failure changes posterior support | Fresh direct residual evaluation on accepted/rejected points | Diagnostic only |
| Differentiable resampling | Corenflos source/code audit | Possible downstream gradient path | Finite-entropy bias changes the likelihood | Kalman/reference bias and gradient tests | Downstream hypothesis only |

## Pre-Mortem

- The Stage A command succeeds while solving the notebook's swapped-shock
  system. The distinct-value shock-order regression must run before training.
- A candidate looks better because it receives more capacity or a more suitable
  optimizer. Each target requires candidate-specific tuning and matched budget
  controls; inherited settings are warm starts only.
- DEQN transfer appears successful only on simulated ergodic states. Fixed
  analytical states and boundary/off-path states remain part of evaluation.
- SmallNK reports a convincing perturbation comparison under the wrong target
  label. Target identifiers and independent evaluators are mandatory in every
  output.
- A learned likelihood produces attractive short-chain diagnostics while
  targeting a different posterior. Exactness claims require the pseudo-
  marginal conditions, not acceptance or ESS alone.

## Execution Gates

No numerical run is authorized by this document. Before Stage A execution:

1. Create a dedicated writable numerical worktree and record its commit,
   environment, and source hashes; do not use the dirty shared `dsge_hmc`
   checkout.
2. Implement the source example and independent evaluator with explicit stable
   TensorFlow signatures; do not use pfor without separate written approval.
3. Add the permanent/transitory shock-order regression and verify the
   independent AiO stream construction.
4. Freeze development, validation, and held-out state/shock draws before tuning.
5. Write the exact CPU smoke command, seeds, budgets, stop rules, and output
   paths into a run manifest.
6. Run equation/shape/finite checks and a no-training reference evaluation
   before any optimization.
7. Define a target-specific architecture, optimizer, budget ladder, and seed
   policy before a result can support promotion.

Stage B requires its own environment and author-rule parity preflight. Stage C
requires a stable dedicated `dsge_hmc` branch and exact local target labels.
Filtering, likelihood, GPU, HMC, posterior, and default changes remain closed
until their separate evidence plans are reviewed.

## Current Decision

The foundation choice is complete for planning: the Maliar consumption-saving
example tests source fidelity, the DEQN analytical example tests direct neural
policy accuracy, and local SmallNK tests downstream relevance. The executable
foundation is not ready. The next decision is whether to authorize a dedicated
Stage A implementation worktree and target-specific CPU preparation budget.
