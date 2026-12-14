# Stability, Transformations, And Alternative Centers: PI Reading Notes

## Den Haan And De Wind (2012)

The paper separates two failures of regular higher-order perturbation: a
polynomial can acquire an economically wrong shape, and recursive paths can
become unstable.  A locally increasing and convex quadratic around a stable
fixed point can still cross the 45-degree line again and generate an unstable
region.  This is a basis-function problem, not evidence that the local
derivatives were computed incorrectly.

The proposed alternatives modify the nonlinear approximation so that its
dynamics remain stable and its shape is more controlled.  The paper compares
these alternatives and pruning against highly accurate solutions in models
chosen precisely because regular perturbation is problematic.  The important
negative result is as valuable as the repair: stable and pruned approximations
often recover qualitative nonlinear behavior but can remain quantitatively
wrong in severe peaks and troughs.

For neural training, stability is therefore an admissibility screen, not a
promotion criterion.  A stable teacher can still provide wrong tail labels.

## Blasques And Nientker: Transformed Perturbation

The method keeps the ordinary perturbation coefficients but replaces higher-
order power monomials by monomials multiplied by a decaying factor

\[
\Phi_\tau(x)=\exp(-\tau\|\widetilde x\|^2).
\]

Near the steady state the transformed and ordinary bases agree to the retained
local order.  Away from it, the nonlinear terms decay and the transition
reverts toward its linear component, preventing polynomial tails from
dominating.  The decay parameter is either selected by an accuracy criterion
on a relevant set or assigned by a plug-in stability rule.

The theory establishes nonexplosive and, under additional assumptions,
stationary/ergodic behavior; convergence on compact analytic domains as order
increases with the transformation relaxed; and local error order matching the
regular perturbation construction.  The applications compare path, Euler, and
moment errors with regular and pruned perturbation in two examples.

The transformed basis is a serious candidate for safer extrapolation, but the
claim “global” in its tail-error propositions is conditional on the assumed
well-behaved true policy and on the chosen transformation.  At finite order it
is not an independently certified global solution.  For a neural atlas it is
best treated as one possible chart extrapolator whose residuals must be checked.

## Coeurdacier, Rey, And Winant: Risky Steady State

The risky steady state is the point where agents choose constant controls while
internalizing future risk.  It need not coincide with the deterministic steady
state because precautionary and portfolio terms shift decisions.  Expanding
there can reduce the constant displacement between a deterministic-center
Taylor approximation and the part of state space visited under uncertainty.

This changes the center, not the local nature of the approximation.  It is
particularly attractive when risk premia or portfolio shares make the
deterministic center a poor anchor.  It does not equal the ergodic mean in
general, does not cover multiple regimes, and can itself be difficult or
nonunique to compute.

## Andreasen And Kronborg (2022): Extended Perturbation

The method decomposes the exact policy into a certainty-equivalent component
and a stochastic correction. It evaluates the former by a nonlinear
extended-path calculation at the current state and approximates only the latter
by ordinary perturbation. At second order the stochastic state correction is
constant, so stability follows when the certainty-equivalent dynamics are
stable. At third and higher orders the local stochastic correction can again
destabilize the system; the paper proposes a grid-based stability test and,
when needed, distance damping of that correction.

In the Calvo New Keynesian application, the nonlinear certainty-equivalent
solution preserves an upper inflation bound missed by a finite Taylor policy.
For the policy-rate lower bound, the authors first specify a smooth nonlinear
modification of the Taylor rule and solve that modified smooth model. The
method therefore should not be summarized as a generic bounded-variable
transformation or merely “higher order.” Its key move is an extended-path
certainty-equivalent policy plus a local uncertainty correction, with any
model modification stated separately.

The valid source is the 531,857-byte, 32-page journal PDF with SHA-256
`1b1e6b0014fb3ab05541697a27993ea7da4ff509d8b106c2173b15b4ad426628`.
A second local path bearing the same title contained a 5,501-byte HTML error
page and is explicitly rejected.

## Combined Lesson

Moving the center, damping the basis, and transforming a bounded variable are
different repairs.  None should be conflated with adding Taylor order.  Each
creates a different teacher hypothesis with a different admissibility test:
risk-center existence, transformation/tail calibration, or bound and path
consistency.
