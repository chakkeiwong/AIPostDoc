# Annotated Source Equations

## Euler/AiO block

The published Euler residual is an expected residual condition, not the
expectation of a squared pointwise residual. In the paper's notation (9)--(12),
the object is:

\[
  \mathbb E_{m,s}\left[
    \sum_j v_j
    \left(\mathbb E_\epsilon[f_j(m,s,\varphi, m',s',\varphi') ]\right)^2
  \right].
\]

The AiO rewrite uses two independent draws:

\[
  \mathbb E_{m,s,\epsilon_1,\epsilon_2}
  \left[\sum_j v_j f_j(\epsilon_1)f_j(\epsilon_2)\right].
\]

**Annotation.** The independence is between the two shock draws conditional on
the same current state. Reusing the same shock draw estimates a different
quantity, generally the expected pointwise square. Antithetic draws are not
automatically independent, so a variance-reduced alternative must be derived
separately.

## Constraint block

The canonical occasionally-binding example writes Kuhn--Tucker conditions as a
smooth Fischer--Burmeister equality. The source's Section 4 equations (24)--
(25) make the complementarity equivalence explicit. The archived notebook uses
the same device and normalizes the residuals through the consumption share and
multiplier.

**Annotation.** FB smoothness makes automatic differentiation available away
from its own numerical singularity/regularization choices; it does not turn a
local residual minimum into a proof of global policy optimality.

## Stochastic-gradient block

Algorithm 1 and equation (19) differentiate a minibatch empirical expectation
and update network coefficients. The convergence discussion is conditional and
does not provide a universal guarantee for nonconvex neural training.

**Annotation.** A downstream HMC solver introduces new derivative targets: the
quality of derivatives of the solved coefficient map with respect to structural
parameters is not established by the paper's residual objective alone.

## Sampling block

The paper's simulated-state logic targets the ergodic set. The local solver
also samples a parameter distribution derived from `theta_samples`, inflates
the domain, and optionally whitens it into `psi` coordinates.

**Annotation.** Posterior-derived parameter sampling may be useful as a warm
start but is not automatically valid for a non-circular synthetic evaluation.
The experiment must distinguish a warm-start hypothesis from a promoted target
sampling policy.

