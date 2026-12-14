# Notation Contract

Date: 2026-05-23
Objective-output contract: `foundation_layer`

## Timing

All variables are dated at the end of period \(t\) unless explicitly stated. Expectations
\(\mathbb{E}_t\) condition on information at \(t\). Lagged predetermined states such as capital
\(k_{t-1}\) and bank net worth \(n_{t-1}\) are inherited from prior decisions.

## Deviations

Lower-case symbols denote log deviations from deterministic steady state when the source object is
strictly positive:

```text
X_t = \bar X exp(x_t)
```

Rates and spreads may be level deviations when the source block uses level rates. The alignment
matrix must state which convention is used.

## Baseline Symbols

| Symbol | Meaning | Baseline role |
| --- | --- | --- |
| \(c_t\) | consumption | household Euler |
| \(i_t\) | investment | investment adjustment/q equation |
| \(y_t\) | output | production/resource constraint |
| \(k_t\) | physical capital | predetermined state |
| \(q_t\) | Tobin's q | investment and capital return |
| \(\pi_t\) | inflation | Phillips curve and Fisher relation |
| \(r_t\) | nominal policy rate | Taylor rule/ZLB rule |
| \(r^n_t\) | notional/shadow policy rate | unconstrained Taylor rule |
| \(w_t\) | real wage | wage Phillips/marginal rate of substitution |
| \(mc_t\) | real marginal cost | Phillips curve driver |
| \(z_t\) | technology shock | production |

## Financial-Extension Symbols

| Symbol | Meaning | BGS variation role |
| --- | --- | --- |
| \(n_t\) | bank net worth | intermediary state |
| \(\mu_t\) | multiplier on bank incentive constraint | banking wedge |
| \(\nu_{k,t},\nu_{b,t},\nu_{n,t}\) | shadow values of capital, bonds, net worth | C.69-C.75 family |
| \(K_{b,t},B_{b,t}\) | bank-held capital and government bonds | bank balance sheet |
| \(K_{h,t},B_{h,t}\) | household-held assets | asset-domain separation |
| \(K_{cb,t},B_{cb,t}\) | central-bank asset holdings | QE variation |
| \(L^q_t\) | central-bank liquidity injection | BGS liquidity extension |
| \(\Omega_t\) | banker stochastic discount factor | C.75 |

## Constraint Notation

The ZLB/OBC baseline is written as:

```text
r_t = max(r_bar, r^n_t)
```

or equivalently as a regime/complementarity relation:

```text
r_t >= r_bar
r_t >= r^n_t
(r_t - r_bar)(r_t - r^n_t) = 0
```

The product equation alone is not sufficient without inequalities.

## Claim Status Labels

```text
canonical_baseline
project_extension
diagnostic_witness
proved_local
admitted_local
rejected_world
blocked_from_final
review_debt
```

## Snapshot 07 Rule

Snapshot 07 must inherit this notation. Any BGS-specific deviation must be stated as an extension,
deviation, blocker, or rejected shortcut relative to this contract.

