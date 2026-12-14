# Alenlov, Doucet, Lindsten (2019): Pseudo-Marginal HMC

Date: 2026-07-30

## Source And Access

Source: arXiv `1607.02516v2`, *Pseudo-Marginal Hamiltonian Monte Carlo*, by
Johan Alenlov, Arnaud Doucet, and Fredrik Lindsten. Local PDF:
`02_citation_closure/source_attempts/queued_20260730/lindsten_doucet_pmhmc_arxiv.pdf`.
PDF SHA-256:
`9dc2e0b9b98c6b9a21349fd4b242fb366a45d0cde75a8ed7aaa1b9e4b455f666`.
The local text extract SHA-256 is
`f51363dc8848dbcc2b70e7d5d97bfa4d3eb744f9fce6e0c3dde5e4c97ce6b075f`.

The paper is inspected through its target construction, assumptions,
Hamiltonian dynamics, Algorithm 1, convergence propositions, and discussion.
It is an inference-source note, not authorization to modify `dsge_hmc`.

## Target-Preserving Construction

The paper starts from an intractable marginal likelihood and introduces an
auxiliary variable `U`. Assumption 1 requires a nonnegative estimator
`p_hat(y | theta, u)` whose expectation under `m(u)` equals the exact
likelihood `p(y | theta)`. This creates an extended target whose marginal in
`theta` is the desired posterior.

Assumption 2 additionally requires normally parameterized auxiliary variables
and pointwise continuous derivatives of the log simulated likelihood in both
`theta` and `u`. The extended Hamiltonian (11) contains the log simulated
likelihood and the Gaussian kinetic terms for both parameter and auxiliary
momenta. Algorithm 1 integrates this extended system and accepts using the
extended Hamiltonian difference.

The paper's latent-variable construction uses importance-sampling likelihood
estimates (14) and differentiates their log with respect to parameters and
auxiliary random variables (15)-(16). Under the stated assumptions, the
extended chain has the exact marginal posterior for any estimator precision
`N`; as `N` increases, trajectories and acceptance converge to ideal marginal
HMC. Proposition 3 is a convergence statement under additional regularity,
not a blanket guarantee for arbitrary particle filters or neural surrogates.

## Important Limitation For Particle Filters

The paper explicitly notes that standard particle-filter likelihood estimates
are generally discontinuous as functions of the auxiliary variables. Therefore
the differentiability assumption required by the presented PM-HMC construction
is not automatically satisfied by ordinary resampling-based particle filters.
Differentiable resampling methods such as the Corenflos et al. (2021) DET route
change this issue by defining a differentiable, but biased, filtering object.
That creates a new target and requires separate analysis.

## Relation To Kase And Maliar

Kase et al. (2022) train a deterministic neural network mapping parameters to
particle-filter likelihood values. Unless that network is itself an unbiased,
nonnegative estimator represented with auxiliary randomness, inserting it into
ordinary HMC targets the network-defined approximate posterior. It does not
meet Assumption 1 merely because its held-out prediction error is small.

Maliar et al. (2021) provide a neural policy/residual solver, not a
pseudo-marginal likelihood estimator. A Maliar-style solver can be a component
inside a state-space likelihood estimator, but target preservation must then be
proved for the complete likelihood/filter construction, including solver error,
resampling, random seeds, and parameter derivatives.

## Evidence Contract For Any Local Bridge

| Gate | Required evidence |
| --- | --- |
| Solver target | held-out equilibrium residuals and canonical target agreement |
| Likelihood target | exact or source-defined likelihood estimator, with nonnegative unbiasedness if exact pseudo-marginal inference is claimed |
| Gradient target | finite-difference/Jacobian agreement for the same scalar objective, including auxiliary-variable derivatives |
| Filter target | matched resampling, initialization, state, and randomization semantics |
| HMC target | extended-Hamiltonian acceptance, divergences, energy diagnostics, and posterior/reference recovery |

Validation loss of a deterministic likelihood network, finite gradients, or
fast evaluations are explanatory diagnostics only. They cannot promote an
approximate posterior to exact HMC evidence.

## Verdict

PM-HMC is the correct source-grounded inference boundary for this project. It
supports a target-preserving route only when a nonnegative unbiased likelihood
estimator and differentiable auxiliary parameterization are available. The
Corenflos differentiable particle-filter source is relevant but explicitly
biased at finite entropy/particle settings; Kase's likelihood network is a
deterministic approximation. Both can motivate experiments, but neither by
itself certifies exact HMC targeting.
