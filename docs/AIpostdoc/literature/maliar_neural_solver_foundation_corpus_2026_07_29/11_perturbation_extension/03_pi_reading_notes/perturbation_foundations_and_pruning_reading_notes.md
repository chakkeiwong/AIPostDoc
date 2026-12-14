# Perturbation Foundations And Pruning: PI Technical Reading Notes

## Schmitt-Grohe And Uribe (2004)

**Question and model.** The paper starts from a general differentiable rational-
expectations system

\[
E_t f(y_{t+1},y_t,x_{t+1},x_t)=0,
\]

with predetermined states `x`, controls `y`, and innovations multiplied by a
scalar shock-scale parameter.  The sought policy and transition functions are
`y=g(x,sigma)` and `x'=h(x,sigma)+eta epsilon'`.  The expansion point is the
nonstochastic steady state `(xbar, sigma=0)`.

**First order.** Differentiating the equilibrium residual with respect to the
state gives the familiar linear rational-expectations system for `g_x` and
`h_x`.  Differentiation with respect to shock scale gives homogeneous equations,
so `g_sigma=h_sigma=0` under uniqueness.  This is the precise source of first-
order certainty equivalence: shock variance does not shift the policy constant
or unconditional mean at this order.

**Second order.** Differentiating twice gives linear systems for the curvature
tensors `g_xx`, `h_xx` and volatility corrections `g_ss`, `h_ss` once the first-
order solution is known.  The cross derivatives `g_xsigma` and `h_xsigma` are
zero.  The stochastic and deterministic second-order policies therefore share
their linear and quadratic state coefficients; uncertainty enters through the
constant volatility correction.  The factor `1/2` in a second-order Taylor
evaluation is part of the target, not a software convention.

**Higher order and evidence.** Section 3.3 states the recursive pattern: after
lower orders are known, order `n` is obtained from a linear system whose forcing
uses lower-order coefficients and derivatives of `f` through order `n`.  The
applications check analytic or previously computed examples and show why
second-order policy functions are required for consistent second-order welfare.

**What follows for this survey.** Raising order adds local derivatives and can
represent risk, skewness, and nonlinear response terms omitted at lower order.
It does not enlarge the Taylor convergence region by theorem, preserve
constraints, or guarantee stable recursive simulation.  “Order” and “global
coverage” must remain separate axes.

## Kim, Kim, Schaumburg, And Sims (2008)

**Problem.** Directly feeding a quadratic approximation back into itself creates
terms of orders higher than the second-order derivation retained.  Those terms
can dominate a long simulated path and make an otherwise locally valid
approximation explode.

**Construction.** The paper decomposes the simulated state into perturbation-
order components.  The first-order component follows the linear law.  The
second-order component receives the second-order constant and curvature forcing
evaluated on first-order states, but does not feed the full second-order state
back through the quadratic term.  The same accounting produces controls.

**What pruning changes.** Pruning changes the recursive simulation of a
truncated Taylor policy.  It removes products that are formally above retained
order.  It does not recompute local derivatives, make the policy globally
accurate, restore a kink, or ensure that large-state controls satisfy the
original equilibrium.

**Evidence and use.** The paper studies second-order accurate simulation and the
calculation of moments and welfare.  Its central lesson is consistency of
perturbation-order bookkeeping over time.  Stable-looking paths are therefore
evidence about simulation behavior, not by themselves about equilibrium error.

## Andreasen, Fernandez-Villaverde, And Rubio-Ramirez (2018)

**Extension.** The paper generalizes the order-component construction to an
arbitrary perturbation order and writes the resulting augmented pruned
state-space system explicitly.  It proves stability properties up to third
order under stated conditions and derives closed-form first and second moments
and impulse responses, with conditions for some higher moments.

**Econometric significance.** A well-defined stationary pruned state-space
permits moment-based estimation and simulation where the naively recursively
evaluated polynomial may have no finite unconditional moments.  This solves a
real downstream problem, not merely a plotting problem.

**Boundary.** The authors also discuss that pruning enlarges the state
representation and can sacrifice approximation features.  Their theorems are
about the pruned system's statistical properties under assumptions.  They do
not say that its policy is uniformly close to the true global solution.

## Implication For Neural Training

A neural learner may safely use local levels, gradients, and curvature from a
perturbation chart only after separating three questions:

1. Were the local coefficients solved correctly and are the derivative systems
   well conditioned?
2. Is the teacher evaluated with the intended pruned or unpruned semantics?
3. Are fresh equilibrium residuals small where the teacher is used?

Teacher fit answers none of these questions by itself.  Pruning is already
present in the local `dsge_hmc` downstream stack and is not a new improvement.

