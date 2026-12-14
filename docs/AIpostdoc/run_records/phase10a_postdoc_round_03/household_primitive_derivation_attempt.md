# Household Primitive Derivation Attempt

Date: 2026-05-16T22:32:37+05:00
Dossier: `household_c52_c57`
Status: attempted; parent remains blocked.

## Candidate Primitive

Let the representative household maximize

```text
E_0 sum_t beta^t [U(C_t - h C_{t-1}/Gamma) - V(L_t)]
```

subject to a growth-normalized budget constraint with deposits, government bonds, capital claims,
wages, profits/transfers, and quadratic portfolio adjustment costs for deviations in bond and
capital positions.

## Generic FOC Logic

1. Marginal utility defines the household stochastic discount factor.
2. A risk-free deposit Euler equation implies a product identity of the form
   `Lambda_t / Lambda_{t-1} * R^d_t = 1` under the local convention used in the banking SDF proof.
3. Portfolio adjustment costs generate wedge equations of the form
   `cost_scale * position = relative_return_spread`.
4. Growth normalization decides whether habit terms enter as `h*gamma`, `h/gamma`, or a distinct
   normalized habit state.

## Admitted Local Result

The C.56 YAML mapping remains locally admissible:

```text
pac * BH * bh = (RB/R) * (rb(+1) - rd)
```

This is the canonical form expected from a quadratic adjustment-cost FOC for government bond
holdings under the recorded mapping.

## Still Blocked

The attempt does not close the parent household block because the exact BGS utility, budget
constraint, growth convention, and timing of each asset return are not page-reviewed. The next
research action is to write a full symbolic household Lagrangian and derive C.52-C.57 one by one.
