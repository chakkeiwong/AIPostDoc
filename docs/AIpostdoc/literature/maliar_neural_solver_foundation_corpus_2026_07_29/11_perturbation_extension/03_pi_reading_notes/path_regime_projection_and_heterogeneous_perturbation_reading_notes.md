# Paths, Regimes, Taylor Projection, And Heterogeneity: PI Reading Notes

## Ajevskis: Perturbation Around A Deterministic Path

The zeroth-order object is a deterministic perfect-foresight transition from
the actual initial state, not the steady state.  The stochastic solution is
expanded in shock scale along that path:

\[
y_t=y_t^{(0)}+\sigma y_t^{(1)}+\sigma^2 y_t^{(2)}+\cdots,
\qquad
x_t=x_t^{(0)}+\sigma x_t^{(1)}+\sigma^2 x_t^{(2)}+\cdots.
\]

At every order the unknown coefficients solve time-varying linear rational-
expectations systems; lower orders supply the forcing at higher orders.  A
terminal condition or sufficiently long horizon closes the deterministic path
and the backward solution.

This construction can be accurate far from the steady state when the
deterministic transition is valid there.  It remains local in shock scale, in
deviations around that path, in terminal-condition accuracy, and in the
smoothness/determinacy of each time-varying system.  The paper's warning about
pruning is important: a stable pruned impulse response can conceal a wrong sign
caused by local Taylor error; pruning does not repair the derivative.

## Levintal: Taylor Projection

Standard collocation zeros a residual at many points.  Taylor projection
instead chooses a polynomial whose residual and state derivatives through
order `k` vanish at one point `x0`:

\[
R(x_0;\Theta)=0,\quad D_xR(x_0;\Theta)=0,\ldots,
\quad D_x^kR(x_0;\Theta)=0.
\]

This resembles perturbation but need not expand at the deterministic steady
state or at zero volatility.  All polynomial coefficients are solved together
by a sparse Newton or least-squares system.  The paper interprets the method as
projection onto the Dirac delta and its derivatives and proves convergence to
the local Taylor series under regularity and derivative-decay assumptions.

The decisive methodological advance is recomputability: a local solution can
be constructed at any admissible state.  Multiple centers can therefore cover
a wider state domain.  The paper is explicit that any one center is local and
that global accuracy requires a collection of local solutions plus coverage
and validation.  It is not applicable to nonsmooth occasionally binding
constraints in its stated form.

The author-hosted companion archive contains MATLAB/MEX examples for RBC,
Epstein-Zin, Markov shocks, and rare disasters.  It was inspected as a code
witness but not executed.

## Guerrieri And Iacoviello: OccBin

OccBin linearizes each regime separately, guesses the future sequence of
binding/slack regimes, solves the concatenated perfect-foresight path backward,
and updates the regime guess until the inequalities agree with the path.  It is
not naive splicing of two static decision rules: expectations depend on the
anticipated duration of the binding regime.

The RBC investment-bound and New Keynesian ZLB examples compare the piecewise-
linear solution with fully nonlinear references.  The method captures the
constraint and often matches moments and impulse responses well, but omits
within-regime precautionary nonlinearities and can misstate lift-off timing or
binding frequency.  Its domain is regime coverage, not smooth global accuracy.

For a perturbation atlas, a regime label can select a chart only after
inequality and expected-duration consistency checks.  Smoothly averaging
binding and slack policies can violate complementarity.

## Bhandari, Bourany, Evans, And Golosov

The paper reformulates perturbation using directional derivatives.  For
heterogeneous-agent economies, the state includes an invariant distribution
and its law of motion.  Generalized/distributional derivatives handle kinks in
individual policies and mass points in the distribution.  First- and
second-order aggregate responses are obtained from structured linear systems,
with higher-order extensions following the same logic.

This approach differentiates the theoretical distributional law before
discretization, avoiding some nonlinear terms lost by transition-matrix
discretizations.  It covers transition dynamics, stochastic volatility, and
portfolio problems and compares perturbation approximations with nonlinear
calculations in a calibrated heterogeneous-agent model.

The authors state the boundary directly: the method is local when aggregate
shocks are small and the economy is near its invariant distribution.  Rich
idiosyncratic heterogeneity does not make the aggregate solution global.  The
lesson for neural training is nevertheless important: a local teacher can
supply economically structured directional derivatives in a high-dimensional
distributional state without enumerating a full tensor grid.

## Access-Limited Neighboring Work

Reiter (2009) combines a projection solution of the no-aggregate-risk
heterogeneous-agent stationary equilibrium with perturbation in aggregate risk.
Bayer and Luetticke (2020) combine sparse functional representations with SGU
perturbation for many idiosyncratic states.  Foerster et al. (2016) derive
Markov-switching perturbation.  These identities and scopes are supported by
exact metadata/abstracts, but their full texts could not be durably retrieved
in this pass; no uninspected theorem or quantitative ranking is used.

## Combined Lesson

Paths, residual jets, regimes, and distributional directions provide four ways
to move beyond one steady-state chart.  They are complementary but not
interchangeable.  A future neural design needs a reason-coded admission rule
for each chart, not one distance threshold pretending to cover all four.

