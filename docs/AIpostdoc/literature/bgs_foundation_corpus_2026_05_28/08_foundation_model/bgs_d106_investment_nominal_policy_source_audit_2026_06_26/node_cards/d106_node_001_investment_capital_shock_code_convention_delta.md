# D106 Node 001: Investment Capital-Shock Code Convention Delta

Date: 2026-06-26

## Question

After D105, is the top residual investment/nominal-policy blocker tied to a
small source/code delta rather than to a blind sampler-length issue?

## Evidence

| anchor | finding |
| --- | --- |
| D105 residual surface | `sig_i` remains top with smoke R-hat `1.6163023460378547`; `phiss`, `psi`, and `rho_u` are also high. |
| BGS YAML | sticky and flexible capital laws multiply the investment shock by `(1+betabar*gamma)*k_1*gamma^2*phiss`. |
| BGS Appendix C | C.58-C.59 give the paper-form SW-style investment Euler and capital law with the `(1+\bar{\beta})` shock coefficient. |
| SW/Pfeifer executable code | The header explicitly documents that the Dynare implementation omits the `(1+cbetabar*cgamma)` factor in the capital law; the sticky and flexible code rows implement `cikbar*cgamma^2*csadjcost*qs`. |

## Interpretation

This is not evidence that the BGS paper/YAML is wrong. It is evidence that the
nearest executable SW convention differs from the paper-form coefficient exactly
where the residual surface is blocked. A package-local sensitivity test is
therefore legitimate, provided it is labeled as an executable-code-convention
diagnostic and not as a source-truth correction.

## Next Node

```text
D107_SW_EXECUTABLE_CAPITAL_SHOCK_CONVENTION_SENSITIVITY
```

The D107 variant should remove only the leading `(1+betabar*gamma)` factor from
both capital-accumulation `eps_i` coefficients, keep the D75-D data/priors/model
surface otherwise fixed, retain the D105 dual-QE sorted-root wrapper, and
compare residual smoke diagnostics against D105.

## Nonclaims

```text
No BGS paper typo claim.
No source YAML edit.
No posterior convergence.
No posterior validity.
No final BGS truth.
No final code/doc gate pass.
No overall project completion.
```
