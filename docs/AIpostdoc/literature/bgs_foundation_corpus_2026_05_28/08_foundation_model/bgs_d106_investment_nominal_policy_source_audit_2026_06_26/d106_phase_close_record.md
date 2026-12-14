# D106 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D106_INVESTMENT_SHOCK_SCALE_DELTA_NOMINATED
```

D106 inspected the D105 residual investment/nominal-policy blocker family
against the BGS YAML, D61 Dynare bridge, BGS Appendix C text extract, SW2007
paper extract, and the closest executable SW/Pfeifer Dynare implementation.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | result |
| --- | --- |
| D105 top residual blocker | `sig_i`, smoke R-hat `1.6163023460378547` |
| D105 investment family residuals | `psi=1.5246615971376116`, `rho_u=1.5243515470979987`, `phiss=1.5218521704381645` |
| BGS/YAML paper-form coefficient | capital accumulation uses `(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i` in sticky and flexible blocks |
| BGS Appendix C source | C.58-C.59 support the paper-form SW-style coefficient with `(1+\bar{\beta})` |
| closest executable code convention | SW/Pfeifer `.mod` header documents and implements a capital-law investment-shock term without the `(1+cbetabar*cgamma)` factor |
| nominated next node | `D107_SW_EXECUTABLE_CAPITAL_SHOCK_CONVENTION_SENSITIVITY` |

## Interpretation

D106 does not claim the BGS paper or YAML is wrong. The source paper supports
the paper-form coefficient. The important finding is narrower: the closest
well-known executable SW Dynare implementation uses a different convention in
the exact investment-shock capital-law term connected to the current top
residual blocker. That makes a bounded package-local sensitivity test the next
reasonable move.

## Nonclaims

```text
No BGS paper typo claim.
No source YAML/data/model edit.
No posterior convergence.
No posterior validity.
No final BGS truth.
No final code/doc gate pass.
No shock extraction.
No counterfactual.
No overall project completion.
```

## Next Frontier

```text
D107_SW_EXECUTABLE_CAPITAL_SHOCK_CONVENTION_SENSITIVITY
```
