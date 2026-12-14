# AiO Assumption Contract

The local MathDevMCP `assumptions-for` route returned `unknown` for the raw
ASCII target because it did not infer probability semantics. That is an
appropriate abstention, not evidence that assumptions are unnecessary.

For the source identity used by the Maliar method, the scoped route assumptions
are:

1. `epsilon_1` and `epsilon_2` have the same conditional distribution given the
   current state/input.
2. `epsilon_1` and `epsilon_2` are conditionally independent given that
   current state/input.
3. The residual integrand is measurable under the relevant conditional law.
4. The residual has a finite first moment sufficient for the expectations to be
   defined, and the product expectation is integrable under the chosen route.
5. The same economic state and network parameters are held fixed in the two
   residual evaluations.
6. The residual expression being squared is linear in the conditional
   expectation before applying the two-draw identity. Nonlinear transformations
   outside that structure require a separate derivation.

Under these assumptions,

\[
  \left(\mathbb E[f(\epsilon)\mid s]\right)^2
  =\mathbb E[f(\epsilon_1)f(\epsilon_2)\mid s].
\]

The contract does not establish that every local objective term satisfies this
form. In particular, FB, clipping, classification, nonlinear weighting, and
derivative penalties must be audited separately.

