# Canonical Foundation Choice

Date: 2026-07-30
Status: `PRIMARY_METHOD_AND_BENCHMARK_ROLES_SELECTED_NO_RUN`

## Scientific Choice

Maliar, Maliar, and Winant (2021) is the primary methodological foundation.
Its consumption-saving example is the primary source-faithful reproduction
benchmark because the paper and companion notebook jointly expose the economic
problem, Euler residual, AiO construction, occasionally binding constraint,
state design, and accuracy procedure.

DEQN's analytical example is the first direct neural-solver accuracy control.
It has an author-coded analytical saving rule and therefore can distinguish
policy error from a low training residual on at least one external model.

Local SmallNK is the secondary downstream relevance benchmark. It is retained
because the ultimate research question concerns a parameter-conditioned DSGE
solver used in likelihood and HMC calculations. It is not the primary
source-faithful benchmark and is not an exact Galí/Dynare reproduction.

## What Each Stage Must Establish

| Stage | Target | Minimum evidence before proceeding | What failure means |
| --- | --- | --- | --- |
| A | Maliar consumption-saving | Published residuals and constraints match the implementation; independent shock streams are used; fresh residual/quadrature checks are finite; notebook shock-order defect is not copied | The implementation is wrong relative to the published method or not yet reproducible |
| B | DEQN analytical | Author analytical rule and neural predictions are compared under a pinned code version; model/residual differences are explicit | Cross-method transfer is unsupported; it does not reject the Maliar method |
| C | local SmallNK | Stable dedicated branch; canonical and `neural_aio` targets remain separate; independent local residual and perturbation references are pinned; local-versus-Galí reduction is explicit | Downstream relevance or local implementation fails; it does not erase Stage A source fidelity |

## Vetoes

- Do not call a SmallNK result a reproduction of the Maliar paper.
- Do not call local SmallNK an exact implementation of Galí (2015) or official
  Dynare `gali_2015.mod`.
- Do not copy the notebook's permanent/transitory shock argument order without
  resolving it against the published equations.
- Do not select an extension from training loss, runtime, or one residual tail.
- Do not begin likelihood or HMC evaluation before solver-level reference and
  derivative checks pass.

## Next Justified Action

Prepare, in a dedicated future numerical worktree, the Stage A executable
specification and independent residual evaluator. That action requires a new
execution plan and authority because it creates and runs model code. The
current document does not authorize it.
