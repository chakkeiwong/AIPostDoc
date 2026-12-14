# D107 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D107_SW_EXECUTABLE_CAPITAL_SHOCK_CONVENTION_IMPROVES_SURFACE
```

D107 tested the D106-nominated paper-form versus SW/Pfeifer executable-code
convention for the investment-specific shock in the sticky and flexible
capital-accumulation laws. It changed only the two package-local YAML
`eps_i` capital-law coefficients from:

```text
(1+betabar*gamma)*k_1*gamma^2*phiss*eps_i
```

to:

```text
k_1*gamma^2*phiss*eps_i
```

The D75-D data, priors, mode projection, and D105 dual-QE sorted-root wrapper
were otherwise retained.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | D105 baseline | D107 variant | change |
| --- | ---: | ---: | ---: |
| finite log probabilities | `8192/8192` | `8192/8192` | unchanged finite |
| accepted moves | `2821` | `2773` | moved |
| global raw smoke R-hat max | `1.6163023460378547` | `1.498722706485617` | `-0.11757963955223771` |
| investment-family max | `1.6163023460378547` | `1.4968219222547943` | `-0.11948042378306045` |
| `sig_i` | `1.6163023460378547` | `1.4266137760205995` | `-0.18968857001725525` |
| `phiss` | `1.5218521704381645` | `1.4581711277301665` | improved |
| `psi` | `1.5246615971376116` | `1.376084150577728` | improved |
| `rho_u` | `1.5243515470979987` | `1.4968219222547943` | improved but still high |
| new top residual | `sig_i` | `i_p=1.498722706485617` | residual family changed |

## Interpretation

D107 supports carrying the SW/Pfeifer executable-code convention as a serious
package-local candidate for the reconstructed executable BGS surface. It does
not prove that the BGS paper or source YAML is wrong: BGS Appendix C supports
the paper-form coefficient. The result says that the closest executable SW code
convention materially improves the bounded pydsge mechanics surface.

The next move is not a blind longer sampler rung. The surface has changed
enough that the residual blockers should be re-localized:

```text
D108_RESIDUAL_SURFACE_LOCALIZATION_AFTER_INVESTMENT_CONVENTION
```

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

