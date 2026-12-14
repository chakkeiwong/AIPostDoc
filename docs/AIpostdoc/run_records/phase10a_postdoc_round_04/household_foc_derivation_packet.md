# Household FOC Derivation Packet

Date: 2026-05-16T22:52:18+05:00
Dossier: `household_c52_c57`
Status: candidate primitive derivation packet; parent dossier remains blocked.

## Literature Template

Smets and Wouters (2007, American Economic Review, DOI `10.1257/aer.97.3.586`) is the standard
medium-scale DSGE template named by the BGS paper text for the non-financial block. Christiano,
Eichenbaum and Evans (2005, Journal of Political Economy, DOI `10.1086/426038`) is a standard
template for habit, variable utilization, investment adjustment, and nominal rigidities. These are
template witnesses only, not BGS truth witnesses.

## Candidate Household Problem

Let the household choose consumption `C_t`, labor `L_t`, deposits `D_t`, capital claims `K^h_t`,
and government bond claims `B^h_t`. A minimal growth-normalized objective is

```text
E_0 sum_t beta^t [ U(C_t - h C_{t-1}/Gamma) - V(L_t) ].
```

The budget constraint contains consumption, deposits, asset purchases, wages, deposit returns,
capital returns, bond returns, transfers, and quadratic adjustment costs:

```text
budget_residual_t =
  C_t + D_t + Q^k_t K^h_t + Q^b_t B^h_t
  + (kappa_K/2) (K^h_t/KH - 1)^2 KH
  + (kappa_B/2) (B^h_t/BH - 1)^2 BH
  - W_t L_t - R^d_t D_{t-1}/Pi_t
  - R^k_t Q^k_{t-1} K^h_{t-1}/Pi_t
  - R^b_t Q^b_{t-1} B^h_{t-1}/Pi_t
  - transfers_t = 0.
```

## Proposition H1: Deposit Euler Implies The SDF Deposit-Return Identity

If deposits are locally risk-free and enter the household budget with Lagrange multiplier
`lambda_t`, the deposit FOC has generic form

```text
lambda_t = beta E_t[lambda_{t+1} R^d_{t+1} / Pi_{t+1}].
```

Under the local one-period log-linear convention used in the banker SDF packet, this gives a
product identity of the form

```text
X_t R^d_t = 1,
```

where `X_t` is the household intertemporal marginal-rate-of-substitution component. Therefore

```text
hat X_t + r^d_t = 0,
hat X_t = - r^d_t.
```

This independently supports the C.75 negative deposit-return contribution as a household-side
primitive candidate.

## Proposition H2: Quadratic Portfolio Costs Generate C.56-Type Spread Conditions

For a bond adjustment cost

```text
(kappa_B/2) (B^h_t/BH - 1)^2 BH,
```

the linearized derivative with respect to the normalized bond deviation is

```text
kappa_B * BH * bh_t.
```

The asset FOC equates this marginal adjustment wedge to the appropriately discounted excess return
between the government bond and deposit. Under the recorded mapping, this has the C.56/YAML form

```text
pac * BH * bh_t = (RB/R) * (rb_{t+1} - rd_t).
```

This upgrades C.56 from a string mapping to a primitive-compatible candidate derivation. It still
requires page/timing review before becoming a final BGS derivation.

## Proposition H3: C.57 Habit/Growth Ambiguity Is Structurally Important

The marginal utility term depends on the normalized habit object. If the primitive is
`C_t - h C_{t-1}/Gamma`, the first-order expansion contains an `h/Gamma` convention. If the
primitive is written in a differently normalized variable, an `h*Gamma` object may appear. The two
readings are not generically equivalent because

```text
h*Gamma - h/Gamma = h*(Gamma^2 - 1)/Gamma.
```

Therefore C.57 cannot be closed by notation preference. It needs a page witness plus a primitive
normalization decision.

## Dossier Decision

The household dossier remains blocked, but Round 4 admits stronger local subclaims:

- the C.75 household-side sign route is primitive-compatible;
- C.56 is primitive-compatible under quadratic portfolio costs;
- C.57 is a true normalization branch, not a cosmetic typo.
