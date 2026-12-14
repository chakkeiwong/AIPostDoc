# Table 5 Theoretical Point-Moment Operator Map

Date: 2026-07-15

Status: `ROW_COMPLETE_POINT_MOMENT_MAP_STANDARD_ERRORS_BLOCKED`

## Scope And Source Anchors

This map targets the ten theoretical point moments in Aguiar and Gopinath
(2007), Table 5 panel A, specification 1. It does not claim to recover the
parenthetical model standard errors.

The primary paper states that it:

- normalizes each trending variable by `G_(t-1)` (paper pp. 79-80; tractable
  extract lines 525-555);
- solves the normalized model by log-linearizing its first-order conditions
  and resource constraints around the deterministic steady state (p. 82;
  lines 684-689);
- recovers nonnormalized paths by multiplying by `G_(t-1)` and computes
  theoretical moments from the linearized solution coefficients (p. 82;
  lines 684-689);
- uses the two-sided HP filter with quarterly smoothing parameter 1600 for
  business-cycle levels, while output growth is the first difference of
  unfiltered log output (pp. 73-74 and Table 2 note; lines 242-315 and
  466-469); and
- reports the ten Table 5 point moments and their definitions (pp. 94-95;
  lines 1096-1185).

Pfeifer's pinned third-party model is a code witness for equations,
stationarization, observable timing, and the same ten output rows. It is not
author code and its 100,000-period simulated estimator is not the paper's
theoretical-moment operator.

## Linear Solution Contract

Let `x_t` be a zero-mean stationary vector containing the first-order solution
state needed to recover `log(yhat_t)`, `log(chat_t)`, `log(ihat_t)`,
`nx_t`, and centered growth `gtilde_t = g_t - mu_g`. A future implementation
must obtain and preserve an explicit state-space representation

```text
x_t = A x_(t-1) + B epsilon_t
s_t = C x_t
E[epsilon_t epsilon_t'] = Omega
```

from the first-order normalized model. The exact ordering of `x_t`, the
timing convention, the decision-rule matrices, and the shock covariance must
be emitted as artifacts. No simulation is needed for the point-moment path.

For angular frequency `omega`, the stationary solution spectrum is

```text
S_x(omega) = (I - A exp(-i omega))^(-1) B Omega B'
             (I - A' exp(i omega))^(-1).
```

Equivalent state-space conventions are allowed only if a unit test shows
that they produce the same covariance and lag-one covariance on a stable
synthetic system.

## Nonnormalized Observable Transfer

Define centered cumulative trend through `t-1` as

```text
h_(t-1) = sum_(j <= t-1) gtilde_j.
```

The paper's normalization implies

```text
log(Y_t) - deterministic terms = log(yhat_t) + h_(t-1)
log(C_t) - deterministic terms = log(chat_t) + h_(t-1)
log(I_t) - deterministic terms = log(ihat_t) + h_(t-1).
```

Thus the frequency-domain transfer from `gtilde_t` to `h_(t-1)` is

```text
T_G(omega) = exp(-i omega) / (1 - exp(-i omega)).
```

A future implementation may augment the state with a formal integrated trend
or apply this transfer directly. It must not approximate the trend with a
finite simulated history.

Net exports are the ratio/share `NX_t = (B_t - q_t G_t B_(t+1))/Y_t`, not a
logged level. The pinned code witness implements this identity as `nx` and
then filters that stationary share alongside the nonstationary log levels.

## Two-Sided HP Transfer

For lambda 1600, the infinite-sample two-sided HP cyclical gain is

```text
H(omega) = lambda * (2 - 2 cos(omega))^2
           / (1 + lambda * (2 - 2 cos(omega))^2).
```

Apply `H(omega)` once to each level observable transfer. Cross-spectra are
therefore multiplied by `H(omega)^2`. At `omega = 0`, evaluate the removable
limit of the combined HP-plus-integrated-trend transfer as zero; never divide
by zero numerically. This is a mathematical inference from the paper's
normalization and stated HP treatment and requires independent review before
implementation authority.

Let the filtered observable vector be

```text
v_t = [y_t^HP, c_t^HP, i_t^HP, nx_t^HP]'.
```

Its spectral density `S_v(omega)` follows from the state spectrum and the
observable transfers above. Define population cross-covariances by

```text
Gamma_v(k) = (1 / (2*pi)) integral_(-pi)^pi
             exp(i omega k) S_v(omega) d omega.
```

