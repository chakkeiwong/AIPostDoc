# PI Technical Reading Note: Maliar, Maliar, Winant (2021)

Source: `maliar2021deep_primary_pdf`, DOI `10.1016/j.jmoneco.2021.07.004`.
Local source hash: `6ea6f95d3aa00d1a5dc4ffed26c5aa93e2dc1f7f037264f828830eb6f174a081`.
Crossref identity record: `00_seed_papers/maliar2021_crossref.json`.

## Role In This Program

This paper is the primary canonical foundation for the standalone research
question. The proposed study is not a rebranding of its algorithm. It asks what
changes are needed when a residual-learning solver becomes a parameter-
conditioned differentiable component of filtering and HMC estimation.

## Model And Assumptions

The paper formulates a class of stationary Markov dynamic optimization problems
with exogenous state (m_t), endogenous state (s_t), choice (x_t), transition
maps, feasibility constraints, reward, and discount factor. The target objects
are lifetime reward, Bellman, and Euler representations of the same dynamic
problem. The method assumes a well-defined transition law and conditional
expectations, a stationary decision-function representation, and an objective
whose residuals can be estimated from simulated state/shock draws.

The implementation uses transformed outputs for constraints and a smooth
Fischer--Burmeister representation for Kuhn--Tucker conditions in the
occasionally binding consumption-saving example. These transformations change
the numerical representation, not the underlying economic target, only when
their equivalence conditions hold.

## Algorithmic Contribution

The paper turns the dynamic model into an expectation objective, samples state
points and future shocks, evaluates a neural approximation, computes a
stochastic-gradient estimate, and updates the network with ADAM. In large
problems, simulated points are intended to concentrate effort on the ergodic
set. The AiO construction combines the state and shock integrations and uses
independent draws for the two terms of squared expected residuals.

The important distinction is between the mathematical expected objective and a
finite-batch product estimator. The estimator can be unbiased for the stated
quantity under the relevant independence and integrability conditions, but one
finite update has sampling noise and does not certify solution accuracy.

## Main Evidence In The Paper

The paper reports a one-agent consumption-saving model with a borrowing
constraint and a Krusell--Smith heterogeneous-agent model. It compares
lifetime-reward, Euler, and Bellman objectives; varies network width and other
training choices; reports indirect Euler/Bellman residual tests; and reports
large-state scalability. The Krusell--Smith example also tests full distribution
inputs versus reduced moments and argues that neural hidden layers can perform
model reduction.

These are important feasibility demonstrations. They are not evidence that a
particular architecture or optimizer is universally best, nor that the
solution is exact outside the tested region.

## What The Paper Claims And Does Not Claim

The paper's central claim is a unified, scalable deep-learning framework for
casting several dynamic-economic solution objects into stochastic regression
objectives. It explicitly presents convergence of neural training as not
guaranteed and identifies Monte Carlo integration, optimizer choice,
approximation-family choice, and online-learning alternatives as open issues.

For this project, the paper supports the baseline solver formulation. It does
not by itself support claims about parameter-conditioned posterior maps,
state/parameter derivative quality, likelihood fidelity, or HMC behavior.

## Code Evidence

The cited QuantEcon Notes URL is retired. The replacement public gallery contains
`pablo_winant-dl_notebook.ipynb`, whose source text identifies it as an official
companion-style TensorFlow notebook implementing Euler residual minimization,
Fischer--Burmeister constraints, stochastic optimization, and the AiO operator.
The notebook was retrieved and hashed but not executed. The paper also points to
the public `EconForge/dolo.py` model API; only repository metadata has been
checked so far.

## Mapping To The Local Target

The current `dsge_hmc` target appears to inherit the residual/AiO idea but adds
parameter conditioning, perturbation warm starts, structural output masks,
Sobolev and perturbation-gradient penalties, residual balancing, and
multi-objective training. Those additions must be audited equation-by-equation;
their presence in code is not evidence that they improve the published target.

## Open Questions For WP2/WP3

1. Does the local AiO kernel compute the same expectation/product target as the
   paper, including independence between draws?
2. Which residuals are economically primary, and which are local coefficient or
   downstream diagnostics?
3. Does posterior-conditioned parameter sampling introduce circularity or
   leakage relative to a synthetic-data evaluation?
4. Are the learned state and parameter derivatives validated independently of
   the training autodiff graph?
5. Which changes improve downstream likelihood/posterior recovery rather than
   only residual or runtime metrics?

## Evidence Boundary

This note is a source-grounded reading note, not a proof of the paper, a
replication, a solver certification, or a literature-completeness claim.