The future numerical integration must demonstrate convergence rather than
inherit Dynare's documented 512-point filtered-moment grid as a scientific
default.

## Unfiltered Output-Growth Operator

The paper defines output growth from unfiltered log output. With its
`G_(t-1)` normalization,

```text
Delta log(Y_t) = log(yhat_t) - log(yhat_(t-1)) + g_(t-1).
```

Pfeifer's code records the same identity as
`delta_y = log(y) - log(y(-1)) + g(-1)`. The mean `mu_g` does not affect the
variance or autocorrelation after centering, although it can affect the
steady state and hence the linear decision rule. Define the centered growth
spectrum with transfer

```text
T_DY(omega) = [(1 - exp(-i omega)) on log(yhat),
               exp(-i omega) on gtilde].
```

Let `gamma_DY(k)` be its population autocovariance from unfiltered spectral
integration.

## Row-Complete Table 5 Map

| Table 5 row | Population operator | Scaling | Source/identity check |
| --- | --- | --- | --- |
| `sigma(y)` | `sqrt(Gamma_v(0)[y,y])` | multiply by 100 | HP-filtered log output; paper Table 2/5 definitions |
| `sigma(Delta y)` | `sqrt(gamma_DY(0))` | multiply by 100 | first difference of unfiltered log output; code line 113 |
| `sigma(c)/sigma(y)` | `sqrt(Gamma_v(0)[c,c] / Gamma_v(0)[y,y])` | ratio, no percent multiplier | HP-filtered nonnormalized log consumption |
| `sigma(I)/sigma(y)` | `sqrt(Gamma_v(0)[i,i] / Gamma_v(0)[y,y])` | ratio, no percent multiplier | HP-filtered nonnormalized log investment |
| `sigma(NX)/sigma(y)` | `sqrt(Gamma_v(0)[nx,nx] / Gamma_v(0)[y,y])` | ratio; NX is a share | HP-filtered net-exports-to-output share, not a logged net-export level |
| `rho(y)` | `Gamma_v(1)[y,y] / Gamma_v(0)[y,y]` | correlation | lag-one autocorrelation of HP-filtered log output |
| `rho(Delta y)` | `gamma_DY(1) / gamma_DY(0)` | correlation | lag-one autocorrelation of unfiltered output growth |
| `rho(y,NX)` | `Gamma_v(0)[y,nx] / sqrt(Gamma_v(0)[y,y] Gamma_v(0)[nx,nx])` | correlation | contemporaneous filtered correlation |
| `rho(y,c)` | `Gamma_v(0)[y,c] / sqrt(Gamma_v(0)[y,y] Gamma_v(0)[c,c])` | correlation | contemporaneous filtered correlation |
| `rho(y,I)` | `Gamma_v(0)[y,i] / sqrt(Gamma_v(0)[y,y] Gamma_v(0)[i,i])` | correlation | contemporaneous filtered correlation |

Every denominator must be finite and strictly positive. Imaginary numerical
residuals after integration must be below a declared tolerance and reported,
not silently discarded.

## Printed Standard-Error Blocker

Table 5's parentheses are model-moment standard errors computed from Table 4
parameter standard errors using the delta method (paper lines 1179-1185).
For moment vector `m(theta)`, the usual object requires

```text
Var[m(theta_hat)] = J_theta Var(theta_hat) J_theta'.
```

The current corpus does not contain the Table 4 parameter covariance matrix,
the exact Jacobian convention, or the historical program that applied it.
Marginal parameter standard errors alone do not identify the covariance
terms. A diagonal-covariance approximation would be a new assumption and
cannot be labeled the paper's standard errors. Therefore:

```text
ten theoretical point moments: operator map complete
parenthetical model standard errors: source_detail_blocked
complete printed Table 5 object: not currently recoverable
```

## Vetoes And Falsifiers

The point-moment bridge is falsified or blocked if a future implementation:

- cannot emit a stable first-order state space matching the normalized model;
- filters stationary normalized levels instead of reconstructed
  nonstationary levels;
- shifts the cumulative trend by anything other than `G_(t-1)`;
- HP-filters output growth or leaves level observables unfiltered;
- treats NX as a logged level rather than the output share;
- fails grid-convergence, covariance-symmetry, positivity, or independent
  state-space checks; or
- reports delta-method standard errors without the missing covariance and
  convention evidence.

This map establishes a defensible operator, not implementability, numerical
agreement, exact replication, or authority to author or run it.
